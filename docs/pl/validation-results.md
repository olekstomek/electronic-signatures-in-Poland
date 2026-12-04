# Wyniki walidacji w EU DSS i Adobe Acrobat Reader

🇵🇱 **Polski** | 🇬🇧 [English](../en/validation-results.md)

4.12.2026 te same pliki sprawdzono w dwóch walidatorach:

- **EU DSS 6.5.1** – lokalna aplikacja *standalone* Komisji Europejskiej (pliki nie trafiły na serwery KE), z aktualnymi unijnymi listami zaufania (LOTL) pobranymi przy starcie,
- **Adobe Acrobat Reader** z włączonymi listami zaufania UE (EUTL).

Walidacja odbyła się 4 dni po podpisaniu, więc certyfikaty ważne 15 min – 24 h były już wygasłe. To dobry test, czy podpis „przeżywa” swój certyfikat.

Raportów z walidacji nie publikujemy, bo zawierają imię, nazwisko i PESEL podpisującego.

## Podsumowanie

| | Format wg DSS | Wynik DSS | Kwalifikacja wg DSS | Wynik Adobe |
|---|---|---|---|---|
| Cencert | PAdES-BASELINE-LT | ✅ TOTAL_PASSED | QESig | ✅ ważny, „Qualified Electronic Signature”, LTV |
| SIGILLUM | PAdES-BASELINE-LTA | ✅ TOTAL_PASSED | QESig | ⚠️ ważność nieznana – „certyfikat nie jest zaufany” |
| SimplySign | PAdES-BASELINE-LTA | ✅ TOTAL_PASSED | QESig | ⚠️ ważność nieznana – „certyfikat nie jest zaufany” |
| mSzafir | PAdES-BASELINE-T | ✅ TOTAL_PASSED | QESig | ⚠️ ważność nieznana – nie sprawdzono unieważnienia |
| doPodpisu | PKCS7-T | ✅ TOTAL_PASSED | QESig | ⚠️ ważność nieznana – „certyfikat nie jest zaufany” |
| Podpis zaufany (PAdES) | PAdES-BASELINE-B | ✅ TOTAL_PASSED | AdESealQC | ✅ ważny (bez LTV) |
| Podpis zaufany (XAdES otaczający) | XAdES-BASELINE-B | ✅ TOTAL_PASSED | AdESealQC | – (Adobe nie obsługuje XAdES) |
| Podpis zaufany (XAdES otoczony) | XAdES-EPES | ✅ TOTAL_PASSED | AdESealQC | – |
| Podpis osobisty (mObywatel) | PAdES-BES | ⚪ INDETERMINATE (NO_CERTIFICATE_CHAIN_FOUND) | nie dotyczy | ✅ ważny¹ |
| Podpis osobisty (eDO App) | PAdES-BASELINE-B | ⚪ INDETERMINATE (NO_CERTIFICATE_CHAIN_FOUND) | nie dotyczy | ✅ ważny¹ |

Oznaczenia DSS: **QESig** – kwalifikowany podpis elektroniczny, **AdESealQC** – zaawansowana pieczęć elektroniczna oparta na certyfikacie kwalifikowanym.

¹ Tylko dlatego, że na komputerze testowym certyfikat podpisującego był dodany ręcznie do zaufanych certyfikatów Adobe („directly trusted … trust anchor”). Domyślnie Adobe nie zna wystawcy (pl.ID Authorization CA).

We wszystkich plikach oba walidatory potwierdziły, że dokument nie został zmieniony po podpisaniu.

## Co potwierdziły walidatory

- **Poziomy PAdES z naszej analizy** zgadzają się z klasyfikacją DSS: Cencert B-LT, SIGILLUM i SimplySign B-LTA, mSzafir B-T, doPodpisu poza profilem baseline (DSS: `PKCS7-T`), podpis zaufany i eDO App B-B.
- **Podpis osobisty z mObywatela jest poza profilem baseline.** DSS klasyfikuje go jako `PAdES-BES` i ostrzega: „signing-time attribute shall not be present for PAdES-BASELINE-B signature”.
- **XAdES otoczony jest poza profilem baseline.** DSS klasyfikuje go jako `XAdES-EPES` (zawiera element `SignaturePolicyIdentifier`) i ostrzega: „DataObjectFormat shall be generated for each signed data for XAdES-BASELINE-B signature”.
- **Podpis zaufany to pieczęć, nie podpis osoby** – DSS kwalifikuje go jako `AdESealQC`.

## Czego nie dało się rozstrzygnąć samą analizą

- **Osobliwość RSA w podpisie zaufanym nie przeszkadza.** Mimo braku `NULL` w `DigestInfo` DSS uznał podpis za nienaruszony i poprawny (`SignatureIntact` i `SignatureValid` = true) we wszystkich trzech formatach, a Adobe pokazał podpis PAdES jako ważny. Odrzucają go tylko ścisłe implementacje, takie jak OpenSSL.
- **Podpis osobisty nie jest w unijnym łańcuchu zaufania.** DSS nie znalazł łańcucha certyfikatów do list zaufania UE (`NO_CERTIFICATE_CHAIN_FOUND`), więc nie może ocenić podpisu jako ważnego bez ręcznej konfiguracji.

## Wnioski praktyczne

- **Dane walidacyjne w pliku mają realne znaczenie.** Adobe w pełni potwierdził tylko Cencert (B-LT z certyfikatami i OCSP w pliku). mSzafir (B-T, bez danych walidacyjnych) dostał status „nieznany”: certyfikat ważny 24 h już wygasł, a w pliku nie ma informacji o jego statusie. DSS przy doPodpisu (też bez danych walidacyjnych) ostrzegł, że pobrana lista CRL została wydana po wygaśnięciu certyfikatu.
- **Adobe nie rozpoznał jako zaufanych certyfikatów SIGILLUM, SimplySign i doPodpisu**, choć DSS z aktualnymi listami zaufania potwierdził je jako kwalifikowane. Przyczyny nie ustalono. Możliwe wyjaśnienie to nieaktualna kopia list zaufania w Adobe albo sposób budowania ścieżki certyfikacji, ale tego nie sprawdzono.
- **Do oceny podpisu kwalifikowanego wiarygodniejszy jest EU DSS** – korzysta z aktualnych list zaufania i podaje kwalifikację zgodnie z eIDAS.
