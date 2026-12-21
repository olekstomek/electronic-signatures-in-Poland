# Porównanie funkcjonalne

🇵🇱 **Polski** | 🇬🇧 [English](../en/functional-comparison.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

Wnioski z testów (30.11.2026 i [druga runda 20.12.2026](second-round.md)), uzupełnione o obserwacje z artykułu
[Informatyka Zakładowego](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
(testy z 10.10.2026). Elementy pochodzące tylko z artykułu są oznaczone **[IZ]**.

## Podpis kwalifikowany w mObywatelu – pięciu dostawców

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu |
|---|---|---|---|---|---|
| Sygnaturka na dokumencie | grafika | grafika | tylko tekst | grafika | grafika |
| Wybór miejsca sygnaturki | ✓ (także rozmiar) | ✓ | tylko 4 narożniki (potwierdza [IZ]) | ✓ (także strona) | ✓ |
| Wybór rozmiaru sygnaturki | ✓ | ✗ | ✗ | ✗ | ✗ |
| Skan kodu QR (lub wpisanie kodu) ze strony dostawcy w mObywatelu i zatwierdzenie operacji | ✓ | ✓ | ✓ | ✓ | ✓ |
| Wysyłka pliku e-mailem | link ważny 60 min | ✗ | ✗ (plik pobiera się też automatycznie na telefon) | ✗ | załącznik, tylko po zgodzie na informacje marketingowe |
| Darmowy dodatek | – | – | raport kwalifikowanej walidacji (WebNotarius) | – | – |
| Dane do walidacji długoterminowej w pliku | ✓ (OCSP) | ✓ (OCSP + znacznik dokumentu) | częściowo (CRL sprzed wystawienia certyfikatu + znacznik dokumentu) | ✗ | ✗ |
| Przyrost pliku | +95 kB | +186 kB | +134 kB | +143 kB | **+36 kB** |
| Ważność certyfikatu | 15 min | 1 h | 24 h | 24 h | 24 h |

Uwagi:

- **Cencert** jako jedyny pozwala oprócz miejsca wybrać też rozmiar (skalę) sygnaturki, a **mSzafir** jako jedyny – stronę, na której się pojawi (obserwacje autora testu z 20.12.2026).
- **Limit 5 darmowych podpisów liczy się w miesiącu kalendarzowym** – ekran wyboru dostawcy pokazuje „Liczba dokumentów, które możesz bezpłatnie podpisać w tym miesiącu”.
- **E-maile od dostawców** (nadawca, SPF/DKIM/DMARC, link czy załącznik) opisuje [druga runda](second-round.md#e-maile-od-dostawców).
- **Raport walidacji SimplySign** potwierdzono w teście: do podpisanego pliku dołączono „Raport kwalifikowanej walidacji dokumentu podpisanego elektronicznie” z wynikiem pozytywnym, a skrót SHA-256 w raporcie zgadza się z podpisanym plikiem.
- **Cencert** według artykułu (testy z 10.10.2026) nie dodawał żadnej sygnaturki. W teście z 30.11.2026 dodał już sygnaturkę graficzną.
- **doPodpisu – błąd strefy czasowej (już poprawiony).** 28.10.2026, trzy dni po zmianie czasu z letniego na zimowy, autor testu zgłosił EuroCertowi, że sygnaturka pokazuje godzinę o 1 h późniejszą od rzeczywistej. Na zrzucie ekranu czas podpisu w Adobe to `10:23:07 +01:00`, a sygnaturka pokazywała `11:23` bez strefy – czyli czas letni (UTC+2) zamiast obowiązującego UTC+1. W teście z 30.11.2026 sygnaturka pokazuje `23:16 +01:00`, zgodnie ze znacznikiem czasu, i ma już dopisaną strefę. Tego samego dnia co zgłoszenie EuroCert ogłosił „istotną aktualizację” z przerwą techniczną 28.10.2026 w godz. 22:00–00:00. Czy poprawka trafiła do tej aktualizacji, nie wiadomo.
- **Kolejność dostawców na ekranie wyboru w mObywatelu nie jest rekomendacją.** Według doniesień prasowych jest losowa ([superbiz.se.pl](https://superbiz.se.pl/wiadomosci/mobywatelem-podpiszesz-dokumenty-w-calej-ue-ministerstwo-cyfryzacji-oglosilo-wazna-decyzje-aa-56do-27na-m32V.html)). Przemawia za tym obserwacja autora testu z 21.12.2026: przy 5 kolejnych odświeżeniach ekranu „Wybierz dostawcę” kolejność 5 dostawców za każdym razem była inna, a pierwsze miejsce zajmowały kolejno doPodpisu, mSzafir, doPodpisu, mSzafir i Cencert. Wygląda to na losowanie przy każdym wyświetleniu, a nie na rotację według dnia czy konta, ale 5 prób przy 120 możliwych kolejnościach to za mało, żeby wykluczyć jakiś wzorzec.

## Podpis osobisty i podpis zaufany

| | Podpis osobisty – mObywatel | Podpis osobisty – eDO App | Podpis zaufany – podpis.gov.pl |
|---|---|---|---|
| Sygnaturka | ikona + tekst | grafika | grafika „Podpis zaufany” |
| Wybór miejsca | ✗ – stały prawy górny róg, nachodzi na nagłówek dokumentu (brak możliwości zmiany potwierdzony przez autora testu) | ✓ | w teście prawy górny róg (nachodzi na nagłówek); miejsce można zmienić w podglądzie dokumentu (według gov.pl i sprawdzone przez autora testu), rozmiaru nie |
| Limit pliku | PDF do 10 MB | – | do 25 MB, do 5 plików |
| Formaty | PAdES | PAdES | PAdES, XAdES otoczony, XAdES otaczający i inne |
| Znacznik czasu | ✗ | ✗ | ✗ |

Podpis zaufany w formatach XAdES (otaczający i otoczony) daje plik XML z osadzonym PDF zamiast podpisanego PDF – do otwarcia dokumentu trzeba go wyodrębnić (na podpis.gov.pl: dodać plik i wybrać „Pobierz plik źródłowy”). Szczegóły techniczne: [technical-comparison.md](technical-comparison.md#10-podpis-zaufany-w-formacie-xades).

## Którego dostawcę QES wybrać?

Prawnie wszystkie podpisy kwalifikowane są równoważne. Różnice dotyczą wygody i jakości pliku wynikowego:

- **Najmniejszy plik i staranna sygnaturka:** doPodpisu. Wadą jest brak danych do długoterminowej walidacji i stary format podpisu (`adbe.pkcs7.detached`).
- **Najlepiej przygotowany do weryfikacji po latach:** SIGILLUM (pełny łańcuch certyfikatów, OCSP i znacznik czasu dokumentu), kosztem największego pliku.
- **Raport walidacji gratis:** SimplySign, ale sygnaturka jest tylko tekstowa i tylko w narożniku.
- **Najkrótsza ważność certyfikatu (15 min) i nowoczesna kryptografia (ECDSA):** Cencert.
- **mSzafir:** solidny podpis ze znacznikiem czasu, ale bez danych do walidacji długoterminowej i z dużą grafiką JPEG.
