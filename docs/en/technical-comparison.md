# Technical comparison of signatures

🇵🇱 [Polski](../pl/technical-comparison.md) | 🇬🇧 **English**

Unfamiliar abbreviations and terms are explained in the [glossary](glossary.md).

Results of the analysis of files signed on 30 Nov 2026 (approx. 23:00–23:50 Polish time).
Every file was produced from the same reference document `test-document/qes_test_document.pdf`
(SHA-256 `b4e505fa…098c`, 67,037 bytes), so the differences come only from the signing process.

The analysis used [`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py)
(pyHanko, pikepdf, asn1crypto) **offline** – certificate status was not checked online.
Method and limitations: [methodology.md](methodology.md).

Abbreviations:

| Abbreviation | Meaning |
|---|---|
| **QES** | qualified electronic signature (eIDAS) |
| **TSA** | timestamp authority |
| **DSS** | PDF dictionary with validation data (certificates, OCSP, CRL) |
| **DocTS** | document timestamp (`/DocTimeStamp`, `ETSI.RFC3161`) |
| **Trusted** | trusted signature (*podpis zaufany*) |
| **Personal** | personal signature (*podpis osobisty*) from the e-ID card |

## 1. Summary

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu | Trusted (PAdES) | Personal (mObywatel) | Personal (eDO App) |
|---|---|---|---|---|---|---|---|---|
| Provider | Enigma SOI | PWPW | Asseco Data Systems (Certum) | KIR | EuroCert | Ministry of Digital Affairs (seal) | Ministry of the Interior and Administration (e-ID) | Ministry of the Interior and Administration (e-ID) |
| Signature type | QES | QES | QES | QES | QES | trusted | personal | personal |
| PDF format (`/SubFilter`) | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `adbe.pkcs7.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` |
| PAdES level (assessed) | **B-LT** | **B-LTA** | **B-LTA**¹ | **B-T** | outside baseline profile² | B-B | outside baseline profile³ | B-B |
| Key algorithm | ECDSA P-256 | RSA 3072 | RSA 3072 | RSA 3072 | RSA 2048 | RSA 2048 | ECDSA P-384 | ECDSA P-384 |
| Hash function | SHA-256 | SHA-384 | SHA-256 | SHA-256 | SHA-256 | SHA-256 | SHA-384 | SHA-384 |
| Certificate validity | **15 min** | **1 h** | 24 h | 24 h | 24 h | 3 years (seal certificate) | approx. 10 years (like the ID card) | approx. 10 years (like the ID card) |
| Signature timestamp | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Validation data in the file (DSS) | OCSP | OCSP | CRL | ✗ | ✗ | ✗ | ✗ | ✗ |
| Document timestamp (DocTS) | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ |
| File size growth | +95,292 B | **+185,746 B** | +134,295 B | +142,892 B | +36,275 B | +43,697 B | **+29,869 B** | +51,563 B |

¹ The file contains a CRL and a document timestamp, but not the CA certificate (Certum QCA G3 R35). The embedded CRL was issued (thisUpdate 15:10 UTC) about 7 h before the signer certificate (22:08 UTC), so it cannot confirm that certificate's status – EU DSS did not accept it and fetched an OCSP response online (see [validation-results.md](validation-results.md)).
² No `signing-certificate-v2` attribute and the old `SubFilter` – this is a "classic" PDF signature (PKCS#7) with a timestamp, not the PAdES baseline profile.
³ Structured like B-B, but with the `signing-time` attribute, which the PAdES baseline profile does not allow at any level (the claimed time should be in the `/M` entry of the signature dictionary).

All files keep the original bytes of the reference document unchanged (the signature is appended as an **incremental update**), and in all of them the document digest matches the signature.

## 2. PDF file structure

| | Revisions | Appended after the original | Reserved space (`/Contents`) | Space used |
|---|---|---|---|---|
| Cencert | 3 | signature → DSS | 8,191 B | 48% |
| SIGILLUM | 4 | signature → DSS → DocTS | 18,944 B | 32% |
| SimplySign | 3 | signature → DSS + DocTS | 7,258 B | 80% |
| mSzafir | 2 | signature | 25,000 B | 31% |
| doPodpisu | 2 | signature | 8,196 B | **88%** |
| Trusted | 2 | signature | 9,472 B | 30% |
| Personal (mObywatel) | 2 | signature | 9,472 B | 15% |
| Personal (eDO App) | 2 | signature | 9,472 B | 16% |

The reserved space is a zero-filled placeholder into which the signature is written after the digest is computed. Too little space risks
an error when a timestamp is added; too much only makes the file bigger. doPodpisu has the tightest reservation (88% used), and mSzafir reserves the most bytes (25,000 B for a 7.6 kB signature).

### Library fingerprints and other details

| | Observation |
|---|---|
| SimplySign | `/Prop_Build`: `SFS-PAdES PdfBox`, producer "Asseco Data Systems", version 6.5.2.0, build date 2025-07-22, OS Linux – i.e. a solution based on Apache PDFBox (Java). |
| doPodpisu | Appends `modified using iText® Core 7.2.1 (AGPL version)` to `/Producer` and changes the document's `/ModDate`. |
| mSzafir | `/Prop_Build`: `Cryptomathic WYSIWYS Service 5.7.0`, `TrustedMode=True`. Also fills `/Location` ("Warszawa, Polska") and `/ContactInfo` (`szafir@kir.pl`). |
| Cencert | `/Filter` = `Adobe.PPKMS` (others: `Adobe.PPKLite`), field name like `Signature_1_Mon Nov 30 23:23:37 2026`, `/M` time written with the letter `Z` (UTC; SIGILLUM and the trusted signature also use UTC, but as `+00'00'`). Does not update the second element of the trailer `/ID`. |
| Others | No visible library fingerprints. |

## 3. Cryptographic signature (CMS)

| | Signature algorithm | Signed attributes | Certificates in CMS |
|---|---|---|---|
| Cencert | ECDSA + SHA-256 | content-type, message-digest, signing-certificate-v2 | 1 |
| SIGILLUM | RSA PKCS#1 v1.5 + SHA-384 | content-type, message-digest, signing-certificate-v2 | 1 |
| SimplySign | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2 | 1 |
| mSzafir | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2 | 2 (incl. CA) |
| doPodpisu | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest | 1 |
| Trusted | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2, cms-algorithm-protection | 1 |
| Personal (mObywatel) | ECDSA + SHA-384 | content-type, **signing-time**, message-digest, signing-certificate-v2, cms-algorithm-protection | 1 |
| Personal (eDO App) | ECDSA + SHA-384 | content-type, message-digest, signing-certificate-v2 | 1 |

### Note: the trusted signature and strict RSA verification

The document digest in the trusted signature is correct, and decrypting the RSA signature yields the correct digest of the signed
attributes. However, the `DigestInfo` structure in the PKCS#1 v1.5 signature **lacks the `NULL` parameter** in the SHA-256 algorithm
identifier (`30 2f 30 0b 06 09 …` instead of `30 31 30 0d 06 09 … 05 00`, which RFC 8017 requires for EMSA-PKCS1-v1_5).
Strict implementations (OpenSSL via the `cryptography` library, pyHanko) reject such a signature as invalid.
EU DSS 6.5.1 and Adobe Acrobat Reader accept this signature – see [validation-results.md](validation-results.md).
The same issue appears in the XAdES signatures – see [section 10](#10-trusted-signature-in-xades-format).

## 4. Signer certificate

| | Issuer (CA) | Validity | Certificate policies | QCStatements |
|---|---|---|---|---|
| Cencert | CenCert QTSP CA (Enigma) | 15 min | `1.3.6.1.4.1.10214.99.1.1.1.4` | pkixQCSyntax-v2, QcCompliance, QcSSCD, QcType=esign, QcPDS (en) |
| SIGILLUM | CUZ Sigillum - QCA2 (PWPW) | 1 h | `1.2.616.1.113725.0.0.3` | pkixQCSyntax-v2 (natural person semantics), QcCompliance, QcRetentionPeriod=20, QcSSCD, QcType=esign, QcPDS (en, pl) |
| SimplySign | Certum QCA G3 R35 (Asseco) | 24 h | QCP-n-qscd, `1.2.616.1.113527.2.4.1.15.1` | QcCompliance, QcSSCD, QcPDS (en, pl), QcType=esign |
| mSzafir | COPE SZAFIR - Kwalifikowany (KIR) | 24 h | QCP-n-qscd, `1.2.616.1.113571.1.5` | QcCompliance, **QcLimitValue = 10,000 PLN**, QcSSCD, QcPDS (pl), QcType=esign |
| doPodpisu | Centrum Kwalifikowane EuroCert | 24 h | `1.2.616.1.113791.1.2.2`, QCP-n-qscd, `0.4.0.19431.1.1.3` | QcCompliance, QcSSCD, QcType=esign |
| Trusted | Centrum Kwalifikowane EuroCert | 3 years | `1.2.616.1.113791.1.2.3`, QCP-l | QcCompliance only |
| Personal | pl.ID Authorization CA (Ministry of the Interior and Administration) | approx. 10 years | `1.2.616.1.101.5.2.1.1.1.2` | none |

What this means:

- **All five QES certificates** declare that they are qualified (`QcCompliance`), that the key is in a qualified device (`QcSSCD`) and that they are for signing (`QcType=esign`).
- **Short-term certificates issued just before signing.** With every QES provider the certificate was issued just before signing: from 0 s (Cencert – start of validity and timestamp in the same second) to 56 s (mSzafir) before the timestamp, and it is valid for 15 minutes to 24 hours. This is consistent with a "one certificate per signing session" model but does not prove it: a 24-hour certificate could in principle be used for several signatures. In the [second test round](second-round.md) (2026-12-20) each of the five providers used a different public key than on 11-30, so none keeps a persistent per-person key; together with the terms (one-time certificate in the free mode), this points to a new key for every signature. The gap between certificate issuance and the timestamp was then 1 s (Cencert) to 102 s (mSzafir).
- **SIGILLUM** is the only one that adds the `valassured-ST-certs` extension (ETSI EN 319 412-1), which marks a short-term certificate: it is valid for less time than revocation processing takes, so a relying party can decide not to check its status. SIGILLUM still includes OCSP responses.
- **mSzafir** is the only one that states a transaction value limit (`QcLimitValue`, encoded as 1 × 10⁴ PLN).
- **Cencert and SIGILLUM** do not include the ETSI policy identifier (`QCP-n-qscd`), only their own policy OIDs.
- **The SIGILLUM certificate** has no country attribute (`C`) in the subject; the others include `C=PL`.
- **All personal certificates** (QES and personal signature) contain `PNOPL-<PESEL>` in the `serialNumber` field, plus the name and surname. See [methodology.md](methodology.md#privacy).
- **The trusted signature** is not a signature of a person: the cryptographic signature is made by the Ministry of Digital Affairs with the certificate "Minister do spraw informatyzacji - pieczęć podpisu zaufanego" (policy QCP-l, i.e. a qualified certificate for a legal person, without `QcSSCD`). The person's data (name, surname, PESEL and the ePUAP login labelled "PZ ID") is written as text in the `/Reason` field of the signature dictionary, and the name and surname also in the `/Name` field.
- **The personal signature** in mObywatel and in eDO App uses the same key from the ID card (identical public key in both files). The certificate has no QCStatements, so it is not a qualified certificate.

## 5. Timestamps

| | TSA | TSA certificate issuer | TSA key | TSA policy (OID) |
|---|---|---|---|---|
| Cencert | CenCert QTSP TSA ECC | Narodowe Centrum Certyfikacji | EC P-256 | `2.5.29.32.0` (anyPolicy) |
| SIGILLUM | CUZ Sigillum - QTSU1 (signature), QTSU2 (DocTS) | CUZ Sigillum - QTSA3 | RSA 3072 | `1.2.616.1.113725.0.0.5` |
| SimplySign | Certum QTSA G3 R35 | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113527.2.4.1.14` |
| mSzafir | SZAFIR TSA | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113571.1.3` |
| doPodpisu | EuroCert QTSA RSA 2024 | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113791.1.2.9` |

Each QES provider uses its own TSA. All timestamps use SHA-256. doPodpisu reports the time with millisecond precision.
Narodowe Centrum Certyfikacji (NCCert) is the Polish national root CA operated by the National Bank of Poland.

## 6. Long-term validation (LTV)

| | Certificates in DSS | OCSP | CRL | DocTS |
|---|---|---|---|---|
| Cencert | 6 (8.5 kB; incl. two CenCert QTSP CA certificates – from 2017 and 2023 – and the TSA certificate twice) | 2 (2.9 kB) – the same response for the signer certificate stored twice, status `good` | – | – |
| SIGILLUM | 7 (11.6 kB; full chain up to NCCert) | 2 (7.6 kB), status `good` | – | ✓ |
| SimplySign | 2 (3.6 kB; signer and TSA) | – | 1 (**79.6 kB**, 1,636 revoked certificates) | ✓ |
| mSzafir | – | – | – | – |
| doPodpisu | – | – | – | – |

Validation data stored in the file makes it possible to verify the signature years later, even when the OCSP/CRL servers are gone – provided it is complete and covers the right certificate.
SimplySign stores a full CRL instead of OCSP responses, which accounts for most of its file growth. That CRL, however, was issued before the signer certificate, so it does not confirm its status (see footnote ¹).
mSzafir and doPodpisu store no validation data – the PDF reader has to fetch it online.

## 7. Visible signature stamp

| | Image | Font | Notes |
|---|---|---|---|
| Cencert | JPEG 960×237, 63.5 kB | – | "I sign with Cencert" + signature data |
| SIGILLUM | PNG 800×511 (7.9 kB) + mask 9.1 kB | **full Open Sans Regular, not subset** (130,832 B, 78 kB compressed) | largest file growth |
| SimplySign | none (text only) | Arial, subset (12.5 kB compressed) | page corners only |
| mSzafir | JPEG 720×312, **88.7 kB** | – | text rendered into the image |
| doPodpisu | PNG 908×257 (5.9 kB) + mask | Open Sans, subset (9.2 kB compressed) | smallest growth among QES |
| Trusted | PNG 570×297 (19.2 kB) + mask | Helvetica (not embedded) | top-right corner by default, overlaps the header; the position can be changed in the preview (per gov.pl and checked by the test author) |
| Personal (mObywatel) | 96×96 icon | Roboto, subset | fixed position, top-right corner, overlaps the header |
| Personal (eDO App) | PNG 380×380 (14.4 kB) + mask 13.8 kB | – | |

Stamp positions: [images/signature-positions-en.png](../../images/signature-positions-en.png).

## 8. Comparison with the Informatyk Zakładowy article

The article [„Jak darmowe podpisy kwalifikowane wyglądają w 2026 roku”](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
(in Polish) describes tests from 10 Oct 2026. The author signed a different file (PDF 1.7 with a JPG image, 100,006 B), so the growth figures are only roughly comparable. Our results from 30 Nov 2026:

| | Article (10 Oct 2026) | This test (30 Nov 2026) |
|---|---|---|
| Cencert | no stamp, +27,412 B | **image stamp present**, +95,292 B |
| SIGILLUM | full Open Sans font, +185,744 B | same, +185,746 B |
| SimplySign | text stamp, CRL 69,878 B, +119,753 B | same, CRL 79,580 B, +134,295 B |
| mSzafir | JPEG 720×312 (84,570 B), +138,710 B | JPEG 720×312 (88,659 B), +142,892 B |
| doPodpisu | +36,073 B | +36,275 B |

SimplySign's file growth is driven mainly by the growing CRL – the article author's observation is confirmed.
Cencert has added an image stamp in the meantime.

## 9. SHA-256 digests of the signed PDF files

The files themselves are not published (they contain personal data), but their digests identify which files were analysed.

| File | SHA-256 |
|---|---|
| Cencert | `4f123ef15b8d5382b04b0d08dba054df8ea74f0cca68d97ee10f1cf0235c98c1` |
| SIGILLUM | `9c1d79c9abb03356cca853399bebeb045294337861ddd699a3d0545437fc275a` |
| SimplySign | `c0e8e57b54bf397c5f77eea281fbb0bad565494ff1054dae2fccb17b52b64f3f` |
| mSzafir | `b7d7a25fb392584a4933f0888d90363fad380c8bc1f15b82a519e756cf23600b` |
| doPodpisu | `0face53062294af06f995510055beae381500ba7ae5c29b5506df3d5a8cb1c45` |
| Trusted (PAdES) | `a4d23b89a25c8b6e4f5267e59c70b1220d1833dd6eb5d6e21b34c8222e86921f` |
| Personal (mObywatel) | `61311352a6fcd8493d13a37558d6a13c1b709c56c25dcbc5665ce695a4a3c0f1` |
| Personal (eDO App) | `bccb3b569a38241d83b8ee1723e25a4f77d3d45f94199f66787f349e0f839935` |

## 10. Trusted signature in XAdES format

On podpis.gov.pl the same reference document was also signed as enveloping XAdES (*XAdES otaczający*) and enveloped XAdES (*XAdES otoczony*).
The files were analysed with [`tools/analyze_xades.py`](../../tools/analyze_xades.py).

| | Enveloping XAdES | Enveloped XAdES |
|---|---|---|
| File root | `ds:Signature` | `Dokument` in the ePUAP namespace (`…/wzor_lokalny/EPUAP-----/podpisanyPlik/`) |
| Where the PDF is | in `ds:Object`, Base64 | in `Zalacznik/DaneZalacznika`, Base64 (file name also Base64) |
| What the reference covers | the PDF bytes (`base64` transform) | the whole XML document minus the `Signature` element (XPath Filter 2.0, `subtract`) |
| Signed properties | SigningTime, **SigningCertificateV2** (SHA-512 digest, IssuerSerialV2), **SignerRoleV2**, DataObjectFormat (`application/pdf`) | SigningTime, **SigningCertificate** (SHA-256 digest), SignaturePolicyImplied, SignerRole |
| Canonicalisation / signature | exc-c14n, RSA-SHA256 | exc-c14n, RSA-SHA256 |
| Timestamp | ✗ | ✗ |
| File size | 95,710 B | 96,981 B |

Common observations:

- **The same certificate as in PAdES** – the seal "Minister do spraw informatyzacji - pieczęć podpisu zaufanego" (RSA 2048, issued by Centrum Kwalifikowane EuroCert).
- **The signer's data is structured and signed.** In XAdES the name, surname, PESEL, numeric trusted profile ID and ePUAP login are in the `PodpisZP/DaneZP/DaneZPOsobyFizycznej` element inside `ClaimedRole`, i.e. in the signed properties (the login also in `PodpisZP/DanePodpisu`). In PAdES part of this data (without the numeric profile ID) is just text in the `/Reason` field.
- **The same RSA quirk as in PAdES:** `DigestInfo` without the `NULL` parameter. The digests of both references and of `SignedInfo` match, but strict verification (OpenSSL) rejects the signature. Since it occurs in all three formats, it is a property of the signing service rather than of a single file.
- **The PDF inside is identical to the reference document** (SHA-256 matches), but Base64-encoded, so the XAdES file is approx. 43–45% larger than the PDF itself.
- **Neither variant has a timestamp, but only the enveloping one has the XAdES-B-B structure** of ETSI EN 319 132-1 (`SigningCertificateV2`, `SignerRoleV2`, `DataObjectFormat` with a MIME type). The enveloped variant uses the older `SigningCertificate` and `SignerRole` elements from XAdES 1.3.2 (ETSI TS 101 903), which EN 319 132-1 does not allow at the B-B level, and has no `DataObjectFormat` – it is a signature under the older specification, outside the baseline profile. EU DSS classifies it as XAdES-EPES (it contains `SignaturePolicyIdentifier`), see [validation-results.md](validation-results.md). The two variants are therefore produced by different generators or configurations.

| File | SHA-256 |
|---|---|
| Enveloping XAdES | `105b8fd42aa589091a3ad6269ebbc238348a13cb4564849a9658715f497dc8f2` |
| Enveloped XAdES | `6b43356778fa4a7b4b0b5d40af6bc6c73acbafb0f16a831f3d870e6e50e50266` |
