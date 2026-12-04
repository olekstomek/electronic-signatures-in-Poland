#!/usr/bin/env python3
"""Analiza podpisów XAdES (np. podpisu zaufanego z podpis.gov.pl).
XAdES signature analysis (e.g. the trusted signature from podpis.gov.pl).

Użycie / usage:
    python3 analyze_xades.py ORYGINAL.pdf PODPIS1.xml [PODPIS2.xml ...] > result.json

Sprawdza offline: skróty referencji, wartość podpisu RSA (ściśle oraz samą zgodność skrótu),
zgodność osadzonego pliku z oryginałem i strukturę właściwości XAdES.
Dane osobowe (elementy z danymi podpisującego, numery seryjne, czas podpisu osoby) NIE są wypisywane.

Wymagania / requirements: pip install lxml asn1crypto cryptography
Obsługiwane: podpisy RSA z SHA-256, referencje: URI="" + XPath Filter 2.0 (subtract Signature),
transformacja base64 oraz exc-c14n.
"""
import sys
import json
import base64
import hashlib
import copy

from lxml import etree
from asn1crypto import x509
from cryptography import x509 as cx
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

NS = {"ds": "http://www.w3.org/2000/09/xmldsig#", "x": "http://uri.etsi.org/01903/v1.3.2#"}
PARSER = etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True)


def local(tag):
    return tag.split("}")[-1] if isinstance(tag, str) else None


def b64(text):
    return base64.b64decode("".join(text.split()))


def reference_data(root, ref):
    uri = ref.get("URI")
    transforms = [t.get("Algorithm") for t in ref.findall("ds:Transforms/ds:Transform", NS)]
    if uri == "":
        doc = copy.deepcopy(root)
        for s in doc.findall(".//ds:Signature", NS):
            s.getparent().remove(s)
        return etree.tostring(doc, method="c14n"), transforms
    target = root.xpath(f"//*[@Id='{uri[1:]}']")[0]
    if any(t.endswith("#base64") for t in transforms):
        return b64(target.text), transforms
    return etree.tostring(target, method="c14n", exclusive=True), transforms


def analyze(path, original_sha):
    raw = open(path, "rb").read()
    root = etree.fromstring(raw, PARSER)
    sig = root if local(root.tag) == "Signature" else root.find(".//ds:Signature", NS)
    out = {
        "plik": path, "rozmiar": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        "korzen": local(root.tag), "przestrzen_nazw_korzenia": root.tag.split("}")[0].lstrip("{"),
        "wariant": "otaczający (enveloping)" if sig is root else "otoczony (enveloped)",
        "kanonikalizacja": sig.find("ds:SignedInfo/ds:CanonicalizationMethod", NS).get("Algorithm"),
        "algorytm_podpisu": sig.find("ds:SignedInfo/ds:SignatureMethod", NS).get("Algorithm"),
        "referencje": [],
    }
    for ref in sig.findall("ds:SignedInfo/ds:Reference", NS):
        data, transforms = reference_data(root, ref)
        algo = ref.find("ds:DigestMethod", NS).get("Algorithm")
        ok = base64.b64encode(hashlib.sha256(data).digest()).decode() == ref.findtext("ds:DigestValue", namespaces=NS)
        out["referencje"].append({"uri": ref.get("URI")[:40], "typ": ref.get("Type"), "transformacje": transforms,
                                  "skrot": algo, "skrot_zgodny": ok})
    # osadzony dokument
    for el in root.iter():
        if local(el.tag) == "DaneZalacznika" or (local(el.tag) == "Object" and el.text and len(el.text.strip()) > 100):
            data = b64(el.text)
            out["osadzony_plik"] = {"bajty": len(data), "zgodny_z_oryginalem": hashlib.sha256(data).hexdigest() == original_sha}
    # certyfikat
    der = b64(sig.findtext(".//ds:X509Certificate", namespaces=NS))
    cert = x509.Certificate.load(der)
    personal = "serial_number" in cert.subject.native
    out["certyfikat"] = {
        "podmiot": "<ukryte>" if personal else cert.subject.native.get("common_name"),
        "organizacja": cert.subject.native.get("organization_name"),
        "wystawca": cert.issuer.native.get("common_name"),
        "waznosc": [str(cert["tbs_certificate"]["validity"]["not_before"].native.date()),
                    str(cert["tbs_certificate"]["validity"]["not_after"].native.date())],
        "klucz": f"{cert.public_key.algorithm}-{cert.public_key.bit_size}",
    }
    # wartość podpisu
    signed_info = etree.tostring(sig.find("ds:SignedInfo", NS), method="c14n", exclusive=True)
    value = b64(sig.findtext("ds:SignatureValue", namespaces=NS))
    key = cx.load_der_x509_certificate(der).public_key()
    try:
        key.verify(value, signed_info, padding.PKCS1v15(), hashes.SHA256())
        out["podpis"] = {"weryfikacja_scisla": True}
    except Exception:
        n = key.public_numbers()
        em = pow(int.from_bytes(value, "big"), n.e, n.n).to_bytes(len(value), "big")
        out["podpis"] = {"weryfikacja_scisla": False,
                         "skrot_signedinfo_zgodny": em[-32:] == hashlib.sha256(signed_info).digest(),
                         "digestinfo_prefiks": em[-51:-32].lstrip(b"\xff").lstrip(b"\x00").hex()}
    # właściwości XAdES (tylko nazwy elementów, bez wartości)
    sp = sig.find(".//x:SignedSignatureProperties", NS)
    out["wlasciwosci_podpisane"] = [local(e.tag) for e in sp] if sp is not None else []
    dop = sig.find(".//x:SignedDataObjectProperties", NS)
    out["wlasciwosci_danych"] = [local(e.tag) for e in dop] if dop is not None else []
    cd = sig.find(".//x:SigningCertificate//ds:DigestMethod", NS)
    if cd is None:
        cd = sig.find(".//x:SigningCertificateV2//ds:DigestMethod", NS)
    out["skrot_certyfikatu_w_signingcertificate"] = cd.get("Algorithm") if cd is not None else None
    out["dane_podpisu_zaufanego"] = sig.find(".//x:ClaimedRole/*", NS) is not None
    out["wlasciwosci_niepodpisane"] = [local(e.tag) for e in sig.findall(".//x:UnsignedProperties/*/*", NS)]
    return out


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sha = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
    print(json.dumps([analyze(p, sha) for p in sys.argv[2:]], indent=1, ensure_ascii=False))
