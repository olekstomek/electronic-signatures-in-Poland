# Glossary

🇵🇱 [Polski](../pl/glossary.md) | 🇬🇧 **English**

Short explanations of the abbreviations and terms used in this documentation – for non-technical readers and readers from outside Poland.
Terms are grouped by topic and sorted alphabetically within each group.

## Polish services and documents

### e-dowód
The Polish identity card with an electronic layer (chip), issued since 2019. The chip holds, among others, an authentication certificate and – if requested – a [personal signature](#personal-signature-podpis-osobisty) certificate. In [mObywatel](#mobywatel) the e-dowód is held against the phone ([NFC](#nfc)) to confirm identity.

### eDO App
A mobile app by [PWPW](#providers-and-institutions) for using the [e-dowód](#e-dowód) over [NFC](#nfc) – among others to make a [personal signature](#personal-signature-podpis-osobisty).

### ePUAP
*Elektroniczna Platforma Usług Administracji Publicznej* – the Polish government platform for handling official matters online. An ePUAP account is linked to the [trusted profile](#trusted-profile-profil-zaufany).

### mDowód
The digital identity document in the [mObywatel](#mobywatel) app.

### mObywatel
The official Polish government mobile app (Ministry of Digital Affairs) with digital documents (incl. [mDowód](#mdowód)) and public services. It lets citizens make a free [qualified signature](#qes) with one of five [providers](#qes-provider) and a [personal signature](#personal-signature-podpis-osobisty).

### NFC
*Near Field Communication* – short-range wireless technology used by the phone to read the chip of the [e-dowód](#e-dowód).

### personal signature (podpis osobisty)
A Polish [advanced electronic signature](#ades) made with a key stored in the [e-dowód](#e-dowód) chip. Equivalent to a handwritten signature in official matters, but not [qualified](#qes).

### PESEL
An 11-digit identification number assigned to people in the Polish population register. It encodes the date of birth and sex. It is personal data – which is why the signed files are not published.

### PIN2
A 6-digit code for the [e-dowód](#e-dowód) used to approve a [personal signature](#personal-signature-podpis-osobisty).

### podpis.gov.pl
The government website for signing documents with a [trusted](#trusted-signature-podpis-zaufany), [personal](#personal-signature-podpis-osobisty) or [qualified](#qes) signature.

### signature stamp (sygnaturka)
The visible signature mark on a PDF page (an image or text with the name and date). It is purely visual – validity depends on the cryptographic signature.

### trusted profile (profil zaufany)
A free government electronic identity (login to public services). It can be confirmed e.g. via a bank or at an office.

### trusted signature (podpis zaufany)
A Polish signature for official matters, made with the [trusted profile](#trusted-profile-profil-zaufany). Technically it is a [seal](#electronic-seal) of the Ministry of Digital Affairs with the person's data in its content, not a signature made with the person's key.

## Law and trust

### AdES
*Advanced Electronic Signature* under [eIDAS](#eidas): uniquely linked to the signer and able to detect any change to the document. It does not have to rely on a [qualified certificate](#qualified-certificate).

### AdESealQC
An [EU DSS](#eu-dss) label: an advanced [electronic seal](#electronic-seal) supported by a [qualified certificate](#qualified-certificate), but without a [QSCD](#qscd). This is how DSS assessed the [trusted signature](#trusted-signature-podpis-zaufany).

### eIDAS
EU Regulation No 910/2014 (amended by Regulation 2024/1183, "eIDAS 2") on electronic identification and trust services. Among others, it defines the types of signatures and their legal effect across the EU.

### electronic seal
The equivalent of a signature for a legal person (a company or authority). It confirms the origin and integrity of a document, but it is not a signature of a human.

### EUDI Wallet (EPTC)
The European Digital Identity Wallet (in Polish *Europejski Portfel Tożsamości Cyfrowej*, EPTC) – an app required by [eIDAS](#eidas) 2 that every EU member state must offer its citizens. It will confirm identity across the EU, store attestations and allow free [qualified signatures](#qes) for private matters. In Poland it is to be part of the [mObywatel](#mobywatel) ecosystem. More: [signature types](signature-types.md#whats-next-the-european-digital-identity-wallet-eudi-wallet).

### EUTL / LOTL
The EU trusted lists. Each member state publishes a list of its qualified providers (*Trusted List*), and the European Commission publishes a list of those lists (*List of Trusted Lists*). Validators use them to check whether a certificate issuer is qualified.

### NCCert
*Narodowe Centrum Certyfikacji* – the Polish national root [certification authority](#ca), operated by the National Bank of Poland.

### QES
*Qualified Electronic Signature* – the highest level under [eIDAS](#eidas): an [AdES](#ades) based on a [qualified certificate](#qualified-certificate) and created in a [QSCD](#qscd). Across the EU it has the legal effect of a handwritten signature.

### QES provider
A qualified trust service provider (QTSP) – a company supervised under [eIDAS](#eidas) that issues [qualified certificates](#qualified-certificate) and provides [qualified signatures](#qes). There are five in [mObywatel](#mobywatel): Cencert, SIGILLUM, SimplySign, mSzafir and doPodpisu.

### QESig
An [EU DSS](#eu-dss) label for a signature recognised as a [QES](#qes).

### qualified certificate
A [certificate](#certificate) issued by a [qualified trust service provider](#qes-provider) under [eIDAS](#eidas). It is recognised by its [QCStatements](#qcstatements).

## Certificates and cryptography

### CA
*Certification Authority* – an entity that issues and signs [certificates](#certificate). A **CA certificate** is the authority's own certificate; a validator needs it to build the chain from the signer's certificate to a trusted root (e.g. [NCCert](#nccert)).

### certificate
An electronic credential (X.509 standard) that binds a public key to a person or organisation and is signed by a [CA](#ca). It has a validity period – in the tested services from 15 minutes to about 10 years.

### CRL
*Certificate Revocation List* – a list of revoked certificates published periodically by a [CA](#ca). The alternative is [OCSP](#ocsp).

### DigestInfo
A structure in an RSA signature (PKCS#1 v1.5) containing the hash function identifier and the hash itself. In the [trusted signature](#trusted-signature-podpis-zaufany) it lacks the `NULL` parameter required by RFC 8017.

### ECDSA, P-256, P-384
A signature algorithm based on elliptic curves. P-256 and P-384 are standard (NIST) curves – the number is the key size in bits. It gives security comparable to [RSA](#rsa) with much shorter keys.

### hash function (SHA-256, SHA-384)
A function that computes a short fixed-length "fingerprint" of any data. The hash of the document is what gets signed, not the whole document; any change to the document changes the hash.

### HSM
*Hardware Security Module* – a hardware device for securely storing keys and performing cryptographic operations. In remote signing, the signer's key is stored in the [provider's](#qes-provider) HSM.

### OCSP
*Online Certificate Status Protocol* – a protocol a validator uses to ask a [CA](#ca) about the status of a single certificate (valid / revoked). The response is smaller than a full [CRL](#crl).

### OID
*Object Identifier* – a numeric identifier (e.g. `0.4.0.194112.1.2`) used in certificates to denote, among others, a certificate policy or an extension type.

### QCStatements
A certificate extension with qualified-certificate declarations, e.g. *QcCompliance* (qualified certificate), *QcSSCD* (key in a [QSCD](#qscd)), *QcType* (signature or seal).

### QSCD
*Qualified Signature Creation Device*. It can be a cryptographic card or – for remote signing – the provider's [HSM](#hsm). All QES providers in mObywatel declare in the certificate that the key is in a QSCD.

### RSA
The most widely used public-key signature algorithm. Its security depends on the key length – 2048 to 4096 bits in the tests.

### TSA / timestamp
*Time-Stamping Authority* – a trusted service that certifies that data existed at a given moment. A timestamp in a signature proves that the signature existed no later than that moment – independently of the signer's computer clock.

## Signature and PDF formats

### B-B, B-T, B-LT, B-LTA
Levels of the ETSI *baseline* profile (PAdES, XAdES, CAdES):
- **B-B** – basic signature,
- **B-T** – plus a signature [timestamp](#tsa--timestamp),
- **B-LT** – plus validation data ([certificates](#certificate), [OCSP](#ocsp)/[CRL](#crl)) stored in the file,
- **B-LTA** – plus a document timestamp ([DocTS](#docts)) that protects that data for years.

Analogy: a receipt without a date (B-B), with a date stamp (B-T), with a copy of that day's store terms (B-LT), everything stapled and sealed (B-LTA).

### CMS / PKCS#7
The standard "envelope" format of a cryptographic signature. In a PDF, the CMS signature is stored in the `/Contents` field.

### DocTS
*Document Timestamp* – a timestamp over the whole PDF document (including earlier signatures and validation data). Required for the [B-LTA](#b-b-b-t-b-lt-b-lta) level.

### DSS (PDF dictionary)
*Document Security Store* – a dictionary in a PDF file holding validation data: [certificates](#certificate), [OCSP](#ocsp) responses and [CRLs](#crl). Not to be confused with the [EU DSS](#eu-dss) validator.

### EPES / BES
Older XAdES/PAdES/CAdES signature levels that predate the *baseline* profiles: BES – basic, EPES – with a signature policy identifier.

### incremental update
A way of appending changes to the end of a PDF file without touching the earlier bytes. This way new signatures and validation data do not invalidate earlier ones.

### LTV
*Long-Term Validation* – the ability to verify a signature years later, when certificates have expired and OCSP/CRL servers may be gone. It requires the validation data to be stored in the file.

### PAdES
*PDF Advanced Electronic Signatures* – the ETSI standard for signatures in PDF files. The signature is part of the PDF and is shown by PDF readers.

### XAdES
*XML Advanced Electronic Signatures* – the ETSI standard for signatures in XML:
- **enveloping** (*otaczający*) – the signed file is encoded inside the signature element,
- **enveloped** (*otoczony*) – the signature is inside the signed XML document.

An XAdES file with a trusted signature contains the PDF inside; a tool is needed to read it (e.g. podpis.gov.pl).

## Tools

### Adobe Acrobat Reader
A popular PDF reader that shows signature status. It uses its own copy of the [EUTL](#eutl--lotl) trusted lists. It does not open [XAdES](#xades) files.

### EU DSS
*Digital Signature Service* – the European Commission's open-source library and signature validator, compliant with ETSI standards and [eIDAS](#eidas). Library: [esig/dss](https://github.com/esig/dss), demo applications (web and *standalone*): [esig/dss-demonstrations](https://github.com/esig/dss-demonstrations). The test used the local *standalone* application, version 6.5.1 – see [methodology](methodology.md#validators-and-their-versions).

### OpenSSL
A popular open-source cryptographic library. It verifies RSA signatures strictly and therefore rejects the trusted signature with its incomplete [DigestInfo](#digestinfo).

### pyHanko
A Python library for signing and analysing PDF signatures; used by the tools in this repository.

## Providers and institutions

| Name | Who it is |
|---|---|
| Asseco Data Systems (Certum) | provider of SimplySign |
| Enigma SOI | provider of Cencert |
| EuroCert | provider of doPodpisu; issuer of the trusted signature's seal certificate |
| KIR (Krajowa Izba Rozliczeniowa – the Polish clearing house) | provider of mSzafir |
| Ministry of Digital Affairs | responsible for [mObywatel](#mobywatel) and the [trusted signature](#trusted-signature-podpis-zaufany) |
| MSWiA (Ministry of the Interior and Administration) | issuer of the certificates in the [e-dowód](#e-dowód) |
| PWPW (Polish Security Printing Works) | manufacturer of the [e-dowód](#e-dowód) and [eDO App](#edo-app); provider of SIGILLUM |
