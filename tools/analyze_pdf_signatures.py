#!/usr/bin/env python3
"""Analiza techniczna podpisów w plikach PDF (PAdES / PKCS#7).
Technical analysis of signatures in PDF files (PAdES / PKCS#7).

Użycie / usage:
    python3 analyze_pdf_signatures.py ORYGINAL.pdf PODPISANY1.pdf [PODPISANY2.pdf ...] > result.json

EN: Works offline (no OCSP/CRL lookups). The signer's personal data (name, PESEL,
certificate serial number, personal key fingerprint, /Reason) is masked in the output.
Output keys are in Polish.

Skrypt NIE wysyła niczego do sieci (nie sprawdza OCSP/CRL online).
Dane osobowe podpisującego (imię, nazwisko, PESEL, numer seryjny certyfikatu,
odcisk klucza osobistego, pole /Reason) są maskowane w wyniku.

Wymagania: pip install pyhanko pikepdf asn1crypto
"""
import sys
import json
import re
import hashlib
import logging
from pathlib import Path

import pikepdf
from asn1crypto import cms, x509, ocsp, crl

logging.disable(logging.CRITICAL)

PERSONAL_ATTRS = {"serial_number", "given_name", "surname", "common_name", "pseudonym", "name"}

OID_NAMES = {
    "0.4.0.1862.1.1": "QcCompliance", "0.4.0.1862.1.2": "QcLimitValue",
    "0.4.0.1862.1.3": "QcRetentionPeriod", "0.4.0.1862.1.4": "QcSSCD",
    "0.4.0.1862.1.5": "QcPDS", "0.4.0.1862.1.6": "QcType",
    "0.4.0.1862.1.6.1": "esign", "0.4.0.1862.1.6.2": "eseal", "0.4.0.1862.1.6.3": "web",
    "1.3.6.1.5.5.7.11.2": "pkixQCSyntax-v2", "0.4.0.194121.1.1": "semantyka osoby fizycznej",
    "0.4.0.194121.1.2": "semantyka osoby prawnej",
    "0.4.0.194112.1.0": "QCP-n", "0.4.0.194112.1.1": "QCP-l", "0.4.0.194112.1.2": "QCP-n-qscd",
    "0.4.0.194112.1.3": "QCP-l-qscd", "0.4.0.194112.1.4": "QCP-w",
    "0.4.0.194121.2.1": "valassured-ST-certs",
}


def mask(value):
    return re.sub(r"\d{11}", "<PESEL>", str(value)) if re.search(r"\d{11}", str(value)) else "<ukryte>"


def name_dict(name, hide=False):
    out = {}
    for rdn in name.chosen:
        for attr in rdn:
            key = attr["type"].native
            out[key] = mask(attr["value"].native) if hide and key in PERSONAL_ATTRS else attr["value"].native
    return out


def is_personal(cert):
    """Certyfikat osoby fizycznej: ma imię/nazwisko albo numer seryjny podmiotu bez identyfikatora organizacji."""
    subj = cert.subject.native
    return ("given_name" in subj or "surname" in subj
            or ("serial_number" in subj and "organization_identifier" not in subj))


# --- minimalny parser DER (do QCStatements) ---
def _tlv(b, i=0):
    tag, length, j = b[i], b[i + 1], i + 2
    if length & 0x80:
        n = length & 0x7F
        length = int.from_bytes(b[j:j + n], "big")
        j += n
    return tag, b[j:j + length], j + length


def _children(b):
    i, out = 0, []
    while i < len(b):
        t, v, i = _tlv(b, i)
        out.append((t, v))
    return out


def _oid(v):
    parts, x = [v[0] // 40, v[0] % 40], 0
    for c in v[1:]:
        x = (x << 7) | (c & 0x7F)
        if not c & 0x80:
            parts.append(x)
            x = 0
    return ".".join(map(str, parts))


def _describe(tag, val):
    if tag == 0x06:
        o = _oid(val)
        return OID_NAMES.get(o, o)
    if tag in (0x30, 0x31):
        return "[" + ", ".join(_describe(*c) for c in _children(val)) + "]"
    if tag == 0x02:
        return str(int.from_bytes(val, "big"))
    if tag in (0x13, 0x16, 0x0C):
        return val.decode("utf8", "replace")
    return f"tag{tag:x}"


def qc_statements(cert):
    for ext in cert["tbs_certificate"]["extensions"] or []:
        if ext["extn_id"].dotted == "1.3.6.1.5.5.7.1.3":
            _, seq, _ = _tlv(ext["extn_value"].contents)
            return [_describe(*c) for c in _children(seq)]
    return []


def cert_info(cert):
    hide = is_personal(cert)
    tbs = cert["tbs_certificate"]
    nb, na = tbs["validity"]["not_before"].native, tbs["validity"]["not_after"].native
    pk = cert.public_key
    key = {"algorytm": pk.algorithm, "bity": pk.bit_size}
    if pk.algorithm == "ec":
        key["krzywa"] = pk.curve[1]
    if not hide:
        key["spki_sha256"] = hashlib.sha256(pk.dump()).hexdigest()[:16]
    exts = [e["extn_id"].dotted for e in tbs["extensions"] or []]
    return {
        "podmiot": name_dict(cert.subject, hide),
        "atrybuty_podmiotu": [a["type"].native for r in cert.subject.chosen for a in r],
        "wystawca": name_dict(cert.issuer),
        "waznosc_od": nb.isoformat(), "waznosc_do": na.isoformat(),
        "waznosc_godzin": round((na - nb).total_seconds() / 3600, 2),
        "klucz": key,
        "podpis_certyfikatu": cert["signature_algorithm"]["algorithm"].native,
        "key_usage": sorted(cert.key_usage_value.native) if cert.key_usage_value else None,
        "polityki": [f"{p['policy_identifier'].dotted}" + (f" ({OID_NAMES[p['policy_identifier'].dotted]})" if p['policy_identifier'].dotted in OID_NAMES else "")
                     for p in (cert.certificate_policies_value or [])],
        "qc_statements": qc_statements(cert),
        "valassured_st_certs": "0.4.0.194121.2.1" in exts,
        "crl": [n for dp in (cert.crl_distribution_points_value or []) for n in (dp["distribution_point"].native or [])],
        "ocsp": [a["access_location"].native for a in (cert.authority_information_access_value or []) if a["access_method"].native == "ocsp"],
    }


def timestamp_info(content_info):
    sd = content_info["content"]
    tst = sd["encap_content_info"]["content"].parsed
    certs = [c.chosen for c in sd["certificates"]] if sd["certificates"] else []
    sid = sd["signer_infos"][0]["sid"]
    tsa = next((c for c in certs if sid.name == "issuer_and_serial_number"
                and c.serial_number == sid.chosen["serial_number"].native), certs[0] if certs else None)
    return {
        "czas": tst["gen_time"].native.isoformat(),
        "polityka_tsa": tst["policy"].dotted,
        "skrot": tst["message_imprint"]["hash_algorithm"]["algorithm"].native,
        "tsa": name_dict(tsa.subject).get("common_name") if tsa else None,
        "wystawca_tsa": name_dict(tsa.issuer).get("common_name") if tsa else None,
        "klucz_tsa": f"{tsa.public_key.algorithm}-{tsa.public_key.bit_size}" if tsa else None,
    }


def cms_info(blob):
    ci = cms.ContentInfo.load(blob)
    sd = ci["content"]
    si = sd["signer_infos"][0]
    certs = [c.chosen for c in sd["certificates"]] if sd["certificates"] else []
    sid = si["sid"]
    signer = next((c for c in certs if sid.name == "issuer_and_serial_number"
                   and c.serial_number == sid.chosen["serial_number"].native), None)
    ts = None
    for a in si["unsigned_attrs"] or []:
        if a["type"].native == "signature_time_stamp_token":
            ts = timestamp_info(a["values"][0])
    return {
        "skrot": si["digest_algorithm"]["algorithm"].native,
        "algorytm_podpisu": si["signature_algorithm"]["algorithm"].native,
        "atrybuty_podpisane": [a["type"].native for a in si["signed_attrs"] or []],
        "atrybuty_niepodpisane": [a["type"].native for a in si["unsigned_attrs"] or []],
        "znacznik_czasu": ts,
        "certyfikaty_w_cms": len(certs),
        "certyfikat_podpisujacego": cert_info(signer) if signer else None,
        "rozmiar_cms": len(ci.dump()),
    }


def dss_info(root):
    if "/DSS" not in root:
        return None
    dss = root.DSS
    out = {"vri": len(dss.VRI.keys()) if "/VRI" in dss else 0}
    for key in ("/Certs", "/OCSPs", "/CRLs"):
        items = list(dss.get(key, []))
        out[key[1:]] = {"liczba": len(items), "bajty": sum(len(i.read_bytes()) for i in items)}
    out["crl_wpisy"] = []
    for i in dss.get("/CRLs", []):
        tbs = crl.CertificateList.load(i.read_bytes())["tbs_cert_list"]
        out["crl_wpisy"].append(len(tbs["revoked_certificates"]) if tbs["revoked_certificates"] else 0)
    out["ocsp_statusy"] = []
    for i in dss.get("/OCSPs", []):
        rd = ocsp.OCSPResponse.load(i.read_bytes())["response_bytes"]["response"].parsed["tbs_response_data"]
        out["ocsp_statusy"] += [r["cert_status"].name for r in rd["responses"]]
    return out


def integrity(path):
    """Sprawdzenie kryptograficzne offline (bez łańcucha zaufania)."""
    try:
        from pyhanko.pdf_utils.reader import PdfFileReader
        from pyhanko.sign.validation import validate_pdf_signature, validate_pdf_timestamp
        from pyhanko_certvalidator import ValidationContext
    except ImportError:
        return None
    vc = ValidationContext(allow_fetching=False)
    res = []
    with open(path, "rb") as fh:
        for s in PdfFileReader(fh).embedded_signatures:
            if s.sig_object.get("/Type") == "/DocTimeStamp":
                st = validate_pdf_timestamp(s, validation_context=vc)
            else:
                st = validate_pdf_signature(s, signer_validation_context=vc)
            res.append({"pole": s.field_name, "skrot_zgodny": st.intact, "podpis_poprawny": st.valid,
                        "pokrycie": st.coverage.name})
    return res


def appearance(field):
    out = {"obrazy": [], "fonty": []}
    ap = field.get("/AP")
    if ap is None or "/N" not in ap:
        return out

    def scan(x, seen):
        if x.objgen in seen and x.objgen != (0, 0):
            return
        seen.add(x.objgen)
        res = x.get("/Resources")
        if res is None:
            return
        for _, o in (res.get("/XObject") or {}).items():
            if o.get("/Subtype") == "/Image":
                out["obrazy"].append({"wymiary": f"{int(o.Width)}x{int(o.Height)}", "filtr": str(o.get("/Filter")),
                                      "bajty": len(o.read_raw_bytes()),
                                      "maska_bajty": len(o.SMask.read_raw_bytes()) if "/SMask" in o else 0})
            else:
                scan(o, seen)
        for _, ft in (res.get("/Font") or {}).items():
            fd = ft.get("/FontDescriptor") or (ft.DescendantFonts[0].get("/FontDescriptor") if "/DescendantFonts" in ft else None)
            size = next((len(fd[k].read_bytes()) for k in ("/FontFile", "/FontFile2", "/FontFile3") if fd is not None and k in fd), None)
            out["fonty"].append({"nazwa": str(ft.get("/BaseFont")), "osadzony_bajty": size})
    scan(ap.N, set())
    return out


def analyze(path, original):
    data = Path(path).read_bytes()
    pdf = pikepdf.open(path)
    root = pdf.Root
    result = {
        "plik": Path(path).name, "rozmiar": len(data), "przyrost": len(data) - len(original),
        "sha256": hashlib.sha256(data).hexdigest(),
        "oryginal_nienaruszony": data.startswith(original),
        "rewizje": data.count(b"%%EOF"),
        "producer": str(pdf.docinfo.get("/Producer", "")),
        "dss": dss_info(root), "podpisy": [],
        "integralnosc": integrity(path),
    }
    pages = {p.objgen: i for i, p in enumerate(pdf.pages)}

    def walk(f):
        yield f
        for k in f.get("/Kids", []):
            yield from walk(k)

    acro = root.get("/AcroForm")
    for top in (acro.Fields if acro is not None and "/Fields" in acro else []):
        for f in walk(top):
            if f.get("/FT") != "/Sig" or "/V" not in f:
                continue
            v = f.V
            br = [int(x) for x in v.ByteRange]
            blob = bytes.fromhex(data[br[0] + br[1]:br[2]].strip()[1:-1].decode())
            rect = [round(float(x), 1) for x in f.get("/Rect", [0, 0, 0, 0])]
            sig = {
                "typ": str(v.get("/Type", "/Sig")), "filter": str(v.get("/Filter")), "subfilter": str(v.get("/SubFilter")),
                "M": str(v.get("/M", "")), "reason": "<obecne, ukryte>" if "/Reason" in v else None,
                "location": str(v.get("/Location")) if "/Location" in v else None,
                "contact": str(v.get("/ContactInfo")) if "/ContactInfo" in v else None,
                "prop_build": {k: {kk: str(vv) for kk, vv in v.Prop_Build[k].items()} for k in v.Prop_Build.keys()} if "/Prop_Build" in v else None,
                "byte_range": br, "zarezerwowane_bajty": len(blob),
                "rect": rect, "widoczny": rect[2] > rect[0] and rect[3] > rect[1],
                "strona": pages.get(f.P.objgen) if "/P" in f else None,
                "wyglad": appearance(f),
            }
            if v.get("/SubFilter") == "/ETSI.RFC3161":
                ci = cms.ContentInfo.load(blob)
                sig["znacznik_dokumentu"] = timestamp_info(ci)
                sig["rozmiar_cms"] = len(ci.dump())
            else:
                sig.update(cms_info(blob))
            result["podpisy"].append(sig)
    return result


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    orig = Path(sys.argv[1]).read_bytes()
    print(json.dumps([analyze(p, orig) for p in sys.argv[2:]], indent=1, ensure_ascii=False, default=str))
