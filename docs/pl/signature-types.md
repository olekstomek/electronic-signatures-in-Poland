# Rodzaje podpisów elektronicznych w Polsce

🇵🇱 **Polski** | 🇬🇧 [English](../en/signature-types.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

W teście porównano trzy rodzaje podpisu, które obywatel może złożyć bezpłatnie.
Najprościej rozróżnić je pytaniem: **czyj klucz podpisuje dokument i kto ręczy za tożsamość?**

| | Podpis kwalifikowany (QES) | Podpis osobisty | Podpis zaufany |
|---|---|---|---|
| Gdzie jest klucz | w HSM u dostawcy (podpis zdalny – wariant z mObywatela) | w chipie e-dowodu | u państwa (pieczęć Ministerstwa Cyfryzacji) |
| Na kogo jest certyfikat | na Ciebie (imię, nazwisko, PESEL) | na Ciebie (imię, nazwisko, PESEL) | na Ministerstwo Cyfryzacji; Twoje dane są w treści podpisu |
| Podstawa prawna | eIDAS (UE) | prawo krajowe | prawo krajowe |
| Moc prawna | równoważny podpisowi własnoręcznemu w całej UE | równoważny własnoręcznemu w kontaktach z administracją publiczną | w sprawach urzędowych; gov.pl wskazuje, że nie ma mocy prawnej w sprawach prywatnych |
| Jak złożyć za darmo | mObywatel (aplikacja lub podpis.mobywatel.gov.pl) | mObywatel („Podpisz dokument”), eDO App, podpis.gov.pl | podpis.gov.pl z profilem zaufanym |

Analogia z płatności: podpis osobisty działa jak karta EMV w terminalu (kryptogram liczy chip),
podpis kwalifikowany w mObywatelu jak płatność z kartą w chmurze, gdzie karta tylko potwierdza tożsamość,
a podpis zaufany jak potwierdzenie przelewu w PDF, które bank podpisuje swoją pieczęcią w imieniu klienta.

## Podpis kwalifikowany w mObywatelu

- Do wyboru jest pięciu dostawców: Cencert (Enigma), SimplySign (Asseco Data Systems), SIGILLUM (PWPW), mSzafir (KIR) i doPodpisu (EuroCert). Wcześniej dostawców było czterech, doPodpisu doszedł później.
- Bezpłatnie można podpisać 5 dokumentów miesięcznie, tylko w sprawach prywatnych. Dokument musi być plikiem PDF do 5 MB.
- Wymagane: pełnoletność, e-dowód z warstwą elektroniczną, mDowód w aplikacji i telefon z NFC.
- Tożsamość potwierdza się, przykładając e-dowód do telefonu (po wpisaniu numeru CAN z przodu dowodu; PIN nie jest potrzebny). Dostawca wystawia wtedy krótkoterminowy certyfikat kwalifikowany (w teście: od 15 minut do 24 godzin) i składa podpis w swoim kwalifikowanym urządzeniu (HSM).
- Podpis można rozpocząć na komputerze na stronie podpis.mobywatel.gov.pl (logowanie m.in. profilem zaufanym, bankowością elektroniczną, e-dowodem lub aplikacją mObywatel). Po wyborze dostawcy strona przekierowuje do jego domeny. Tam trzeba zeskanować kod QR w aplikacji mObywatel (albo, przy pracy tylko na telefonie, wpisać kod ze strony dostawcy), potwierdzić dane przekazywane dostawcy, potwierdzić tożsamość e-dowodem i zatwierdzić operację; zależnie od dostawcy zatwierdzenie przychodzi jako powiadomienie PUSH. Według autora testu taki krok zatwierdzenia był u wszystkich pięciu dostawców ([instrukcja mObywatel](https://info.mobywatel.gov.pl/pytania-odpowiedzi#podpis-kwalifikowany)).

## Podpis osobisty

- Wymaga e-dowodu z certyfikatem podpisu osobistego (trzeba o niego poprosić we wniosku o dowód i aktywować go, nadając PIN2) oraz 6-cyfrowego kodu PIN2.
- W aplikacji mObywatel usługa nazywa się „Podpisz dokument” i obsługuje pliki PDF do 10 MB. Podpis osobisty można też złożyć na komputerze z czytnikiem (oprogramowanie e-dowód, m.in. „E-dowód podpis elektroniczny”) oraz w aplikacji eDO App od PWPW.
- Klucz nie opuszcza chipu dowodu. W teście mObywatel i eDO App użyły tego samego klucza.
- Używany wobec osób i firm prywatnych wymaga zgody drugiej strony na taką formę podpisu.

## Podpis zaufany

- Wymaga ważnego profilu zaufanego. Usługa na gov.pl jest bezpłatna.
- Strona podpis.gov.pl przyjmuje pliki do 25 MB (do 5 plików, łącznie 25 MB) i obsługuje formaty PAdES, XAdES (otoczony i otaczający) oraz inne.
- Według gov.pl podpis zaufany działa w sprawach urzędowych i w kontaktach z administracją, ale nie w sprawach prywatnych (np. umowy z firmą lub osobą prywatną).
- Technicznie to **pieczęć Ministerstwa Cyfryzacji**, a nie podpis osoby: w teście dane podpisującego (imię, nazwisko, PESEL, login ePUAP) zostały zapisane tekstem w polu `/Reason` podpisu PAdES, a w XAdES – w podpisanym elemencie `PodpisZP` (tam także numeryczny identyfikator profilu zaufanego).

## Co dalej: Europejski Portfel Tożsamości Cyfrowej (EPTC)

- **Skąd się bierze.** Rozporządzenie eIDAS 2 (UE 2024/1183) zobowiązuje każde państwo UE do udostępnienia obywatelom co najmniej jednego bezpłatnego portfela tożsamości cyfrowej (*EUDI Wallet*, po polsku EPTC) do 24.12.2026. Portfel ma m.in. potwierdzać tożsamość online i offline, przechowywać poświadczenia (np. dokumenty, uprawnienia) i umożliwiać **bezpłatne składanie podpisu kwalifikowanego w celach nieprofesjonalnych**.
- **Polska ustawa.** Rząd przyjął projekt 17.11.2026, a Sejm uchwalił ustawę w grudniu 2026 (trafiła do Senatu). Według gov.pl portfel będzie częścią ekosystemu mObywatela (demonstracyjna aplikacja w środowisku testowym nazywa się „mObywatel Europa”). Według prawo.pl w pierwszym etapie będzie to osobna aplikacja dostępna także z poziomu mObywatela, docelowo połączona z nim pod nazwą „mObywatel Europa”, a obecne usługi mObywatela zostaną zachowane. W wersji projektu z lutego 2026 dostawcy usług zaufania mieli przystępować do usługi dobrowolnie i otrzymywać comiesięczną rekompensatę.
- **Kto musi akceptować portfel.** Urzędy, które wymagają identyfikacji elektronicznej, oraz od 24.12.2027 firmy prywatne zobowiązane prawem do silnego uwierzytelniania (np. banki, telekomy), z wyjątkiem mikro- i małych firm.
- **Co to oznacza dla usług z tego porównania (ocena autorów, nie fakt).** Portfel nie tworzy nowego rodzaju podpisu. Podpis kwalifikowany nadal będzie składał kwalifikowany dostawca usług zaufania w swoim urządzeniu (HSM), a portfel zastąpi głównie krok potwierdzenia tożsamości i interfejs. Obecny model mObywatela (e-dowód przez NFC + jeden z pięciu dostawców) już dziś wygląda jak wczesna wersja tego schematu, więc dostawcy będą raczej zapleczem portfela niż jego konkurencją. Profil zaufany i podpis osobisty to usługi krajowe; ustawa rozszerza profil zaufany (m.in. o służbowe środki identyfikacji dla pracowników sektora publicznego), a nie go wygasza.

## Źródła

- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany) – rodzaje podpisów, limity plików, moc prawna podpisu zaufanego
- [Podpisz dokument w aplikacji mObywatel – gov.pl (Ministerstwo Cyfryzacji)](https://www.gov.pl/web/cyfryzacja/podpisz-dokument-w-aplikacji-mobywatel--szybko-bezpiecznie-cyfrowo) – podpis osobisty w mObywatelu, PIN2
- [Nowa usługa w aplikacji mObywatel – rp.pl](https://www.rp.pl/w-sadzie-i-w-urzedzie/art41847181-nowa-usluga-w-aplikacji-mobywatel-minister-jedno-z-wiekszych-osiagniec) – limit 10 MB dla podpisu osobistego
- [mObywatel – pięć e-podpisów miesięcznie za darmo – prawo.pl](https://www.prawo.pl/samorzad/mobywatel-zyskuje-nowe-funkcjonalnosci,535506.html) – PDF do 5 MB, NFC, pełnoletność, podpis.mobywatel.gov.pl
- [Podpis kwalifikowany w mObywatelu z coraz większym zainteresowaniem – podatki.biz](https://www.podatki.biz/artykuly/podpis-kwalifikowany-w-mobywatelu-z-coraz-wiekszym-zainteresowaniem_16_60318.htm) – pięciu dostawców, w tym doPodpisu
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany) – oficjalny opis usługi
- [Rząd przyjął projekt ustawy o Europejskim Portfelu Tożsamości Cyfrowej – gov.pl](https://www.gov.pl/web/cyfryzacja/rzad-przyjal-projekt-ustawy-o-europejskim-portfelu-tozsamosci-cyfrowej) – EPTC w ekosystemie mObywatela
- [Europejski portfel tożsamości cyfrowej – rząd przyjął projekt ustawy – prawo.pl](https://www.prawo.pl/samorzad/europejski-portfel-tozsamosci-cyfrowej-rozszerzenie-profilu-zaufanego-rzad-przyjal-projekt-ustawy,1558448.html) – „mObywatel Europa”, rozszerzenie profilu zaufanego
- [Cyfrowy portfel EPTC – Sejm uchwalił ustawę – tabletowo.pl](https://www.tabletowo.pl/cyfrowy-portfel-eptc-sejm-uchwalil-ustawe/)
- [Ustawa wdrażająca eIDAS2 (projekt) – Lege Artis](https://czasopismo.legeartis.org/2026/02/ustawa-wdrazajaca-rozporzadzenie-eidas2-europejski-portfel-tozsamosci-cyfrowej-aplikacji-mobywatel-projekt/) – bezpłatny QES, rekompensata dla dostawców (wersja projektu z lutego 2026)
- [European Digital Identity Wallet – timetable – Garrigues](https://www.garrigues.com/en_GB/garrigues-digital/european-digital-identity-wallet-now-has-timetable-tasks-be-completed-december) – terminy 24.12.2026 i 24.12.2027
