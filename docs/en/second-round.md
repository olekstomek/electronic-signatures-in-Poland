# Second test round (2026-12-20)

🇵🇱 [Polski](../pl/second-round.md) | 🇬🇧 **English**

Abbreviations and terms are explained in the [glossary](glossary.md).

On 2026-12-20 (approx. 14:40–15:20 Polish time) the same reference file `test-document/qes_test_document.pdf`
(SHA-256 `b4e505fa…098c`) was signed again with all five QES providers at podpis.mobywatel.gov.pl.
The goals of this round, planned after the first test, were:

1. to check whether a provider uses a **persistent key** assigned to the person or creates a new one for each session,
2. to validate the signatures **right after signing**, while the certificates are still valid (in EU DSS and Adobe), and compare this with the validation after the certificates expired from the [first round](validation-results.md),
3. to re-validate the files from 2026-11-30 in EU DSS (20 days after signing),
4. to complete the user-interface observations (stamp position and size, e-mail delivery).

The files were analysed with the same tool as in the first round ([`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py)).
Signed files, validation reports and e-mails are not published because they contain personal data.

## 1. Key results

- **Every provider used a new key.** For all five providers the public key in the 2026-12-20 certificate differs from the one in the 2026-11-30 certificate. No provider keeps a persistent per-person key between sessions. Together with the terms (below), this points to a new key for every signature, although only two sessions were observed.
- **The terms of all five providers describe the free-mode certificate as one-time**, although none explicitly mentions generating a new key. KIR and EuroCert: "only a one-time qualified certificate is issued". Certum: "after the signature is created (or the signing process is interrupted), no further (or new) signature based on this certificate can be created". PWPW's terms describe the "one-time mobile signature" as one that "allows a single electronic signature to be created", with a certificate valid for 1 hour. Cencert states that the certificate is "valid only for the time needed to create the requested signatures (no more than 15 minutes)" and for that reason "is not subject to the revocation procedure".
- **The implementations did not change.** Format, PAdES level, algorithms, key sizes, policies, QCStatements, issuers (same CA key identifiers), signature reservations and library traces are the same as on 2026-11-30. Only time-dependent data and user choices (stamp position and size) differ.
- **SimplySign's CRL issue repeated in both rounds.** The embedded CRL again predates the certificate: issued at 11:00 UTC, certificate issued at 14:14 UTC. EU DSS again did not use it and fetched an OCSP response online. This suggests systematic behaviour rather than a one-off in the first round.
- **Adobe right after signing rules out expiry as the cause.** mSzafir, which had an "unknown" status on 2026-12-04, is a valid qualified signature right after signing. Its earlier status was caused by the certificate's expiry and the missing LTV data. SIGILLUM, SimplySign and doPodpisu are "not trusted" even while the certificate is still valid, so the problem is trust – most likely their CAs missing from Adobe's trust source, which is unconfirmed (details in section 5).

## 2. Comparison with the first round

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu |
|---|---|---|---|---|---|
| New public key | ✓ | ✓ | ✓ | ✓ | ✓ |
| Certificate validity | 15 min (unchanged) | 1 h (unchanged) | 24 h (unchanged) | 24 h (unchanged) | 24 h (unchanged) |
| Certificate issued → timestamp (11-30 / 12-20) | 0 s / 1 s | 3 s / 3 s | 12 s / 52 s | 56 s / 102 s | 8 s / 9 s |
| Level according to EU DSS | PAdES-BASELINE-LT | PAdES-BASELINE-LTA | PAdES-BASELINE-LTA | PAdES-BASELINE-T | PKCS7-T |
| File growth (11-30 → 12-20) | +95,292 → **+113,650 B** | +185,746 → +185,759 B | +134,295 → +139,013 B | +142,892 → +142,619 B | +36,275 → +36,245 B |
| Signature TSA (11-30 → 12-20) | unchanged | QTSU1 → **QTSU4** | unchanged | unchanged | unchanged |

Notes:

- **The time between certificate issuance and signing** is constant for Cencert, SIGILLUM and doPodpisu (a few seconds), while for SimplySign and mSzafir it varies between rounds (12–102 s). This suggests that with these two providers the certificate is created before another step that needs user action, so the gap depends on the user's pace. This is inferred from the times in the files, not from provider documentation.
- **Cencert:** the larger file is caused by a larger stamp. This time a bigger scale was chosen: a 1077×657 JPEG (81.8 kB) instead of 960×237 (63.5 kB), and a 359×219 pt field instead of 320×79 pt.
- **SimplySign:** the CRL grew from 79.6 to 85.0 kB (from 1,636 to 1,740 revoked certificates in 20 days), which is the main reason for the larger file. This time the stamp was placed in the top-left corner.
- **SIGILLUM** rotates timestamp units: on 11-30 the signature timestamp came from QTSU1 and the document timestamp from QTSU2; on 12-20 from QTSU4 and QTSU3. All share the same issuer (CUZ Sigillum - QTSA3) and policy.

## 3. EU DSS validation

EU DSS 6.5.1 (standalone application), trusted lists refreshed online before validation. Warnings in the refresh log concern other countries' lists only (malformed certificates on the AT list, BG list not downloaded due to a connection timeout); the Polish list loaded correctly.

| | Right after signing (12-20) | 11-30 files after 20 days | Revocation data used by DSS (12-20 / 11-30 files) |
|---|---|---|---|
| Cencert | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP from the file / OCSP from the file |
| SIGILLUM | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | check skipped for the signer certificate (`valassured-ST-certs`); OCSP for TSA certificates from the file and online |
| SimplySign | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP online (embedded CRL not used) / same |
| mSzafir | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP online / OCSP online |
| doPodpisu | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP online (CRL only for the OCSP responder's certificate) / CRL online |

Conclusions:

- **Results are stable over time.** After 20 days the format, qualification and result are the same as right after signing and on 2026-12-04.
- **Cencert and SIGILLUM do not depend on the network for the signer certificate.** Cencert: DSS verifies it from the embedded OCSP response, including for the 11-30 files. SIGILLUM: the check is not required (`valassured-ST-certs`), and DSS checked the TSA certificates partly from the file and partly online.
- **mSzafir and SimplySign depend on the providers' OCSP servers.** For certificates that had expired 19 days earlier, KIR's and Certum's OCSP servers still responded. That is good news, but no guarantee for the years ahead.
- **doPodpisu:** for a fresh certificate DSS used OCSP (it fetched the CRL only for the OCSP responder's certificate); for an expired one only the CRL (EuroCert keeps expired certificates on it, `ExpiredCertsOnCRL` extension).
- **The doPodpisu warning repeats:** "The signed attribute: 'signing-certificate' is absent!" – consistent with the `adbe.pkcs7.detached` format found in the first round.

## 4. SimplySign qualified validation report

As on 11-30, SimplySign attached a "Qualified validation report of an electronically signed document" (in Polish) with a positive result, generated by the WebNotarius service (Certum) about 38 s after the timestamp.
The report is a PDF sealed with "Certum Seal for QESValidation Report" (Asseco Data Systems) and timestamped by Certum QTSA G3 R35. The SHA-256 hash in the report matches the signed file.

## 5. Adobe Acrobat Reader right after signing

Validation within 4 minutes of signing, Adobe Acrobat Reader 26.003.22210 with EU trusted lists enabled.

| | Adobe result 12-20 (certificate valid) | Adobe result 12-04 (certificate expired) | Chain shown by Adobe |
|---|---|---|---|
| Cencert | ✅ valid, QES, "LTV enabled" | ✅ valid, QES, LTV | CenCert QTSP CA → signer |
| mSzafir | ✅ **valid, QES**, but "not LTV enabled and will expire after 2026/12/21 14:58"; timestamp not verified | ⚠️ validity unknown | COPE SZAFIR - Kwalifikowany → signer |
| SIGILLUM | ⚠️ validity unknown, "certificate is not trusted" | ⚠️ same | NCCert → CUZ Sigillum - QCA2 → signer (chain built but not trusted) |
| SimplySign | ⚠️ validity unknown, "not trusted" | ⚠️ same | signer certificate only (no CA) |
| doPodpisu | ⚠️ validity unknown, "not trusted" | ⚠️ same | signer certificate only (no CA) |

What this shows:

- **mSzafir: the "unknown" status of 12-04 was caused by expiry.** Adobe itself announces that the signature "will expire" on 12-21 at 14:58, together with the certificate, because the file has no revocation data. After that Adobe will show it as "unknown", while DSS (which fetches OCSP online) still reports it as valid.
- **SIGILLUM, SimplySign and doPodpisu: a trust problem, not expiry.** Even with a valid certificate Adobe does not recognise their CAs. SimplySign and doPodpisu do not include the CA certificate in the file, so Adobe cannot even build a chain. SIGILLUM includes the whole chain up to NCCert, yet Adobe still does not trust it. This fits the first-round hypothesis: all three CAs are the newest (12.2024–03.2026), while the trusted Cencert and KIR CAs are older. The cause on Adobe's side is still unconfirmed.
- **SimplySign's document timestamp** was shown as valid because on the test computer the Certum QTSA G3 R35 certificate was in Adobe's trusted certificates ("directly trusted … trust anchor"). This is not the default.

## 6. User interface and file delivery (observations by the test author)

| | Stamp position | Stamp size | E-mail delivery | Other |
|---|---|---|---|---|
| Cencert | anywhere | ✓ adjustable | download link, valid 60 min | – |
| SIGILLUM | anywhere | ✗ | ✗ | – |
| SimplySign | one of 4 corners | ✗ | ✗ | file is also downloaded to the phone automatically; qualified validation report; survey after signing |
| mSzafir | anywhere, **including page choice** | ✗ | ✗ | – |
| doPodpisu | anywhere | ✗ | attachment, but only after consenting to commercial and marketing information from EuroCert | – |

- **The free-signature limit is per calendar month.** The provider selection screen says (in Polish): "Number of documents you can sign for free this month: 3."
- **Page choice for the stamp** was observed only in mSzafir. A multi-page test document would show whether other providers allow a stamp beyond the first page.
- **Providers promote their paid services** after the signature is completed.

### E-mails from providers

| | Cencert | doPodpisu | Trusted profile (trusted signature) |
|---|---|---|---|
| Sender | `rejestracja-cencert@cencert.pl` | `noreply@dopodpisu.pl` (sent via SendGrid) | `powiadomienia@pz.gov.pl` |
| Content | download link from Cencert's server, valid 60 min, files deleted afterwards | signed PDF as an attachment | **security notification** without the document: signer login (masked), date and type of signature, contact if it wasn't you |
| SPF / DKIM / DMARC | pass / pass (`cencert.pl`) / pass (p=quarantine) | pass / pass (`dopodpisu.pl` and `sendgrid.info`) / pass (p=quarantine) | pass / pass (`pz.gov.pl`) / pass (p=quarantine) |
| File identical to the downloaded one | not checked | ✓ identical SHA-256 | n/a |

All three domains have correctly configured mail authentication and a DMARC `quarantine` policy.
Cencert's model (link valid for 60 min) leaves no copy of the document in the mailbox. doPodpisu sends the file as an attachment, so a copy with personal data stays in the mailbox and passes through the mailing intermediary (SendGrid).
The trusted profile sends only a notification, similar to login alerts in online banking.

## 7. Still unknown

- Whether in a paid mode that allows several signatures with one certificate (doPodpisu: up to 5 files within 24 h) all signatures use the same key. In the free mode the terms provide for one signature per certificate, which was not verified by a test.
- How providers handle a multi-page document (page choice for the stamp).
- Why Adobe does not trust three CAs that are on the EU trusted list.

## 8. SHA-256 hashes of the signed files (2026-12-20)

| File | SHA-256 |
|---|---|
| Cencert | `405c1b55bb33866eadff465447f3059f6c3581644dd9fff6204a971376d00998` |
| SIGILLUM | `04fc6e20168266a3f65fd88ccc40d214596836864bfb02afc4146634dbacb76d` |
| SimplySign | `f87d3dcbe4c00435b71a2d7a2e1a71c6bf64e0e044563193b0b86a78aa5f428e` |
| mSzafir | `5143aaf0963bbde2b7da559fd4e1bc4a6808202b2b164136d5d75fe6dc987022` |
| doPodpisu | `0b002b88f1a8901770ad9cac0e6ac4b894d0a5dcd45cd3964caff4427a19286f` |

## Sources

- Terms of the "Qualified signature in the mObywatel app" service – Asseco Data Systems (Certum), version 1.0, valid from 2025-10-23 (in Polish)
- Terms of the "Qualified signature in the mObywatel app" service – EuroCert, version 1, valid from 2025-10-18 (in Polish)
- Terms of the mSzafir service – KIR (version of 2025-09-23, in Polish)

- [Rules of the one-time signature service via mObywatel – Cencert (in Polish)](https://www.cencert.pl/zasady-realizacji-podpisu-jednorazowego-mobywatel/)
- Terms of the qualified mobile signature service – PWPW S.A. (valid from 2026-06-10, in Polish), [sigillum.pl](https://sigillum.pl/binaries/content/assets/Pliki/Regulaminy/Regulamin_swiadczenia_uslugi_podpis_zdalny.a.pdf)
