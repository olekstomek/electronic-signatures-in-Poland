# Druga runda testów (20.12.2026)

🇵🇱 **Polski** | 🇬🇧 [English](../en/second-round.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

20.12.2026 (ok. 14:40–15:20 czasu polskiego) ten sam wzorzec `test-document/qes_test_document.pdf`
(SHA-256 `b4e505fa…098c`) podpisano ponownie u wszystkich pięciu dostawców QES na podpis.mobywatel.gov.pl.
Cel rundy, zaplanowany po pierwszym teście:

1. sprawdzić, czy dostawca używa **stałego klucza** przypisanego do osoby, czy przy każdej sesji tworzy nowy,
2. zwalidować podpisy **zaraz po podpisaniu**, póki certyfikaty są ważne (w EU DSS i Adobe), i porównać z walidacją po wygaśnięciu certyfikatów z [pierwszej rundy](validation-results.md),
3. zwalidować ponownie w EU DSS pliki z 30.11.2026 (20 dni po podpisaniu),
4. uzupełnić obserwacje z interfejsu (miejsce i rozmiar sygnaturki, wysyłka e-mailem).

Pliki przeanalizowano tym samym narzędziem co w pierwszej rundzie ([`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py)).
Podpisanych plików, raportów walidacji i e-maili nie publikujemy, bo zawierają dane osobowe.

## 1. Najważniejsze wyniki

- **Każdy dostawca użył nowego klucza.** U wszystkich pięciu dostawców klucz publiczny w certyfikacie z 20.12 jest inny niż w certyfikacie z 30.11. Żaden dostawca nie trzyma więc stałego klucza przypisanego do osoby między sesjami. Razem z regulaminami (niżej) wskazuje to na nowy klucz przy każdym podpisie, choć obserwowano tylko dwie sesje.
- **Regulaminy wszystkich pięciu dostawców opisują certyfikat w darmowym trybie jako jednorazowy**, choć żaden wprost nie mówi o generowaniu nowego klucza. KIR i EuroCert: „wydawany jest wyłącznie jednorazowy Kwalifikowany certyfikat”. Certum: „Po złożeniu podpisu (lub po przerwaniu procesu podpisywania), nie ma możliwości złożenia kolejnego (lub nowego) podpisu opartego na tym certyfikacie”. Według regulaminu PWPW „mobilny podpis jednorazowy” „umożliwia jednokrotne złożenie podpisu elektronicznego”, a certyfikat jest ważny 1 godzinę. Cencert pisze, że certyfikat jest „ważny jedynie na czas wykonania zleconych podpisów (nie więcej niż 15 minut)” i z tego powodu „nie podlega procedurze unieważnienia”.
- **Implementacje się nie zmieniły.** Format, poziom PAdES, algorytmy, długości kluczy, polityki, QCStatements, wystawcy (te same identyfikatory klucza CA), rezerwy na podpis i ślady bibliotek są takie same jak 30.11. Różnią się tylko dane zależne od czasu i od wyboru użytkownika (miejsce i rozmiar sygnaturki).
- **Problem SimplySign z CRL powtórzył się w obu rundach.** Osadzona lista CRL znów pochodzi sprzed wystawienia certyfikatu: wydana o 11:00 UTC, certyfikat o 14:14 UTC. EU DSS znów jej nie użył i pobrał odpowiedź OCSP z sieci. Wskazuje to na zachowanie systemowe, a nie przypadek z pierwszej rundy.
- **Adobe zaraz po podpisaniu wykluczył wygaśnięcie jako przyczynę.** mSzafir, który 4.12 miał status „nieznany”, zaraz po podpisaniu jest ważnym podpisem kwalifikowanym. Jego problem wynikał więc z wygaśnięcia certyfikatu i braku danych LTV. SIGILLUM, SimplySign i doPodpisu są „niezaufane” także wtedy, gdy certyfikat jest jeszcze ważny, więc problem dotyczy zaufania – najpewniej brak ich CA w źródle zaufania Adobe, czego nie potwierdzono (szczegóły w punkcie 5).

## 2. Porównanie z pierwszą rundą

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu |
|---|---|---|---|---|---|
| Nowy klucz publiczny | ✓ | ✓ | ✓ | ✓ | ✓ |
| Ważność certyfikatu | 15 min (bez zmian) | 1 h (bez zmian) | 24 h (bez zmian) | 24 h (bez zmian) | 24 h (bez zmian) |
| Wystawienie certyfikatu → znacznik czasu (30.11 / 20.12) | 0 s / 1 s | 3 s / 3 s | 12 s / 52 s | 56 s / 102 s | 8 s / 9 s |
| Poziom wg EU DSS | PAdES-BASELINE-LT | PAdES-BASELINE-LTA | PAdES-BASELINE-LTA | PAdES-BASELINE-T | PKCS7-T |
| Przyrost pliku (30.11 → 20.12) | +95 292 → **+113 650 B** | +185 746 → +185 759 B | +134 295 → +139 013 B | +142 892 → +142 619 B | +36 275 → +36 245 B |
| TSA podpisu (30.11 → 20.12) | bez zmian | QTSU1 → **QTSU4** | bez zmian | bez zmian | bez zmian |

Uwagi do tabeli:

- **Czas od wystawienia certyfikatu do podpisu** jest stały u Cencert, SIGILLUM i doPodpisu (kilka sekund), a u SimplySign i mSzafir zmienia się między rundami (12–102 s). Sugeruje to, że u tych dwóch dostawców certyfikat powstaje przed kolejnym krokiem wymagającym działania użytkownika, więc odstęp zależy od jego tempa. To wniosek z czasów w plikach, a nie z dokumentacji dostawców.
- **Cencert:** większy przyrost pliku wynika z większej sygnaturki. Tym razem wybrano większą skalę: obraz JPEG 1077×657 (81,8 kB) zamiast 960×237 (63,5 kB), pole 359×219 pt zamiast 320×79 pt.
- **SimplySign:** lista CRL urosła z 79,6 do 85,0 kB (z 1 636 do 1 740 unieważnionych certyfikatów w 20 dni). To główny powód przyrostu pliku. Sygnaturkę umieszczono tym razem w lewym górnym narożniku.
- **SIGILLUM** rotuje jednostki znacznika czasu: 30.11 podpis oznaczyła QTSU1, a znacznik dokumentu QTSU2; 20.12 odpowiednio QTSU4 i QTSU3. Wszystkie mają tego samego wystawcę (CUZ Sigillum - QTSA3) i tę samą politykę.

## 3. Walidacja w EU DSS

EU DSS 6.5.1 (aplikacja *standalone*), listy zaufania odświeżone online przed walidacją. Ostrzeżenia w logu odświeżenia dotyczą tylko list innych państw (wadliwe certyfikaty na liście AT, lista BG niepobrana z powodu przekroczenia czasu połączenia); polska lista wczytała się poprawnie.

| | Zaraz po podpisaniu (20.12) | Pliki z 30.11 po 20 dniach | Dane o unieważnieniu użyte przez DSS (20.12 / pliki z 30.11) |
|---|---|---|---|
| Cencert | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP z pliku / OCSP z pliku |
| SIGILLUM | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | dla certyfikatu podpisującego sprawdzanie pominięte (`valassured-ST-certs`); OCSP dla certyfikatów TSA z pliku i z sieci |
| SimplySign | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP z sieci (osadzonej CRL nie użyto) / to samo |
| mSzafir | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP z sieci / OCSP z sieci |
| doPodpisu | ✅ TOTAL_PASSED, QESig | ✅ TOTAL_PASSED, QESig | OCSP z sieci (CRL tylko dla certyfikatu respondera OCSP) / CRL z sieci |

Wnioski:

- **Wyniki są stabilne w czasie.** Po 20 dniach format, kwalifikacja i wynik są takie same jak zaraz po podpisaniu i jak 4.12.
- **Cencert i SIGILLUM nie zależą od sieci przy certyfikacie podpisującego.** Cencert: DSS weryfikuje go z osadzonej odpowiedzi OCSP, także dla plików z 30.11. SIGILLUM: sprawdzenie nie jest wymagane (`valassured-ST-certs`), a certyfikaty TSA DSS sprawdził częściowo z danych w pliku, częściowo z sieci.
- **mSzafir i SimplySign zależą od serwerów OCSP dostawców.** Dla certyfikatów wygasłych 19 dni wcześniej serwery OCSP KIR i Certum nadal odpowiadały. To dobra wiadomość, ale nie gwarancja na lata.
- **doPodpisu:** dla świeżego certyfikatu DSS użył OCSP (listę CRL pobrał tylko dla certyfikatu respondera OCSP), a dla wygasłego tylko listy CRL (EuroCert umieszcza na niej także wygasłe certyfikaty, rozszerzenie `ExpiredCertsOnCRL`).
- **Ostrzeżenie doPodpisu się powtarza:** „The signed attribute: 'signing-certificate' is absent!” – zgodnie z formatem `adbe.pkcs7.detached` z pierwszej rundy.

## 4. Raport kwalifikowanej walidacji SimplySign

Tak jak 30.11, SimplySign dołączył „Raport kwalifikowanej walidacji dokumentu podpisanego elektronicznie” z wynikiem pozytywnym, wygenerowany przez usługę WebNotarius (Certum) ok. 38 s po znaczniku czasu.
Raport jest plikiem PDF opatrzonym pieczęcią „Certum Seal for QESValidation Report” (Asseco Data Systems) ze znacznikiem czasu Certum QTSA G3 R35. Skrót SHA-256 w raporcie zgadza się z podpisanym plikiem.

## 5. Adobe Acrobat Reader zaraz po podpisaniu

Walidacja w ciągu 4 minut od podpisu, Adobe Acrobat Reader 26.003.22210 z włączonymi listami zaufania UE.

| | Wynik Adobe 20.12 (certyfikat ważny) | Wynik Adobe 4.12 (certyfikat wygasły) | Łańcuch widoczny w Adobe |
|---|---|---|---|
| Cencert | ✅ ważny, QES, „LTV enabled” | ✅ ważny, QES, LTV | CenCert QTSP CA → podpisujący |
| mSzafir | ✅ **ważny, QES**, ale „not LTV enabled and will expire after 2026/12/21 14:58”; znacznik czasu niezweryfikowany | ⚠️ ważność nieznana | COPE SZAFIR - Kwalifikowany → podpisujący |
| SIGILLUM | ⚠️ ważność nieznana, „certificate is not trusted” | ⚠️ to samo | NCCert → CUZ Sigillum - QCA2 → podpisujący (łańcuch zbudowany, ale niezaufany) |
| SimplySign | ⚠️ ważność nieznana, „not trusted” | ⚠️ to samo | tylko certyfikat podpisującego (bez CA) |
| doPodpisu | ⚠️ ważność nieznana, „not trusted” | ⚠️ to samo | tylko certyfikat podpisującego (bez CA) |

Co z tego wynika:

- **mSzafir: status „nieznany” z 4.12 to skutek wygaśnięcia.** Adobe sam zapowiada, że podpis „wygaśnie” 21.12 o 14:58, czyli razem z certyfikatem, bo w pliku nie ma danych o jego statusie. Później Adobe pokaże taki podpis jako „nieznany”, a DSS (który pobiera OCSP z sieci) nadal jako poprawny.
- **SIGILLUM, SimplySign i doPodpisu: problem dotyczy zaufania, nie wygaśnięcia.** Nawet przy ważnym certyfikacie Adobe nie uznaje ich CA. SimplySign i doPodpisu nie dołączają certyfikatu CA do pliku, więc Adobe nie buduje nawet łańcucha. SIGILLUM dołącza cały łańcuch aż do NCCert, ale Adobe i tak go nie uznaje. Pasuje to do hipotezy z pierwszej rundy: wszystkie trzy CA są najnowsze (12.2024–03.2026), a zaufane CA Cencert i KIR są starsze. Przyczyny po stronie Adobe nadal nie potwierdzono.
- **Znacznik dokumentu SimplySign** Adobe pokazał jako ważny, bo na komputerze testowym certyfikat Certum QTSA G3 R35 był na liście certyfikatów zaufanych w Adobe („directly trusted … trust anchor”). Domyślnie tak nie będzie.

## 6. Interfejs i wysyłka pliku (obserwacje autora testu)

| | Miejsce sygnaturki | Rozmiar sygnaturki | Wysyłka e-mailem | Inne |
|---|---|---|---|---|
| Cencert | dowolne | ✓ do wyboru | link do pobrania, ważny 60 min | – |
| SIGILLUM | dowolne | ✗ | ✗ | – |
| SimplySign | jeden z 4 narożników | ✗ | ✗ | plik pobiera się też automatycznie na telefon; raport kwalifikowanej walidacji; ankieta po podpisie |
| mSzafir | dowolne, **także wybór strony** | ✗ | ✗ | – |
| doPodpisu | dowolne | ✗ | załącznik, ale tylko po zgodzie na informacje handlowe i marketingowe od EuroCert | – |

- **Limit darmowych podpisów liczy się w miesiącu kalendarzowym.** Ekran wyboru dostawcy pokazuje: „Liczba dokumentów, które możesz bezpłatnie podpisać w tym miesiącu: 3.”
- **Wybór strony dla sygnaturki** zaobserwowano tylko w mSzafir. Test na dokumencie wielostronicowym pokazałby, czy pozostali dostawcy pozwalają umieścić sygnaturkę poza pierwszą stroną.
- **Dostawcy zachęcają do płatnych usług** po zakończeniu podpisu.

### E-maile od dostawców

| | Cencert | doPodpisu | Profil zaufany (podpis zaufany) |
|---|---|---|---|
| Nadawca | `rejestracja-cencert@cencert.pl` | `noreply@dopodpisu.pl` (wysyłka przez SendGrid) | `powiadomienia@pz.gov.pl` |
| Zawartość | link do pobrania z serwera Cencert, ważny 60 min, po tym czasie pliki są usuwane | podpisany PDF w załączniku | **powiadomienie bezpieczeństwa** bez dokumentu: login podpisującego (zamaskowany), data i rodzaj podpisu, kontakt, gdy to nie Ty podpisałeś |
| SPF / DKIM / DMARC | pass / pass (`cencert.pl`) / pass (p=quarantine) | pass / pass (`dopodpisu.pl` i `sendgrid.info`) / pass (p=quarantine) | pass / pass (`pz.gov.pl`) / pass (p=quarantine) |
| Plik zgodny z pobranym | nie sprawdzano | ✓ identyczny SHA-256 | nie dotyczy |

Wszystkie trzy domeny mają poprawnie skonfigurowane uwierzytelnianie poczty i politykę DMARC `quarantine`.
Model Cencert (link ważny 60 min) nie zostawia kopii dokumentu w skrzynce pocztowej. doPodpisu wysyła plik w załączniku, więc kopia z danymi osobowymi zostaje w skrzynce i przechodzi przez pośrednika wysyłki (SendGrid).
Profil zaufany wysyła tylko powiadomienie, podobne do powiadomień o logowaniu w bankowości.

## 7. Czego nadal nie wiemy

- Czy w płatnym trybie, który pozwala na kilka podpisów jednym certyfikatem (doPodpisu: do 5 plików w ciągu 24 h), wszystkie podpisy używają tego samego klucza. W darmowym trybie regulaminy przewidują jeden podpis na certyfikat, czego nie sprawdzano testem.
- Jak dostawcy postępują z dokumentem wielostronicowym (wybór strony sygnaturki).
- Dlaczego Adobe nie ufa trzem CA, które są na unijnej liście zaufania.

## 8. Skróty SHA-256 podpisanych plików (20.12.2026)

| Plik | SHA-256 |
|---|---|
| Cencert | `405c1b55bb33866eadff465447f3059f6c3581644dd9fff6204a971376d00998` |
| SIGILLUM | `04fc6e20168266a3f65fd88ccc40d214596836864bfb02afc4146634dbacb76d` |
| SimplySign | `f87d3dcbe4c00435b71a2d7a2e1a71c6bf64e0e044563193b0b86a78aa5f428e` |
| mSzafir | `5143aaf0963bbde2b7da559fd4e1bc4a6808202b2b164136d5d75fe6dc987022` |
| doPodpisu | `0b002b88f1a8901770ad9cac0e6ac4b894d0a5dcd45cd3964caff4427a19286f` |

## Źródła

- Regulamin usługi „Podpis kwalifikowany w aplikacji mObywatel” – Asseco Data Systems (Certum), wersja 1.0, ważny od 23.10.2025
- Regulamin usługi „Podpis kwalifikowany w aplikacji mObywatel” – EuroCert, wersja 1, ważny od 18.10.2025
- Regulamin usługi mSzafir – KIR (wersja z 23.09.2025)

- [Zasady realizacji usługi podpisu jednorazowego za pomocą mObywatel – Cencert](https://www.cencert.pl/zasady-realizacji-podpisu-jednorazowego-mobywatel/)
- Regulamin świadczenia usługi wydawania kwalifikowanych podpisów mobilnych – PWPW S.A. (ważny od 10.06.2026), [sigillum.pl](https://sigillum.pl/binaries/content/assets/Pliki/Regulaminy/Regulamin_swiadczenia_uslugi_podpis_zdalny.a.pdf)
