# Electronic signatures in Poland – a technical comparison

🇵🇱 [Polski](README.md) | 🇬🇧 **English**

A hobby comparison of the free electronic signatures available to citizens in Poland:

- **qualified electronic signatures (QES) in the mObywatel app** from five providers: Cencert (Enigma), SIGILLUM (PWPW), SimplySign (Asseco Data Systems), mSzafir (KIR) and doPodpisu (EuroCert),
- the **personal signature** (*podpis osobisty*) from the Polish electronic ID card (e-dowód), made in the mObywatel and eDO App apps,
- the **trusted signature** (*podpis zaufany*) made on podpis.gov.pl in PAdES, enveloping XAdES and enveloped XAdES formats.

Abbreviations and terms (e.g. PAdES, B-LTA, CRL, PESEL) are explained in the [glossary](docs/en/glossary.md).

The same reference PDF was signed with each method, and the resulting signatures were analysed:
PAdES format, cryptography, certificates, timestamps, long-term validation data and the visible signature stamp.

## Key findings

1. **Every QES provider issues a short-term certificate just before signing** (0 s to about 2 minutes earlier) – valid for 15 minutes (Cencert), 1 hour (SIGILLUM) or 24 hours (SimplySign, mSzafir, doPodpisu). The [second test round](docs/en/second-round.md) (2026-12-20) showed that **every provider used a new key**: none keeps a persistent per-person key.
2. **PAdES levels differ:** SIGILLUM and SimplySign have the B-LTA structure, but only SIGILLUM contains complete data for validation years from now (SimplySign lacks the CA certificate, and its embedded CRL predates the certificate, so EU DSS did not accept it), Cencert B-LT, mSzafir B-T, and doPodpisu uses the older `adbe.pkcs7.detached` format, outside the PAdES baseline profile.
3. **Among QES providers, file size grows by +36 kB (doPodpisu) up to +186 kB (SIGILLUM).** The causes are embedded images, a non-subset font (SIGILLUM) or a full CRL (SimplySign).
4. **The trusted signature is a seal of the Ministry of Digital Affairs**, not a signature of the person. The signer's data (including the PESEL national ID number and the ePUAP login) is stored as plain text in the `/Reason` field (PAdES) or in the signed `PodpisZP` element (XAdES). In all three formats the signature fails strict RSA verification in OpenSSL (missing `NULL` parameter in `DigestInfo`), although the digests match.
5. **The personal signature** in mObywatel and eDO App uses the same key from the ID card chip (ECDSA P-384), without a timestamp. The mObywatel version adds a `signing-time` attribute, which the PAdES baseline profile does not allow, so it formally falls outside that profile.
6. **Validation in EU DSS 6.5.1 confirmed** all five qualified signatures (QESig) and the PAdES levels from the analysis. Among the qualified signatures, Adobe Acrobat Reader fully confirmed only Cencert, and right after signing also mSzafir (until its certificate expires). Adobe treats SIGILLUM, SimplySign and doPodpisu as untrusted even while the certificate is valid – details in [docs/en/validation-results.md](docs/en/validation-results.md) and [docs/en/second-round.md](docs/en/second-round.md).

![Signature stamp positions](images/signature-positions-en.png)

## Contents

| Path | Description |
|---|---|
| [docs/en/glossary.md](docs/en/glossary.md) | Glossary of abbreviations and terms (PAdES, B-LTA, CRL, PESEL, mObywatel…) |
| [docs/en/signature-types.md](docs/en/signature-types.md) | How qualified, personal and trusted signatures differ |
| [docs/en/technical-comparison.md](docs/en/technical-comparison.md) | Detailed technical results |
| [docs/en/functional-comparison.md](docs/en/functional-comparison.md) | Comparison from the user's perspective |
| [docs/en/validation-results.md](docs/en/validation-results.md) | Validation results in EU DSS and Adobe Acrobat Reader |
| [docs/en/second-round.md](docs/en/second-round.md) | Second test round (2026-12-20): new keys, validation right after signing, provider e-mails |
| [docs/en/methodology.md](docs/en/methodology.md) | Test procedure, limitations and privacy |
| [test-document/](test-document/) | Reference PDF, the script that generates it, and its SHA-256 |
| [tools/analyze_pdf_signatures.py](tools/analyze_pdf_signatures.py) | PDF signature analysis script (masks personal data; output keys are in Polish) |
| [tools/analyze_xades.py](tools/analyze_xades.py) | XAdES signature analysis script (prints no personal data) |

The Polish versions of the documents are in [docs/pl/](docs/pl/).

## Why are the signed files not included?

Every signed file contains the signer's name and **PESEL** (in the certificate or in the signature itself).
This data cannot be removed without invalidating the signature, so the repository only contains the reference document,
the analysis results and the SHA-256 digests of the signed files. Details: [docs/en/methodology.md](docs/en/methodology.md#privacy).

## How to repeat the test

```bash
pip install -r tools/requirements.txt

# 1. (optional) check that the generator reproduces the reference file – in a temporary directory,
#    so the file in the repository is not overwritten; the digest should match SHA256SUMS
REPO=$PWD; (cd "$(mktemp -d)" && python3 "$REPO/test-document/generate_test_document.py" && sha256sum qes_test_document.pdf)
cat test-document/SHA256SUMS

# 2. sign separate copies of it and save them e.g. in signed/ (ignored by git)

# 3. analyse
python3 tools/analyze_pdf_signatures.py test-document/qes_test_document.pdf signed/*.pdf > result.json
python3 tools/analyze_xades.py test-document/qes_test_document.pdf signed/*.xml > result-xades.json
```

The generator uses DejaVu fonts from `/usr/share/fonts/truetype/dejavu/` (package `fonts-dejavu-core`).
A different ReportLab or font version may produce a file with a different digest – in that case use the file from the repository.

## Sources

- [Jak darmowe podpisy kwalifikowane wyglądają w 2026 roku – Informatyk Zakładowy](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/) (Polish)
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany) (Polish)
- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany) (Polish)
- ETSI EN 319 142-1 – PAdES baseline (current version V1.2.1, 2024-01); the ETSI standards in this series are listed on the [ETSI ESI committee page](https://portal.etsi.org/esi/esi_activities.asp) and can be downloaded free of charge via the [ETSI standards search](https://www.etsi.org/standards-search)
- ETSI EN 319 412-1/-2/-5 – certificate profiles and QCStatements
- ETSI EN 319 411-2 – qualified certificate policies (QCP-n-qscd, QCP-l)
- ETSI EN 319 132-1 – XAdES baseline

Further sources are listed in the individual documents.

## License

[MIT](LICENSE)
