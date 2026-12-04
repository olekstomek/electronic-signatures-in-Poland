# Validation results in EU DSS and Adobe Acrobat Reader

🇵🇱 [Polski](../pl/validation-results.md) | 🇬🇧 **English**

On 4 Dec 2026 the same files were checked in two validators:

- **EU DSS 6.5.1** – the European Commission's local *standalone* application (the files were not sent to Commission servers), with the current EU trusted lists (LOTL) downloaded at start-up,
- **Adobe Acrobat Reader** with the EU trusted lists (EUTL) enabled.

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

For all files both validators confirmed that the document has not been modified since signing.

## What the validators confirmed

- **The PAdES levels from our analysis** match the DSS classification: Cencert B-LT, SIGILLUM and SimplySign B-LTA, mSzafir B-T, doPodpisu outside the baseline profile (DSS: `PKCS7-T`), the trusted signature and eDO App B-B.
- **The mObywatel personal signature is outside the baseline profile.** DSS classifies it as `PAdES-BES` and warns: "signing-time attribute shall not be present for PAdES-BASELINE-B signature".
- **The enveloped XAdES is outside the baseline profile.** DSS classifies it as `XAdES-EPES` (it contains a `SignaturePolicyIdentifier` element) and warns: "DataObjectFormat shall be generated for each signed data for XAdES-BASELINE-B signature".
- **The trusted signature is a seal, not a personal signature** – DSS qualifies it as `AdESealQC`.

## What analysis alone could not settle

- **The RSA quirk in the trusted signature does not matter in practice.** Despite the missing `NULL` in `DigestInfo`, DSS found the signature intact and valid (`SignatureIntact` and `SignatureValid` = true) in all three formats, and Adobe showed the PAdES signature as valid. Only strict implementations such as OpenSSL reject it.
- **The personal signature is not in the EU chain of trust.** DSS found no certificate chain to the EU trusted lists (`NO_CERTIFICATE_CHAIN_FOUND`), so it cannot assess the signature as valid without manual configuration.

## Practical conclusions

- **Validation data inside the file really matters.** Adobe fully confirmed only Cencert (B-LT with certificates and OCSP in the file). mSzafir (B-T, no validation data) got the status "unknown": the 24-hour certificate had expired and the file has no information about its status. For doPodpisu (also without validation data) DSS warned that the downloaded CRL was issued after the certificate had expired.
- **Adobe did not recognise the SIGILLUM, SimplySign and doPodpisu certificates as trusted**, although DSS with the current trusted lists confirmed them as qualified. The cause was not established. A possible explanation is an outdated copy of the trusted lists in Adobe or the way Adobe builds the certification path, but this was not verified.
- **EU DSS is the more reliable tool for assessing a qualified signature** – it uses the current trusted lists and reports the qualification according to eIDAS.
