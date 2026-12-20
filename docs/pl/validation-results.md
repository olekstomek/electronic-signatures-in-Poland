# Wyniki walidacji w EU DSS i Adobe Acrobat Reader

🇵🇱 **Polski** | 🇬🇧 [English](../en/validation-results.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

4.12.2026 te same pliki sprawdzono w dwóch walidatorach:

- **EU DSS 6.5.1** – lokalna aplikacja *standalone* Komisji Europejskiej (pliki nie trafiły na serwery KE), z aktualnymi unijnymi listami zaufania (LOTL) pobranymi przed walidacją (polska lista wczytała się poprawnie),
- **Adobe Acrobat Reader 26.003.22182** (najnowsza wersja w dniu testu) z włączonymi listami zaufania UE (EUTL). Plików XAdES nie da się w nim otworzyć – Adobe zgłasza nieobsługiwany typ pliku.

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

We wszystkich plikach PDF oba walidatory, a w plikach XAdES – EU DSS, potwierdziły, że dokument nie został zmieniony po podpisaniu.

## Co potwierdziły walidatory

- **Poziomy PAdES z naszej analizy** zgadzają się z klasyfikacją DSS: Cencert B-LT, SIGILLUM i SimplySign B-LTA, mSzafir B-T, doPodpisu poza profilem baseline (DSS: `PKCS7-T`), podpis zaufany i eDO App B-B.
- **Podpis osobisty z mObywatela jest poza profilem baseline.** DSS klasyfikuje go jako `PAdES-BES` i ostrzega: „signing-time attribute shall not be present for PAdES-BASELINE-B signature”.
- **XAdES otoczony jest poza profilem baseline.** DSS klasyfikuje go jako `XAdES-EPES` (zawiera element `SignaturePolicyIdentifier`) i ostrzega: „DataObjectFormat shall be generated for each signed data for XAdES-BASELINE-B signature”.
- **Podpis zaufany to pieczęć, nie podpis osoby** – DSS kwalifikuje go jako `AdESealQC`.
- **Krótkoterminowy certyfikat SIGILLUM nie wymaga sprawdzania statusu.** DSS raportuje: „The revocation data check has been skipped for the certificate!”, co odpowiada rozszerzeniu `valassured-ST-certs`.

## Czego nie dało się rozstrzygnąć samą analizą

- **Osobliwość RSA w podpisie zaufanym nie przeszkadza.** Mimo braku `NULL` w `DigestInfo` DSS uznał podpis za nienaruszony i poprawny (`SignatureIntact` i `SignatureValid` = true) we wszystkich trzech formatach, a Adobe pokazał podpis PAdES jako ważny. Odrzucają go tylko ścisłe implementacje, takie jak OpenSSL.
- **Podpis osobisty nie jest w unijnym łańcuchu zaufania.** DSS nie znalazł łańcucha certyfikatów do list zaufania UE (`NO_CERTIFICATE_CHAIN_FOUND`), więc nie może ocenić podpisu jako ważnego bez ręcznej konfiguracji.

## Wnioski praktyczne

- **Dane walidacyjne w pliku mają realne znaczenie.** Spośród podpisów kwalifikowanych Adobe w pełni potwierdził tylko Cencert (B-LT z certyfikatami i OCSP w pliku). mSzafir (B-T, bez danych walidacyjnych) dostał status „nieznany”: certyfikat ważny 24 h już wygasł, a w pliku nie ma informacji o jego statusie. DSS przy doPodpisu (też bez danych walidacyjnych) ostrzegł, że pobrana lista CRL została wydana po wygaśnięciu certyfikatu – mimo to ją zaakceptował, bo CRL EuroCertu zawiera rozszerzenie ExpiredCertsOnCRL (lista obejmuje też wygasłe certyfikaty).
- **Osadzone dane muszą dotyczyć właściwego certyfikatu.** DSS użył odpowiedzi OCSP zapisanych w plikach Cencert i SIGILLUM. Listy CRL osadzonej przez SimplySign nie uznał, bo została wydana przed wystawieniem certyfikatu podpisującego, i pobrał odpowiedź OCSP z sieci. Wynik SimplySign zależał więc od dostępności serwera OCSP w dniu walidacji.
- **Podpis zaufany bez znacznika czasu ma ograniczony czas weryfikowalności.** Adobe informuje, że podpis „wygaśnie” po 12.02.2027, czyli razem z certyfikatem pieczęci, a DSS podaje tę samą datę jako maksymalny czas ważności.
- **Adobe nie rozpoznał jako zaufanych certyfikatów SIGILLUM, SimplySign i doPodpisu**, choć DSS z aktualnymi listami zaufania potwierdził je jako kwalifikowane. Przyczyny nie ustalono, ale widać wzorzec: Adobe nie zaufał trzem dostawcom, których certyfikaty CA są najnowsze (Certum QCA G3 R35 z 12.2024, EuroCert QCA06 z 05.2025, CUZ Sigillum QCA2 z 03.2026), a zaufał podpisom wystawionym przez starsze CA (2017–2023: Cencert, mSzafir, CA EuroCertu dla podpisu zaufanego). Pasuje to do hipotezy o nieaktualnej kopii list zaufania w Adobe, ale tego nie weryfikowano.
- **Do oceny podpisu kwalifikowanego wiarygodniejszy jest EU DSS** – korzysta z aktualnych list zaufania i podaje kwalifikację zgodnie z eIDAS.

## Walidacja zaraz po podpisaniu i po 20 dniach (20.12.2026)

W [drugiej rundzie testów](second-round.md) nowe podpisy sprawdzono w ciągu kilku minut od podpisania, póki certyfikaty były ważne, a pliki z 30.11 ponownie w EU DSS:

- **EU DSS:** wszystkie wyniki bez zmian (TOTAL_PASSED, QESig, te same poziomy), zarówno dla nowych plików, jak i dla plików z 30.11 po 20 dniach. Serwery OCSP KIR i Certum nadal odpowiadały dla certyfikatów wygasłych 19 dni wcześniej.
- **Adobe:** mSzafir zaraz po podpisaniu jest ważnym podpisem kwalifikowanym („not LTV enabled and will expire after 2026/12/21 14:58”), więc status „nieznany” z 4.12 wynikał z wygaśnięcia certyfikatu i braku danych LTV. SIGILLUM, SimplySign i doPodpisu są niezaufane także przy ważnym certyfikacie, co wyklucza wygaśnięcie jako przyczynę i wzmacnia hipotezę o brakujących CA w źródle zaufania Adobe.
