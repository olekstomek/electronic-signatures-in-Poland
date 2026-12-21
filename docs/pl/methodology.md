# Metodologia, ograniczenia i prywatność

🇵🇱 **Polski** | 🇬🇧 [English](../en/methodology.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

## Przebieg testu

1. Wygenerowano wzorcowy dokument `test-document/qes_test_document.pdf` skryptem
   [`generate_test_document.py`](../../test-document/generate_test_document.py) (ReportLab 5.0.1, fonty DejaVu).
   W środowisku autora (ReportLab 5.0.1, ta sama wersja fontów DejaVu) skrypt daje plik identyczny co do bajtu; inna wersja fontów daje inny skrót (SHA-256 wzorca `b4e505fa323195060e2933df3ed719289d144c7a4a88285036c9f7a9feb8098c`).
2. Osobną kopię wzorca podpisano 30.11.2026:
   - u każdego z pięciu dostawców QES przez stronę podpis.mobywatel.gov.pl (z potwierdzeniem w aplikacji mObywatel i e-dowodem przez NFC),
   - podpisem osobistym w aplikacji mObywatel („Podpisz dokument”) i w aplikacji eDO App,
   - podpisem zaufanym na podpis.gov.pl w trzech formatach: PAdES, XAdES otaczający i XAdES otoczony.
3. 20.12.2026 ([druga runda](second-round.md)) podpisano ponownie osobne kopie wzorca u pięciu dostawców QES, żeby porównać klucze i zwalidować podpisy zaraz po podpisaniu.
4. Pliki PDF przeanalizowano skryptem [`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py), a pliki XAdES skryptem [`tools/analyze_xades.py`](../../tools/analyze_xades.py).

## Jak ocenić poziom PAdES

| Poziom | Warunek | Analogia |
|---|---|---|
| B-B | `SubFilter` = `ETSI.CAdES.detached`, atrybut `signing-certificate-v2` (lub v1), brak atrybutu `signing-time` (czas w `/M`), bez znacznika czasu | paragon bez daty |
| B-T | + znacznik czasu podpisu | paragon z pieczątką z datą |
| B-LT | + dane walidacyjne (certyfikaty, OCSP/CRL) w słowniku DSS | paragon z kopią regulaminu sklepu z tego dnia |
| B-LTA | + znacznik czasu dokumentu (DocTS) obejmujący DSS | całość zszyta i opieczętowana na lata |

Poziomy w raporcie to ocena na podstawie struktury pliku, a nie wynik certyfikowanego walidatora.

## Ograniczenia

- **Analiza narzędziami z repozytorium działa offline.** Nie sprawdza statusu certyfikatów w OCSP/CRL ani łańcucha zaufania do unijnych list zaufania (TSL), tylko integralność i poprawność matematyczną podpisu. Pełną walidację wykonano osobno w EU DSS i Adobe – patrz [validation-results.md](validation-results.md).
- **Dwa podpisy na dostawcę QES (30.11 i 20.12.2026).** Wiadomo, że klucz zmienia się między sesjami; w jednej sesji regulaminy przewidują jeden podpis na certyfikat, czego nie sprawdzano testem.
- **Dwa momenty w czasie.** Dostawcy zmieniają swoje usługi (np. Cencert dodał sygnaturkę między październikiem a listopadem 2026), więc wyniki mogą się zdezaktualizować.
- Wysyłkę e-mailem sprawdzono w [drugiej rundzie](second-round.md); zatwierdzanie w aplikacji mObywatel (kod QR lub kod do wpisania, potem zatwierdzenie operacji) autor testu potwierdził u wszystkich pięciu dostawców.

Do pełnej walidacji można użyć demonstracyjnego walidatora Komisji Europejskiej (EU DSS) lub Adobe Acrobat Reader.

## Walidatory i ich wersje

Kod EU DSS jest w dwóch repozytoriach Komisji Europejskiej na GitHubie (oba na licencji LGPL-2.1):

- [esig/dss](https://github.com/esig/dss) – biblioteka Javy, która tworzy i waliduje podpisy AdES oraz obsługuje listy zaufania i OCSP/CRL. To silnik, z którego korzystają inne aplikacje.
- [esig/dss-demonstrations](https://github.com/esig/dss-demonstrations) – aplikacje demonstracyjne zbudowane na tej bibliotece: aplikacja webowa (*dss-demo-webapp*; *dss-demo-bundle* to ta aplikacja razem z serwerem Tomcat i środowiskiem Java) i aplikacja *standalone*. Opisy [wydań](https://github.com/esig/dss-demonstrations/releases) tego repozytorium linkują do gotowego pakietu *dss-demo-bundle*, a aplikację *standalone* (użytą w teście) pobiera się ze [strony Komisji Europejskiej](https://ec.europa.eu/digital-building-blocks/DSS/webapp-demo/signature-standalone).

Analogia: biblioteka to silnik, a aplikacja demonstracyjna to samochód, w którym ten silnik zamontowano.

Wynik walidacji może zależeć od wersji DSS, bo nowe wydania zmieniają reguły polityki walidacji i obsługę list zaufania. Zależy też od stanu list zaufania i odpowiedzi OCSP/CRL w dniu walidacji. Dlatego zapisujemy wersję użytą w każdej rundzie:

| Runda | Podpisanie | Walidacja | EU DSS | Adobe Acrobat Reader |
|---|---|---|---|---|
| 1 ([wyniki](validation-results.md)) | 30.11.2026 | 4.12.2026; ponownie w EU DSS 20.12.2026 | 6.5.1 (*standalone*) | 26.003.22182 |
| 2 ([opis](second-round.md)) | 20.12.2026 | 20.12.2026 | 6.5.1 (*standalone*) | 26.003.22210 |

Obie rundy sprawdzono tą samą wersją EU DSS, więc różnice w wynikach EU DSS nie wynikają ze zmiany wersji programu (listy zaufania pobierano jednak na nowo przed każdą walidacją). Adobe Acrobat Reader zaktualizował się między rundami. Wersja DSS 6.5.2 ukazała się 18.12.2026 ([wydanie w esig/dss-demonstrations](https://github.com/esig/dss-demonstrations/releases)), dwa dni przed drugą rundą, i nie była używana.

## Jak sprawdzić podpis zaufany w EU DSS i Adobe

Nasza analiza wykazała, że podpis RSA w podpisie zaufanym nie przechodzi ścisłej weryfikacji OpenSSL (brak `NULL` w `DigestInfo`).
Czy akceptują go walidatory, z których korzystają ludzie i urzędy, można sprawdzić tak:

1. **EU DSS (walidator referencyjny Komisji Europejskiej).** Najbezpieczniej uruchomić go lokalnie: pobrać aplikację *standalone* ze [strony Komisji Europejskiej](https://ec.europa.eu/digital-building-blocks/DSS/webapp-demo/signature-standalone) albo pakiet *dss-demo-bundle* (link w opisie [wydania esig/dss-demonstrations](https://github.com/esig/dss-demonstrations/releases)) i otworzyć „Validate a signature”. Wersja online (`ec.europa.eu/digital-building-blocks/DSS/webapp-demo/validation`) też działa, ale wysyła plik na serwery Komisji Europejskiej – podpisany plik zawiera PESEL. W raporcie szczegółowym (*Detailed report*) należy sprawdzić blok *Cryptographic verification* / *Signature intact*: wynik `PASSED` oznacza, że DSS akceptuje taki `DigestInfo`.
2. **Adobe Acrobat Reader.** Otworzyć PDF, panel „Podpisy”, „Weryfikuj wszystkie”. Komunikat o zmodyfikowanym lub uszkodzonym dokumencie oznaczałby odrzucenie podpisu, a „Dokument nie został zmodyfikowany” – akceptację kryptograficzną. Status tożsamości (zaufany / nieznany) to osobna kwestia: zależy od włączenia list zaufania UE w *Preferencje → Menedżer zaufania*.
3. Pliki XAdES można sprawdzić w EU DSS tak samo jak PDF; Adobe ich nie obsługuje.

## Prywatność

**Podpisane pliki nie są publikowane w tym repozytorium.** Każdy z nich zawiera dane osobowe podpisującego:

- certyfikaty QES i podpisu osobistego mają w podmiocie imię, nazwisko i `serialNumber = PNOPL-<PESEL>`,
- podpis zaufany zapisuje imię, nazwisko, PESEL i login ePUAP tekstem w polu `/Reason` (PAdES) albo w elemencie `PodpisZP` (XAdES, dodatkowo z numerycznym identyfikatorem profilu zaufanego),
- pole `/Name` słownika podpisu zawiera imię i nazwisko (podpis zaufany, SimplySign, podpis osobisty w mObywatelu),
- sygnaturki graficzne pokazują imię i nazwisko.

Tych danych nie da się usunąć bez unieważnienia podpisu, bo są objęte podpisem albo są częścią certyfikatu.
Jeśli chcesz powtórzyć test i podzielić się wynikami, publikuj wynik narzędzia (maskuje dane osobowe), a nie podpisane pliki.

Narzędzie do PDF maskuje: imię, nazwisko, PESEL, numer seryjny certyfikatu, odcisk klucza osobistego i treść `/Reason`. Narzędzie do XAdES wypisuje tylko nazwy elementów, bez ich wartości.
