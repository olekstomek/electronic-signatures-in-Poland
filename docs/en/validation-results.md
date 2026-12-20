# Validation results in EU DSS and Adobe Acrobat Reader

🇵🇱 [Polski](../pl/validation-results.md) | 🇬🇧 **English**

Unfamiliar abbreviations and terms are explained in the [glossary](glossary.md).

On 4 Dec 2026 the same files were checked in two validators:

- **EU DSS 6.5.1** – the European Commission's local *standalone* application (the files were not sent to Commission servers), with the current EU trusted lists (LOTL) downloaded before validation (the Polish list loaded correctly),
- **Adobe Acrobat Reader 26.003.22182** (the latest version on the test date) with the EU trusted lists (EUTL) enabled. XAdES files cannot be opened in it – Adobe reports an unsupported file type.

Validation took place 4 days after signing, so the certificates valid for 15 min – 24 h had already expired. This is a good test of whether a signature "outlives" its certificate.

The validation reports are not published because they contain the signer's name and PESEL.

## Summary

| | Format per DSS | DSS result | Qualification per DSS | Adobe result |
|---|---|---|---|---|
| Cencert | PAdES-BASELINE-LT | ✅ TOTAL_PASSED | QESig | ✅ valid, "Qualified Electronic Signature", LTV |
| SIGILLUM | PAdES-BASELINE-LTA | ✅ TOTAL_PASSED | QESig | ⚠️ validity unknown – "certificate is not trusted" |
| SimplySign | PAdES-BASELINE-LTA | ✅ TOTAL_PASSED | QESig | ⚠️ validity unknown – "certificate is not trusted" |
| mSzafir | PAdES-BASELINE-T | ✅ TOTAL_PASSED | QESig | ⚠️ validity unknown – revocation not checked |
| doPodpisu | PKCS7-T | ✅ TOTAL_PASSED | QESig | ⚠️ validity unknown – "certificate is not trusted" |
| Trusted signature (PAdES) | PAdES-BASELINE-B | ✅ TOTAL_PASSED | AdESealQC | ✅ valid (no LTV) |
| Trusted signature (enveloping XAdES) | XAdES-BASELINE-B | ✅ TOTAL_PASSED | AdESealQC | – (Adobe does not support XAdES) |
| Trusted signature (enveloped XAdES) | XAdES-EPES | ✅ TOTAL_PASSED | AdESealQC | – |
| Personal signature (mObywatel) | PAdES-BES | ⚪ INDETERMINATE (NO_CERTIFICATE_CHAIN_FOUND) | not applicable | ✅ valid¹ |
| Personal signature (eDO App) | PAdES-BASELINE-B | ⚪ INDETERMINATE (NO_CERTIFICATE_CHAIN_FOUND) | not applicable | ✅ valid¹ |

DSS labels: **QESig** – qualified electronic signature, **AdESealQC** – advanced electronic seal supported by a qualified certificate.

¹ Only because on the test computer the signer's certificate had been added manually to Adobe's trusted certificates ("directly trusted … trust anchor"). By default Adobe does not know the issuer (pl.ID Authorization CA).

For all PDF files both validators, and for the XAdES files EU DSS, confirmed that the document has not been modified since signing.

## What the validators confirmed

- **The PAdES levels from our analysis** match the DSS classification: Cencert B-LT, SIGILLUM and SimplySign B-LTA, mSzafir B-T, doPodpisu outside the baseline profile (DSS: `PKCS7-T`), the trusted signature and eDO App B-B.
- **The mObywatel personal signature is outside the baseline profile.** DSS classifies it as `PAdES-BES` and warns: "signing-time attribute shall not be present for PAdES-BASELINE-B signature".
- **The enveloped XAdES is outside the baseline profile.** DSS classifies it as `XAdES-EPES` (it contains a `SignaturePolicyIdentifier` element) and warns: "DataObjectFormat shall be generated for each signed data for XAdES-BASELINE-B signature".
- **The trusted signature is a seal, not a personal signature** – DSS qualifies it as `AdESealQC`.
- **SIGILLUM's short-term certificate does not need a status check.** DSS reports: "The revocation data check has been skipped for the certificate!", which corresponds to the `valassured-ST-certs` extension.

## What analysis alone could not settle

- **The RSA quirk in the trusted signature does not matter in practice.** Despite the missing `NULL` in `DigestInfo`, DSS found the signature intact and valid (`SignatureIntact` and `SignatureValid` = true) in all three formats, and Adobe showed the PAdES signature as valid. Only strict implementations such as OpenSSL reject it.
- **The personal signature is not in the EU chain of trust.** DSS found no certificate chain to the EU trusted lists (`NO_CERTIFICATE_CHAIN_FOUND`), so it cannot assess the signature as valid without manual configuration.

## Practical conclusions

- **Validation data inside the file really matters.** Among the qualified signatures, Adobe fully confirmed only Cencert (B-LT with certificates and OCSP in the file). mSzafir (B-T, no validation data) got the status "unknown": the 24-hour certificate had expired and the file has no information about its status. For doPodpisu (also without validation data) DSS warned that the downloaded CRL was issued after the certificate had expired – it still accepted it, because the EuroCert CRL has the ExpiredCertsOnCRL extension (the list also covers expired certificates).
- **Embedded data must cover the right certificate.** DSS used the OCSP responses stored in the Cencert and SIGILLUM files. It did not accept the CRL embedded by SimplySign, because it was issued before the signer certificate, and fetched an OCSP response online instead. SimplySign's result therefore depended on the OCSP server being available on the day of validation.
- **A trusted signature without a timestamp can only be verified for a limited time.** Adobe states that the signature "will expire" after 12 Feb 2027, together with the seal certificate, and DSS gives the same date as the maximum validity time.
- **Adobe did not recognise the SIGILLUM, SimplySign and doPodpisu certificates as trusted**, although DSS with the current trusted lists confirmed them as qualified. The cause was not established, but there is a pattern: Adobe did not trust the three providers whose CA certificates are the newest (Certum QCA G3 R35 from Dec 2024, EuroCert QCA06 from May 2025, CUZ Sigillum QCA2 from Mar 2026), and it did trust signatures issued by older CAs (2017–2023: Cencert, mSzafir, the EuroCert CA used for the trusted signature). This fits the hypothesis of an outdated copy of the trusted lists in Adobe, but it was not verified.
- **EU DSS is the more reliable tool for assessing a qualified signature** – it uses the current trusted lists and reports the qualification according to eIDAS.

## Validation right after signing and after 20 days (2026-12-20)

In the [second test round](second-round.md) the new signatures were checked within minutes of signing, while the certificates were valid, and the 11-30 files were re-validated in EU DSS:

- **EU DSS:** all results unchanged (TOTAL_PASSED, QESig, same levels), both for the new files and for the 11-30 files after 20 days. KIR's and Certum's OCSP servers still responded for certificates that had expired 19 days earlier.
- **Adobe:** right after signing mSzafir is a valid qualified signature ("not LTV enabled and will expire after 2026/12/21 14:58"), so the "unknown" status of 12-04 was caused by the expired certificate and the missing LTV data. SIGILLUM, SimplySign and doPodpisu are untrusted even with a valid certificate, which rules out expiry as the cause and strengthens the hypothesis that their CAs are missing from Adobe's trust source.
