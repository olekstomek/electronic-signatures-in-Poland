# Słownik pojęć

🇵🇱 **Polski** | 🇬🇧 [English](../en/glossary.md)

Krótkie wyjaśnienia skrótów i pojęć używanych w dokumentacji – dla osób nietechnicznych i spoza Polski.
Pojęcia ułożono alfabetycznie w grupach tematycznych.

## Polskie usługi i dokumenty

### e-dowód
Polski dowód osobisty z warstwą elektroniczną (chipem), wydawany od 2019 r. Chip zawiera m.in. certyfikat do uwierzytelniania i – jeśli o to poproszono – certyfikat [podpisu osobistego](#podpis-osobisty). W [mObywatelu](#mobywatel) e-dowód przykłada się do telefonu ([NFC](#nfc)), aby potwierdzić tożsamość.

### eDO App
Aplikacja mobilna [PWPW](#dostawcy-i-instytucje) do korzystania z [e-dowodu](#e-dowód) przez [NFC](#nfc) – m.in. do składania [podpisu osobistego](#podpis-osobisty).

### ePUAP
Elektroniczna Platforma Usług Administracji Publicznej – państwowa platforma do załatwiania spraw urzędowych przez internet. Konto ePUAP jest powiązane z [profilem zaufanym](#profil-zaufany).

### mDowód
Cyfrowy dokument tożsamości w aplikacji [mObywatel](#mobywatel).

### mObywatel
Oficjalna rządowa aplikacja mobilna (Ministerstwo Cyfryzacji) z cyfrowymi dokumentami (m.in. [mDowód](#mdowód)) i usługami publicznymi. Pozwala bezpłatnie złożyć [podpis kwalifikowany](#qes) u jednego z pięciu [dostawców](#dostawca-qes) oraz [podpis osobisty](#podpis-osobisty).

### NFC
*Near Field Communication* – łączność bezprzewodowa krótkiego zasięgu, którą telefon odczytuje chip [e-dowodu](#e-dowód).

### PESEL
11-cyfrowy numer identyfikacyjny nadawany osobom w polskim rejestrze ludności. Zawiera zakodowaną datę urodzenia i płeć. Jest daną osobową – dlatego podpisanych plików nie publikujemy.

### PIN2
6-cyfrowy kod do [e-dowodu](#e-dowód), którym zatwierdza się [podpis osobisty](#podpis-osobisty).

### podpis osobisty
Polski [zaawansowany podpis elektroniczny](#ades) składany kluczem zapisanym w chipie [e-dowodu](#e-dowód). Równoważny podpisowi własnoręcznemu w sprawach urzędowych, ale nie jest [kwalifikowany](#qes).

### podpis zaufany
Polski podpis do spraw urzędowych, składany przez [profil zaufany](#profil-zaufany). Technicznie to [pieczęć](#pieczęć-elektroniczna) Ministerstwa Cyfryzacji z danymi osoby w treści, a nie podpis kluczem osoby.

### podpis.gov.pl
Rządowa strona do podpisywania dokumentów [podpisem zaufanym](#podpis-zaufany), [osobistym](#podpis-osobisty) lub [kwalifikowanym](#qes).

### profil zaufany
Bezpłatna państwowa tożsamość elektroniczna (login do usług publicznych). Można ją potwierdzić np. przez bank lub w urzędzie.

### sygnaturka
Widoczny znak podpisu na stronie PDF (grafika lub tekst z imieniem, nazwiskiem i datą). Ma znaczenie tylko wizualne – o ważności decyduje podpis kryptograficzny.

## Prawo i zaufanie

### AdES
*Advanced Electronic Signature* – zaawansowany podpis elektroniczny wg [eIDAS](#eidas): jednoznacznie przypisany do podpisującego i wykrywający każdą zmianę dokumentu. Nie musi opierać się na [certyfikacie kwalifikowanym](#certyfikat-kwalifikowany).

### AdESealQC
Oznaczenie z [EU DSS](#eu-dss): zaawansowana [pieczęć elektroniczna](#pieczęć-elektroniczna) oparta na [certyfikacie kwalifikowanym](#certyfikat-kwalifikowany), ale bez [QSCD](#qscd). Tak DSS ocenił [podpis zaufany](#podpis-zaufany).

### certyfikat kwalifikowany
[Certyfikat](#certyfikat) wydany przez kwalifikowanego [dostawcę usług zaufania](#dostawca-qes) zgodnie z [eIDAS](#eidas). Rozpoznaje się go po [QCStatements](#qcstatements).

### dostawca QES
Kwalifikowany dostawca usług zaufania (QTSP) – firma nadzorowana zgodnie z [eIDAS](#eidas), która wydaje [certyfikaty kwalifikowane](#certyfikat-kwalifikowany) i obsługuje [podpis kwalifikowany](#qes). W [mObywatelu](#mobywatel) jest ich pięciu: Cencert, SIGILLUM, SimplySign, mSzafir i doPodpisu.

### eIDAS
Rozporządzenie UE nr 910/2014 (zmienione rozporządzeniem 2024/1183, tzw. eIDAS 2) o identyfikacji elektronicznej i usługach zaufania. Określa m.in. rodzaje podpisów i ich skutki prawne w całej UE.

### EPTC / EUDI Wallet
Europejski Portfel Tożsamości Cyfrowej (*European Digital Identity Wallet*) – aplikacja wymagana przez [eIDAS](#eidas) 2, którą każde państwo UE ma udostępnić obywatelom. Ma potwierdzać tożsamość w całej UE, przechowywać poświadczenia i pozwalać bezpłatnie składać [podpis kwalifikowany](#qes) w sprawach prywatnych. W Polsce ma być częścią ekosystemu [mObywatela](#mobywatel). Więcej: [rodzaje podpisów](signature-types.md#co-dalej-europejski-portfel-tożsamości-cyfrowej-eptc).

### EUTL / LOTL
Unijne listy zaufania. Każde państwo publikuje listę swoich kwalifikowanych dostawców (*Trusted List*), a Komisja Europejska – listę tych list (*List of Trusted Lists*). Walidatory używają ich, by sprawdzić, czy wystawca certyfikatu jest kwalifikowany.

### NCCert
Narodowe Centrum Certyfikacji – polski główny [urząd certyfikacji](#ca) prowadzony przez Narodowy Bank Polski.

### pieczęć elektroniczna
Odpowiednik podpisu dla osoby prawnej (firmy, urzędu). Potwierdza pochodzenie i integralność dokumentu, ale nie jest podpisem człowieka.

### QES
*Qualified Electronic Signature* – kwalifikowany podpis elektroniczny. Najwyższy poziom wg [eIDAS](#eidas): [AdES](#ades) oparty na [certyfikacie kwalifikowanym](#certyfikat-kwalifikowany) i złożony w [QSCD](#qscd). W całej UE ma skutek prawny podpisu własnoręcznego.

### QESig
Oznaczenie z [EU DSS](#eu-dss) dla podpisu uznanego za [QES](#qes).

## Certyfikaty i kryptografia

### CA
*Certification Authority* – urząd certyfikacji, czyli podmiot, który wystawia i podpisuje [certyfikaty](#certyfikat). **Certyfikat CA** to certyfikat samego urzędu; walidator potrzebuje go, by zbudować łańcuch od certyfikatu podpisującego do zaufanego korzenia (np. [NCCert](#nccert)).

### certyfikat
Elektroniczne zaświadczenie (standard X.509), które wiąże klucz publiczny z osobą lub instytucją i jest podpisane przez [CA](#ca). Ma okres ważności – w testowanych usługach od 15 minut do ok. 10 lat.

### CRL
*Certificate Revocation List* – lista unieważnionych certyfikatów publikowana okresowo przez [CA](#ca). Alternatywą jest [OCSP](#ocsp).

### DigestInfo
Struktura w podpisie RSA (PKCS#1 v1.5), która zawiera identyfikator funkcji skrótu i sam skrót. W [podpisie zaufanym](#podpis-zaufany) brakuje w niej parametru `NULL`, którego wymaga RFC 8017.

### ECDSA, P-256, P-384
Algorytm podpisu oparty na krzywych eliptycznych. P-256 i P-384 to standardowe krzywe (NIST) – liczba oznacza rozmiar klucza w bitach. Daje bezpieczeństwo porównywalne z [RSA](#rsa) przy znacznie krótszych kluczach.

### funkcja skrótu (SHA-256, SHA-384)
Funkcja, która z dowolnych danych liczy krótki „odcisk palca” o stałej długości. Podpisuje się skrót dokumentu, a nie cały dokument; każda zmiana dokumentu zmienia skrót.

### HSM
*Hardware Security Module* – sprzętowy moduł do bezpiecznego przechowywania kluczy i wykonywania operacji kryptograficznych. W podpisie zdalnym klucz podpisującego leży w HSM u [dostawcy](#dostawca-qes).

### OCSP
*Online Certificate Status Protocol* – protokół, którym walidator pyta [CA](#ca) o status pojedynczego certyfikatu (ważny / unieważniony). Odpowiedź jest mniejsza niż pełna [CRL](#crl).

### OID
*Object Identifier* – numeryczny identyfikator (np. `0.4.0.194112.1.2`) oznaczający w certyfikacie m.in. politykę certyfikacji lub typ rozszerzenia.

### QCStatements
Rozszerzenie certyfikatu z deklaracjami kwalifikowanymi, np. *QcCompliance* (certyfikat kwalifikowany), *QcSSCD* (klucz w [QSCD](#qscd)), *QcType* (podpis lub pieczęć).

### QSCD
*Qualified Signature Creation Device* – kwalifikowane urządzenie do składania podpisu. Może to być karta kryptograficzna albo – przy podpisie zdalnym – [HSM](#hsm) dostawcy. Wszyscy dostawcy QES w mObywatelu deklarują w certyfikacie, że klucz jest w QSCD.

### RSA
Najpopularniejszy algorytm podpisu z kluczem publicznym. Bezpieczeństwo zależy od długości klucza – w testach 2048–4096 bitów.

### TSA / znacznik czasu
*Time-Stamping Authority* – zaufany serwis, który poświadcza, że dane istniały w danej chwili. Znacznik czasu w podpisie dowodzi, że podpis istniał najpóźniej w tej chwili – niezależnie od zegara komputera podpisującego.

## Formaty podpisu i PDF

### B-B, B-T, B-LT, B-LTA
Poziomy profilu *baseline* w normach ETSI (PAdES, XAdES, CAdES):
- **B-B** – podstawowy podpis,
- **B-T** – plus [znacznik czasu](#tsa--znacznik-czasu) podpisu,
- **B-LT** – plus dane do walidacji ([certyfikaty](#certyfikat), [OCSP](#ocsp)/[CRL](#crl)) zapisane w pliku,
- **B-LTA** – plus znacznik czasu dokumentu ([DocTS](#docts)), który zabezpiecza te dane na lata.

Analogia: paragon bez daty (B-B), z pieczątką z datą (B-T), z kopią regulaminu sklepu z tego dnia (B-LT), całość zszyta i opieczętowana (B-LTA).

### CMS / PKCS#7
Standardowy format „koperty” podpisu kryptograficznego. W PDF podpis CMS jest zapisany w polu `/Contents`.

### DocTS
*Document Timestamp* – znacznik czasu całego dokumentu PDF (wraz z dotychczasowymi podpisami i danymi walidacyjnymi). Potrzebny do poziomu [B-LTA](#b-b-b-t-b-lt-b-lta).

### DSS (słownik w PDF)
*Document Security Store* – słownik w pliku PDF z danymi do walidacji: [certyfikatami](#certyfikat), odpowiedziami [OCSP](#ocsp) i listami [CRL](#crl). Nie mylić z walidatorem [EU DSS](#eu-dss).

### EPES / BES
Starsze poziomy podpisu XAdES/PAdES/CAdES sprzed profili *baseline*: BES – podstawowy, EPES – z identyfikatorem polityki podpisu.

### LTV
*Long-Term Validation* – możliwość sprawdzenia podpisu po latach, gdy certyfikaty wygasły, a serwery OCSP/CRL mogą już nie działać. Wymaga zapisania danych walidacyjnych w pliku.

### PAdES
*PDF Advanced Electronic Signatures* – standard ETSI podpisu w plikach PDF. Podpis jest częścią pliku PDF i widać go w czytnikach PDF.

### XAdES
*XML Advanced Electronic Signatures* – standard ETSI podpisu w formacie XML:
- **otaczający** (*enveloping*) – podpisywany plik jest zakodowany wewnątrz elementu podpisu,
- **otoczony** (*enveloped*) – podpis jest wewnątrz podpisywanego dokumentu XML.

Plik XAdES z podpisem zaufanym zawiera PDF w środku; do jego odczytu potrzebne jest narzędzie (np. podpis.gov.pl).

### aktualizacja inkrementalna
Sposób dopisywania zmian na końcu pliku PDF bez naruszania wcześniejszych bajtów. Dzięki temu kolejne podpisy i dane walidacyjne nie unieważniają poprzednich.

## Narzędzia

### Adobe Acrobat Reader
Popularny czytnik PDF, który pokazuje status podpisów. Korzysta z własnej kopii list zaufania [EUTL](#eutl--lotl). Nie otwiera plików [XAdES](#xades).

### EU DSS
*Digital Signature Service* – otwartoźródłowa biblioteka i walidator podpisów Komisji Europejskiej, zgodny z normami ETSI i [eIDAS](#eidas). Biblioteka: [esig/dss](https://github.com/esig/dss), aplikacje demonstracyjne (webowa i *standalone*): [esig/dss-demonstrations](https://github.com/esig/dss-demonstrations). Do testu użyto lokalnej aplikacji *standalone* w wersji 6.5.1 – patrz [metodologia](methodology.md#walidatory-i-ich-wersje).

### OpenSSL
Popularna otwartoźródłowa biblioteka kryptograficzna. Ściśle weryfikuje podpisy RSA i dlatego odrzuca podpis zaufany z niepełnym [DigestInfo](#digestinfo).

### pyHanko
Biblioteka Pythona do podpisywania i analizy podpisów PDF; użyta w narzędziach tego repozytorium.

## Dostawcy i instytucje

| Nazwa | Kto to |
|---|---|
| Asseco Data Systems (Certum) | dostawca usługi SimplySign |
| Enigma SOI | dostawca usługi Cencert |
| EuroCert | dostawca usługi doPodpisu; wystawca certyfikatu pieczęci podpisu zaufanego |
| KIR (Krajowa Izba Rozliczeniowa) | dostawca usługi mSzafir |
| Ministerstwo Cyfryzacji | odpowiada za [mObywatel](#mobywatel) i [podpis zaufany](#podpis-zaufany) |
| MSWiA (Ministerstwo Spraw Wewnętrznych i Administracji) | wystawca certyfikatów w [e-dowodzie](#e-dowód) |
| PWPW (Polska Wytwórnia Papierów Wartościowych) | producent [e-dowodu](#e-dowód) i [eDO App](#edo-app); dostawca usługi SIGILLUM |
