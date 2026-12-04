# Methodology, limitations and privacy

🇵🇱 [Polski](../metodologia.md) | 🇬🇧 **English**

## Test procedure

1. The reference document `dokument-testowy/qes_test_document.pdf` was generated with
   [`generuj_dokument_testowy.py`](../../dokument-testowy/generuj_dokument_testowy.py) (ReportLab 5.0.1, DejaVu fonts).
   The script produces a byte-identical file (SHA-256 `b4e505fa323195060e2933df3ed719289d144c7a4a88285036c9f7a9feb8098c`).
2. A separate copy of the reference document was signed on 30 Nov 2026:
   - with each of the five QES providers via podpis.mobywatel.gov.pl (approved in the mObywatel app with the e-ID card over NFC),
   - with the personal signature in the mObywatel app ("Podpisz dokument") and in eDO App,
   - with the trusted signature on podpis.gov.pl in three formats: PAdES, enveloping XAdES and enveloped XAdES.
3. The PDF files were analysed with [`narzedzia/analiza_podpisow.py`](../../narzedzia/analiza_podpisow.py) and the XAdES files with [`narzedzia/analiza_xades.py`](../../narzedzia/analiza_xades.py).

## How the PAdES level was assessed

| Level | Condition | Analogy |
|---|---|---|
| B-B | signature with the `signing-certificate-v2` attribute, no timestamp | a receipt without a date |
| B-T | + signature timestamp | a receipt with a date stamp |
| B-LT | + validation data (certificates, OCSP/CRL) in the DSS dictionary | a receipt with a copy of that day's store terms |
| B-LTA | + document timestamp (DocTS) covering the DSS | everything stapled and sealed for years |

The levels in this report are an assessment based on the file structure, not the output of a certified validator.

## Limitations

- **No online validation.** Certificate status in OCSP/CRL and the trust chain to the EU trusted lists (TSL) were not checked. Only integrity (digest match) and the mathematical correctness of the signature were verified.
- **One signature per provider.** It cannot be determined whether the key is generated for every signature or only the certificate.
- **A single point in time.** Providers change their services (e.g. Cencert added a stamp between October and November 2026).
- Features described in the Informatyk Zakładowy article (e.g. e-mail delivery) were not verified separately.

For full validation, use the European Commission's demo validator (EU DSS) or Adobe Acrobat Reader.

## Privacy

**The signed files are not published in this repository.** Each of them contains the signer's personal data:

- QES and personal signature certificates contain the name, surname and `serialNumber = PNOPL-<PESEL>` in the subject,
- the trusted signature stores the name, surname, PESEL and trusted profile ID as plain text in the `/Reason` field (PAdES) or in the `PodpisZP` element (XAdES, together with the ePUAP login),
- the visible stamps show the name and surname.

This data cannot be removed without invalidating the signature, because it is covered by the signature or is part of the certificate.
If you repeat the test and want to share the results, publish the tool's output (it masks personal data), not the signed files.

The PDF tool masks: name, surname, PESEL, certificate serial number, personal key fingerprint and the `/Reason` content. The XAdES tool prints element names only, without their values.
