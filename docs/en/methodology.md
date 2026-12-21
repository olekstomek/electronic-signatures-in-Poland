# Methodology, limitations and privacy

🇵🇱 [Polski](../pl/methodology.md) | 🇬🇧 **English**

Unfamiliar abbreviations and terms are explained in the [glossary](glossary.md).

## Test procedure

1. The reference document `test-document/qes_test_document.pdf` was generated with
   [`generate_test_document.py`](../../test-document/generate_test_document.py) (ReportLab 5.0.1, DejaVu fonts).
   In the author's environment (ReportLab 5.0.1, the same DejaVu font version) the script produces a byte-identical file; a different font version gives a different hash (reference SHA-256 `b4e505fa323195060e2933df3ed719289d144c7a4a88285036c9f7a9feb8098c`).
2. A separate copy of the reference document was signed on 30 Nov 2026:
   - with each of the five QES providers via podpis.mobywatel.gov.pl (approved in the mObywatel app with the e-ID card over NFC),
   - with the personal signature in the mObywatel app ("Podpisz dokument") and in eDO App,
   - with the trusted signature on podpis.gov.pl in three formats: PAdES, enveloping XAdES and enveloped XAdES.
3. On 20 Dec 2026 ([second round](second-round.md)) separate copies were signed again with the five QES providers to compare keys and validate the signatures right after signing.
4. The PDF files were analysed with [`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py) and the XAdES files with [`tools/analyze_xades.py`](../../tools/analyze_xades.py).

## How the PAdES level was assessed

| Level | Condition | Analogy |
|---|---|---|
| B-B | `SubFilter` = `ETSI.CAdES.detached`, `signing-certificate-v2` (or v1) attribute, no `signing-time` attribute (time in `/M`), no timestamp | a receipt without a date |
| B-T | + signature timestamp | a receipt with a date stamp |
| B-LT | + validation data (certificates, OCSP/CRL) in the DSS dictionary | a receipt with a copy of that day's store terms |
| B-LTA | + document timestamp (DocTS) covering the DSS | everything stapled and sealed for years |

The levels in this report are an assessment based on the file structure, not the output of a certified validator.

## Limitations

- **The repository tools work offline.** They do not check certificate status in OCSP/CRL or the trust chain to the EU trusted lists (TSL), only integrity and the mathematical correctness of the signature. Full validation was done separately in EU DSS and Adobe – see [validation-results.md](validation-results.md).
- **Two signatures per QES provider (2026-11-30 and 2026-12-20).** The key is known to change between sessions; within one session the terms provide for one signature per certificate, which was not verified by a test.
- **Two points in time.** Providers change their services (e.g. Cencert added a stamp between October and November 2026), so the results may become outdated.
- E-mail delivery was checked in the [second round](second-round.md); the approval in the mObywatel app (QR code or a code to enter, then approving the operation) was confirmed by the test author for all five providers.

For full validation, use the European Commission's demo validator (EU DSS) or Adobe Acrobat Reader.

## Validators and their versions

The EU DSS code is in two European Commission GitHub repositories (both LGPL-2.1):

- [esig/dss](https://github.com/esig/dss) – a Java library that creates and validates AdES signatures and handles trusted lists and OCSP/CRL. It is the engine that other applications use.
- [esig/dss-demonstrations](https://github.com/esig/dss-demonstrations) – demo applications built on that library: the web application (*dss-demo-webapp*; *dss-demo-bundle* is that application packaged with a Tomcat server and a Java runtime) and the *standalone* application. This repository's [release notes](https://github.com/esig/dss-demonstrations/releases) link to the ready-made *dss-demo-bundle* package, while the *standalone* application (used in the test) is downloaded from the [European Commission page](https://ec.europa.eu/digital-building-blocks/DSS/webapp-demo/signature-standalone).

Analogy: the library is the engine, and the demo application is the car the engine is built into.

The validation result can depend on the DSS version, because new releases change the validation policy rules and the handling of trusted lists. It also depends on the state of the trusted lists and OCSP/CRL responses on the validation day. That is why we record the version used in each round:

| Round | Signing | Validation | EU DSS | Adobe Acrobat Reader |
|---|---|---|---|---|
| 1 ([results](validation-results.md)) | 2026-11-30 | 2026-12-04; re-validated in EU DSS 2026-12-20 | 6.5.1 (*standalone*) | 26.003.22182 |
| 2 ([description](second-round.md)) | 2026-12-20 | 2026-12-20 | 6.5.1 (*standalone*) | 26.003.22210 |

Both rounds were checked with the same EU DSS version, so differences in the EU DSS results do not come from a change of program version (the trusted lists were, however, downloaded afresh before each validation). Adobe Acrobat Reader updated itself between the rounds. DSS 6.5.2 was released on 2026-12-18 ([release in esig/dss-demonstrations](https://github.com/esig/dss-demonstrations/releases)), two days before the second round, and was not used.

## How to check the trusted signature in EU DSS and Adobe

Our analysis showed that the RSA signature in the trusted signature fails strict OpenSSL verification (no `NULL` in `DigestInfo`).
Whether the validators used by people and authorities accept it can be checked as follows:

1. **EU DSS (the European Commission's reference validator).** The safest option is to run it locally: download the *standalone* application from the [European Commission page](https://ec.europa.eu/digital-building-blocks/DSS/webapp-demo/signature-standalone) or the *dss-demo-bundle* package (linked in the [esig/dss-demonstrations release notes](https://github.com/esig/dss-demonstrations/releases)) and open "Validate a signature". The online version (`ec.europa.eu/digital-building-blocks/DSS/webapp-demo/validation`) also works, but it sends the file to European Commission servers – and the signed file contains the PESEL. In the *Detailed report*, check the *Cryptographic verification* / *Signature intact* block: `PASSED` means DSS accepts this `DigestInfo`.
2. **Adobe Acrobat Reader.** Open the PDF, the "Signatures" panel, "Validate all". A message about a modified or corrupted document would mean the signature is rejected; "Document has not been modified" means it is accepted cryptographically. The identity status (trusted / unknown) is a separate matter: it depends on enabling the EU trusted lists in *Preferences → Trust Manager*.
3. XAdES files can be checked in EU DSS the same way as PDFs; Adobe does not support them.

## Privacy

**The signed files are not published in this repository.** Each of them contains the signer's personal data:

- QES and personal signature certificates contain the name, surname and `serialNumber = PNOPL-<PESEL>` in the subject,
- the trusted signature stores the name, surname, PESEL and ePUAP login as plain text in the `/Reason` field (PAdES) or in the `PodpisZP` element (XAdES, additionally with the numeric trusted profile ID),
- the `/Name` entry of the signature dictionary contains the name and surname (trusted signature, SimplySign, personal signature in mObywatel),
- the visible stamps show the name and surname.

This data cannot be removed without invalidating the signature, because it is covered by the signature or is part of the certificate.
If you repeat the test and want to share the results, publish the tool's output (it masks personal data), not the signed files.

The PDF tool masks: name, surname, PESEL, certificate serial number, personal key fingerprint and the `/Reason` content. The XAdES tool prints element names only, without their values.
