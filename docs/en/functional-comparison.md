# Functional comparison

🇵🇱 [Polski](../pl/functional-comparison.md) | 🇬🇧 **English**

Unfamiliar abbreviations and terms are explained in the [glossary](glossary.md).

Findings from the tests (30 Nov 2026 and the [second round on 20 Dec 2026](second-round.md)), complemented with observations from the article by
[Informatyk Zakładowy](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
(tests from 10 Oct 2026, in Polish). Items taken only from that article are marked **[IZ]**.

## Qualified signature in mObywatel – five providers

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu |
|---|---|---|---|---|---|
| Visible stamp on the document | image | image | text only | image | image |
| Stamp position selectable | ✓ (size too) | ✓ | 4 corners only (also per [IZ]) | ✓ (page too) | ✓ |
| Stamp size selectable | ✓ | ✗ | ✗ | ✗ | ✗ |
| Scanning the provider's QR code (or entering a code) in mObywatel and approving the operation | ✓ | ✓ | ✓ | ✓ | ✓ |
| Send the file by e-mail | link valid for 60 min | ✗ | ✗ (file is also downloaded to the phone automatically) | ✗ | attachment, only after consenting to marketing information |
| Free extra | – | – | qualified validation report (WebNotarius) | – | – |
| Long-term validation data in the file | ✓ (OCSP) | ✓ (OCSP + document timestamp) | partly (CRL predating the certificate + document timestamp) | ✗ | ✗ |
| File size growth | +95 kB | +186 kB | +134 kB | +143 kB | **+36 kB** |
| Certificate validity | 15 min | 1 h | 24 h | 24 h | 24 h |

Notes:

- **Cencert** is the only one that lets you choose not only the position but also the size (scale) of the stamp, and **mSzafir** is the only one that lets you choose the page (observations by the test author, 2026-12-20).
- **The limit of 5 free signatures is per calendar month** – the provider selection screen shows "Number of documents you can sign for free this month" (in Polish).
- **E-mails from providers** (sender, SPF/DKIM/DMARC, link vs attachment) are described in the [second round](second-round.md#e-mails-from-providers).
- **SimplySign's validation report** was confirmed in the test: the signed file came with a "qualified validation report of an electronically signed document" with a positive result, and the SHA-256 in the report matches the signed file.
- **Cencert** did not add any stamp according to the article (tests from 10 Oct 2026). In the test of 30 Nov 2026 it already added an image stamp.
- **doPodpisu – time zone bug (now fixed).** On 28 Oct 2026, three days after the switch from summer to winter time, the test author reported to EuroCert that the stamp showed a time 1 h later than the actual one. In the screenshot the signing time in Adobe is `10:23:07 +01:00`, while the stamp showed `11:23` without a zone – i.e. summer time (UTC+2) instead of the current UTC+1. In the test of 30 Nov 2026 the stamp shows `23:16 +01:00`, consistent with the timestamp, and now includes the zone. On the same day as the report, EuroCert announced a "major update" with planned maintenance on 28 Oct 2026, 22:00–00:00. Whether the fix was part of that update is unknown.
- **The order of providers on the mObywatel selection screen is not a recommendation.** According to press reports it is random ([superbiz.se.pl](https://superbiz.se.pl/wiadomosci/mobywatelem-podpiszesz-dokumenty-w-calej-ue-ministerstwo-cyfryzacji-oglosilo-wazna-decyzje-aa-56do-27na-m32V.html), in Polish). The test author's observation of 21 Dec 2026 supports this: over 5 consecutive refreshes of the "Wybierz dostawcę" (choose provider) screen the order of the 5 providers was different each time, and the first position went to doPodpisu, mSzafir, doPodpisu, mSzafir and Cencert in turn. This looks like shuffling on every view rather than rotation by day or account, but 5 tries out of 120 possible orders are too few to rule out a pattern.

## Personal and trusted signature

| | Personal signature – mObywatel | Personal signature – eDO App | Trusted signature – podpis.gov.pl |
|---|---|---|---|
| Stamp | icon + text | image | "Podpis zaufany" image |
| Position selectable | ✗ – fixed top-right corner, overlaps the document header (confirmed by the test author that it cannot be changed) | ✓ | top-right corner in the test (overlaps the header); the position can be changed in the document preview (per gov.pl and checked by the test author), the size cannot |
| File limit | PDF up to 10 MB | – | up to 25 MB, up to 5 files |
| Formats | PAdES | PAdES | PAdES, enveloped XAdES, enveloping XAdES and others |
| Timestamp | ✗ | ✗ | ✗ |

The trusted signature in the XAdES formats (enveloping and enveloped) produces an XML file with the PDF embedded inside, instead of a signed PDF. To open the document it has to be extracted (on podpis.gov.pl: add the file and choose "Pobierz plik źródłowy" – download source file). Technical details: [technical-comparison.md](technical-comparison.md#10-trusted-signature-in-xades-format).

## Which QES provider to choose?

Legally, all qualified signatures are equivalent. The differences are about convenience and the quality of the output file:

- **Smallest file and a neat stamp:** doPodpisu. Downsides: no long-term validation data and the old signature format (`adbe.pkcs7.detached`).
- **Best prepared for validation years from now:** SIGILLUM (full certificate chain, OCSP and a document timestamp), at the cost of the largest file.
- **Free validation report:** SimplySign, but the stamp is text-only and limited to a corner.
- **Shortest certificate validity (15 min) and modern cryptography (ECDSA):** Cencert.
- **mSzafir:** a solid signature with a timestamp, but without long-term validation data and with a large JPEG image.
