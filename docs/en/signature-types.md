# Types of electronic signatures in Poland

🇵🇱 [Polski](../pl/signature-types.md) | 🇬🇧 **English**

Unfamiliar abbreviations and terms are explained in the [glossary](glossary.md).

The test compared three kinds of signature that a citizen can make for free.
The easiest way to tell them apart is to ask: **whose key signs the document, and who vouches for the identity?**

| | Qualified signature (QES) | Personal signature (*podpis osobisty*) | Trusted signature (*podpis zaufany*) |
|---|---|---|---|
| Where the key is | in the provider's HSM (remote signing – the mObywatel variant) | in the e-ID card chip | with the state (seal of the Ministry of Digital Affairs) |
| Whom the certificate names | you (name, surname, PESEL) | you (name, surname, PESEL) | the Ministry; your data is in the signature content |
| Legal basis | eIDAS (EU) | Polish law | Polish law |
| Legal effect | equivalent to a handwritten signature across the EU | equivalent to a handwritten signature in dealings with public administration | for official matters; gov.pl states it has no legal effect in private matters |
| Free way to make it | mObywatel (app or podpis.mobywatel.gov.pl) | mObywatel ("Podpisz dokument"), eDO App, podpis.gov.pl | podpis.gov.pl with a trusted profile (*profil zaufany*) |

A payments analogy: the personal signature works like an EMV card in a terminal (the chip computes the cryptogram),
the qualified signature in mObywatel like a cloud card payment where the physical card only confirms identity,
and the trusted signature like a PDF transfer confirmation that the bank seals on the customer's behalf.

## Qualified signature in mObywatel

- There are five providers to choose from: Cencert (Enigma), SimplySign (Asseco Data Systems), SIGILLUM (PWPW), mSzafir (KIR) and doPodpisu (EuroCert). At launch there were four; doPodpisu was added later.
- 5 documents per month can be signed for free, for private matters only. The document must be a PDF of up to 5 MB.
- Requirements: legal age, an e-ID card with an electronic layer, mDowód (the digital ID) in the app and a phone with NFC.
- Identity is confirmed by holding the e-ID card against the phone. The provider then issues a short-term qualified certificate (in this test: 15 minutes to 24 hours) and creates the signature in its qualified device (HSM).
- Signing can be started on a computer at podpis.mobywatel.gov.pl and approved on the phone.

## Personal signature

- Requires an e-ID card with a personal signature certificate (it has to be requested in the ID application and activated by setting PIN2) and a 6-digit PIN2.
- In the mObywatel app the service is called "Podpisz dokument" (Sign a document) and accepts PDF files of up to 10 MB. The personal signature can also be made on a computer with a card reader (the e-dowód software, incl. "E-dowód podpis elektroniczny") and in PWPW's eDO App.
- The key never leaves the ID card chip. In this test mObywatel and eDO App used the same key.
- When used with private persons or companies, the other party has to agree to this form of signature.

## Trusted signature

- Requires a valid trusted profile. The gov.pl service is free.
- podpis.gov.pl accepts files of up to 25 MB (up to 5 files, 25 MB in total) and supports PAdES, enveloped and enveloping XAdES, and other formats.
- According to gov.pl, the trusted signature works for official matters and dealings with public administration, but not for private matters (e.g. contracts with a company or a private person).
- Technically it is a **seal of the Ministry of Digital Affairs**, not a signature of the person: in this test the signer's data (name, surname, PESEL, ePUAP login) was written as plain text in the `/Reason` field of the PAdES signature, and in XAdES in the signed `PodpisZP` element (which also holds the numeric trusted profile ID).

## Sources (in Polish)

- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany) – signature types, file limits, legal effect of the trusted signature
- [Podpisz dokument w aplikacji mObywatel – gov.pl (Ministry of Digital Affairs)](https://www.gov.pl/web/cyfryzacja/podpisz-dokument-w-aplikacji-mobywatel--szybko-bezpiecznie-cyfrowo) – personal signature in mObywatel, PIN2
- [Nowa usługa w aplikacji mObywatel – rp.pl](https://www.rp.pl/w-sadzie-i-w-urzedzie/art41847181-nowa-usluga-w-aplikacji-mobywatel-minister-jedno-z-wiekszych-osiagniec) – 10 MB limit for the personal signature
- [mObywatel – pięć e-podpisów miesięcznie za darmo – prawo.pl](https://www.prawo.pl/samorzad/mobywatel-zyskuje-nowe-funkcjonalnosci,535506.html) – PDF up to 5 MB, NFC, legal age, podpis.mobywatel.gov.pl
- [Podpis kwalifikowany w mObywatelu z coraz większym zainteresowaniem – podatki.biz](https://www.podatki.biz/artykuly/podpis-kwalifikowany-w-mobywatelu-z-coraz-wiekszym-zainteresowaniem_16_60318.htm) – five providers, including doPodpisu
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany) – official service description
