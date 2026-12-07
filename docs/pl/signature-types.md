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
- Tożsamość potwierdza się, przykładając e-dowód do telefonu. Dostawca wystawia wtedy krótkoterminowy certyfikat kwalifikowany (w teście: od 15 minut do 24 godzin) i składa podpis w swoim kwalifikowanym urządzeniu (HSM).
- Podpis można rozpocząć na komputerze na stronie podpis.mobywatel.gov.pl i zatwierdzić w telefonie.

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

## Źródła

- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany) – rodzaje podpisów, limity plików, moc prawna podpisu zaufanego
- [Podpisz dokument w aplikacji mObywatel – gov.pl (Ministerstwo Cyfryzacji)](https://www.gov.pl/web/cyfryzacja/podpisz-dokument-w-aplikacji-mobywatel--szybko-bezpiecznie-cyfrowo) – podpis osobisty w mObywatelu, PIN2
- [Nowa usługa w aplikacji mObywatel – rp.pl](https://www.rp.pl/w-sadzie-i-w-urzedzie/art41847181-nowa-usluga-w-aplikacji-mobywatel-minister-jedno-z-wiekszych-osiagniec) – limit 10 MB dla podpisu osobistego
- [mObywatel – pięć e-podpisów miesięcznie za darmo – prawo.pl](https://www.prawo.pl/samorzad/mobywatel-zyskuje-nowe-funkcjonalnosci,535506.html) – PDF do 5 MB, NFC, pełnoletność, podpis.mobywatel.gov.pl
- [Podpis kwalifikowany w mObywatelu z coraz większym zainteresowaniem – podatki.biz](https://www.podatki.biz/artykuly/podpis-kwalifikowany-w-mobywatelu-z-coraz-wiekszym-zainteresowaniem_16_60318.htm) – pięciu dostawców, w tym doPodpisu
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany) – oficjalny opis usługi
