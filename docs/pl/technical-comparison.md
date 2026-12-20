# Porównanie techniczne podpisów

🇵🇱 **Polski** | 🇬🇧 [English](../en/technical-comparison.md)

Niejasne skróty i pojęcia wyjaśnia [słownik](glossary.md).

Wyniki analizy plików podpisanych 30.11.2026 (ok. 23:00–23:50 czasu polskiego).
Każdy plik powstał z tego samego wzorca `test-document/qes_test_document.pdf`
(SHA-256 `b4e505fa…098c`, 67 037 bajtów), więc różnice wynikają wyłącznie z procesu podpisu.

Analizę wykonano narzędziem [`tools/analyze_pdf_signatures.py`](../../tools/analyze_pdf_signatures.py)
(pyHanko, pikepdf, asn1crypto), **offline** – bez sprawdzania statusu certyfikatów w sieci.
Opis metody i ograniczeń: [methodology.md](methodology.md).

Skróty w tabelach:

| Skrót | Znaczenie |
|---|---|
| **QES** | kwalifikowany podpis elektroniczny (eIDAS) |
| **TSA** | wystawca znaczników czasu |
| **DSS** | słownik w PDF z danymi do walidacji (certyfikaty, OCSP, CRL) |
| **DocTS** | znacznik czasu całego dokumentu (`/DocTimeStamp`, `ETSI.RFC3161`) |

## 1. Podsumowanie

| | Cencert | SIGILLUM | SimplySign | mSzafir | doPodpisu | Podpis zaufany | Podpis osobisty (mObywatel) | Podpis osobisty (eDO App) |
|---|---|---|---|---|---|---|---|---|
| Dostawca | Enigma SOI | PWPW | Asseco Data Systems (Certum) | KIR | EuroCert | Ministerstwo Cyfryzacji (pieczęć) | MSWiA (e-dowód) | MSWiA (e-dowód) |
| Rodzaj podpisu | QES | QES | QES | QES | QES | podpis zaufany | podpis osobisty | podpis osobisty |
| Format PDF (`/SubFilter`) | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `adbe.pkcs7.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` | `ETSI.CAdES.detached` |
| Poziom PAdES (ocena) | **B-LT** | **B-LTA** | **B-LTA**¹ | **B-T** | poza profilem baseline² | B-B | poza profilem baseline³ | B-B |
| Algorytm klucza | ECDSA P-256 | RSA 3072 | RSA 3072 | RSA 3072 | RSA 2048 | RSA 2048 | ECDSA P-384 | ECDSA P-384 |
| Funkcja skrótu | SHA-256 | SHA-384 | SHA-256 | SHA-256 | SHA-256 | SHA-256 | SHA-384 | SHA-384 |
| Ważność certyfikatu | **15 min** | **1 h** | 24 h | 24 h | 24 h | 3 lata (certyfikat pieczęci) | ok. 10 lat (jak dowód) | ok. 10 lat (jak dowód) |
| Znacznik czasu podpisu | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |
| Dane walidacyjne w pliku (DSS) | OCSP | OCSP | CRL | ✗ | ✗ | ✗ | ✗ | ✗ |
| Znacznik czasu dokumentu (DocTS) | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Przyrost pliku | +95 292 B | **+185 746 B** | +134 295 B | +142 892 B | +36 275 B | +43 697 B | **+29 869 B** | +51 563 B |

¹ Plik zawiera CRL i znacznik czasu dokumentu, ale nie zawiera certyfikatu CA (Certum QCA G3 R35). Osadzona lista CRL została wydana (thisUpdate 15:10 UTC) ok. 7 h przed wystawieniem certyfikatu podpisującego (22:08 UTC), więc nie może potwierdzić jego statusu – EU DSS jej nie uznał i pobrał odpowiedź OCSP z sieci (patrz [validation-results.md](validation-results.md)).
² Brak atrybutu `signing-certificate-v2` i stary `SubFilter` – to „klasyczny” podpis PDF (PKCS#7) ze znacznikiem czasu, nie profil PAdES baseline.
³ Struktura jak B-B, ale z atrybutem `signing-time`, którego profil PAdES baseline nie dopuszcza na żadnym poziomie (czas deklarowany powinien być w polu `/M` słownika podpisu).

Wszystkie pliki zachowują oryginalne bajty wzorca bez zmian (podpis dopisany jako **aktualizacja inkrementalna**) i we wszystkich skrót dokumentu zgadza się z podpisem.

## 2. Struktura pliku PDF

| | Rewizje | Co dopisano po oryginale | Rezerwa na podpis (`/Contents`) | Wykorzystanie rezerwy |
|---|---|---|---|---|
| Cencert | 3 | podpis → DSS | 8 191 B | 48% |
| SIGILLUM | 4 | podpis → DSS → DocTS | 18 944 B | 32% |
| SimplySign | 3 | podpis → DSS + DocTS | 7 258 B | 80% |
| mSzafir | 2 | podpis | 25 000 B | 31% |
| doPodpisu | 2 | podpis | 8 196 B | **88%** |
| Podpis zaufany | 2 | podpis | 9 472 B | 30% |
| Podpis osobisty (mObywatel) | 2 | podpis | 9 472 B | 15% |
| Podpis osobisty (eDO App) | 2 | podpis | 9 472 B | 16% |

Rezerwa to miejsce wypełnione zerami, w które wpisuje się podpis po policzeniu skrótu. Zbyt mała rezerwa grozi
błędem przy dokładaniu znacznika czasu, zbyt duża tylko powiększa plik. Najciaśniej liczy doPodpisu (88% wykorzystania), a najwięcej bajtów rezerwuje mSzafir (25 000 B na 7,6 kB podpisu).

### Ślady bibliotek i ciekawostki

| | Obserwacja |
|---|---|
| SimplySign | `/Prop_Build`: `SFS-PAdES PdfBox`, producent „Asseco Data Systems”, wersja 6.5.2.0, kompilacja 2025-07-22, system Linux – czyli rozwiązanie oparte na Apache PDFBox (Java). |
| doPodpisu | Dopisuje do `/Producer`: `modified using iText® Core 7.2.1 (AGPL version)` i zmienia `/ModDate` dokumentu. |
| mSzafir | `/Prop_Build`: `Cryptomathic WYSIWYS Service 5.7.0`, `TrustedMode=True`. Wypełnia też `/Location` („Warszawa, Polska”) i `/ContactInfo` (`szafir@kir.pl`). |
| Cencert | `/Filter` = `Adobe.PPKMS` (pozostali: `Adobe.PPKLite`), nazwa pola w stylu `Signature_1_Mon Nov 30 23:23:37 2026`, czas `/M` zapisany z literą `Z` (UTC; SIGILLUM i podpis zaufany też podają UTC, ale jako `+00'00'`). Nie zmienia drugiego elementu `/ID` w trailerze. |
| Pozostali | Brak jawnych śladów biblioteki. |

## 3. Podpis kryptograficzny (CMS)

| | Algorytm podpisu | Atrybuty podpisane | Certyfikaty w CMS |
|---|---|---|---|
| Cencert | ECDSA + SHA-256 | content-type, message-digest, signing-certificate-v2 | 1 |
| SIGILLUM | RSA PKCS#1 v1.5 + SHA-384 | content-type, message-digest, signing-certificate-v2 | 1 |
| SimplySign | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2 | 1 |
| mSzafir | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2 | 2 (z CA) |
| doPodpisu | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest | 1 |
| Podpis zaufany | RSA PKCS#1 v1.5 + SHA-256 | content-type, message-digest, signing-certificate-v2, cms-algorithm-protection | 1 |
| Podpis osobisty (mObywatel) | ECDSA + SHA-384 | content-type, **signing-time**, message-digest, signing-certificate-v2, cms-algorithm-protection | 1 |
| Podpis osobisty (eDO App) | ECDSA + SHA-384 | content-type, message-digest, signing-certificate-v2 | 1 |

### Uwaga: podpis zaufany i ścisła weryfikacja RSA

Skrót dokumentu w podpisie zaufanym jest poprawny, a po odszyfrowaniu podpisu RSA otrzymujemy prawidłowy skrót
atrybutów. Jednak struktura `DigestInfo` w podpisie PKCS#1 v1.5 **nie zawiera parametru `NULL`** w identyfikatorze
algorytmu SHA-256 (`30 2f 30 0b 06 09 …` zamiast `30 31 30 0d 06 09 … 05 00`, którego dla EMSA-PKCS1-v1_5 wymaga RFC 8017).
Ścisłe implementacje (OpenSSL przez bibliotekę `cryptography`, pyHanko) odrzucają taki podpis jako niepoprawny.
EU DSS 6.5.1 i Adobe Acrobat Reader akceptują ten podpis – patrz [validation-results.md](validation-results.md). Ta sama cecha występuje w podpisach XAdES – patrz [punkt 10](#10-podpis-zaufany-w-formacie-xades).

## 4. Certyfikat podpisującego

| | Wystawca (CA) | Ważność | Polityki certyfikacji | QCStatements |
|---|---|---|---|---|
| Cencert | CenCert QTSP CA (Enigma) | 15 min | `1.3.6.1.4.1.10214.99.1.1.1.4` | pkixQCSyntax-v2, QcCompliance, QcSSCD, QcType=esign, QcPDS (en) |
| SIGILLUM | CUZ Sigillum - QCA2 (PWPW) | 1 h | `1.2.616.1.113725.0.0.3` | pkixQCSyntax-v2 (semantyka osoby fizycznej), QcCompliance, QcRetentionPeriod=20, QcSSCD, QcType=esign, QcPDS (en, pl) |
| SimplySign | Certum QCA G3 R35 (Asseco) | 24 h | QCP-n-qscd, `1.2.616.1.113527.2.4.1.15.1` | QcCompliance, QcSSCD, QcPDS (en, pl), QcType=esign |
| mSzafir | COPE SZAFIR - Kwalifikowany (KIR) | 24 h | QCP-n-qscd, `1.2.616.1.113571.1.5` | QcCompliance, **QcLimitValue = 10 000 PLN**, QcSSCD, QcPDS (pl), QcType=esign |
| doPodpisu | Centrum Kwalifikowane EuroCert | 24 h | `1.2.616.1.113791.1.2.2`, QCP-n-qscd, `0.4.0.19431.1.1.3` | QcCompliance, QcSSCD, QcType=esign |
| Podpis zaufany | Centrum Kwalifikowane EuroCert | 3 lata | `1.2.616.1.113791.1.2.3`, QCP-l | tylko QcCompliance |
| Podpis osobisty | pl.ID Authorization CA (MSWiA) | ok. 10 lat | `1.2.616.1.101.5.2.1.1.1.2` | brak |

Co z tego wynika:

- **Wszystkie pięć certyfikatów QES** deklaruje, że jest kwalifikowany (`QcCompliance`), że klucz leży w kwalifikowanym urządzeniu (`QcSSCD`) i że służy do podpisu (`QcType=esign`).
- **Certyfikaty krótkoterminowe, wystawiane tuż przed podpisem.** U każdego dostawcy QES certyfikat został wystawiony tuż przed złożeniem podpisu: od 0 s (Cencert – początek ważności i znacznik czasu w tej samej sekundzie) do 56 s (mSzafir) przed znacznikiem czasu, a jego ważność wynosi od 15 minut do 24 godzin. Jest to zgodne z modelem „certyfikat na jedną sesję podpisu”, ale go nie dowodzi: certyfikat ważny 24 h mógłby w zasadzie posłużyć do kilku podpisów. W [drugiej rundzie testów](second-round.md) (20.12.2026) każdy z pięciu dostawców użył innego klucza publicznego niż 30.11, więc żaden nie trzyma stałego klucza przypisanego do osoby; razem z regulaminami (certyfikat jednorazowy w darmowym trybie) wskazuje to na nowy klucz przy każdym podpisie. Odstęp między wystawieniem certyfikatu a znacznikiem czasu wyniósł wtedy od 1 s (Cencert) do 102 s (mSzafir).
- **SIGILLUM** jako jedyny dodaje rozszerzenie `valassured-ST-certs` (ETSI EN 319 412-1), które oznacza certyfikat krótkoterminowy: jest ważny krócej, niż trwa obsługa unieważnienia, więc strona ufająca może zdecydować, że nie sprawdza jego statusu. Mimo to SIGILLUM dołącza odpowiedzi OCSP.
- **mSzafir** jako jedyny wpisuje limit wartości transakcji (`QcLimitValue`, zakodowany jako 1 × 10⁴ PLN).
- **Cencert i SIGILLUM** nie wpisują identyfikatora polityki ETSI (`QCP-n-qscd`), tylko własne OID-y polityk.
- **Certyfikat SIGILLUM** nie zawiera w podmiocie atrybutu kraju (`C`), pozostałe zawierają `C=PL`.
- **Wszystkie certyfikaty osobiste** (QES i podpis osobisty) zawierają w polu `serialNumber` identyfikator `PNOPL-<PESEL>` oraz imię i nazwisko. Patrz [methodology.md](methodology.md#prywatność).
- **Podpis zaufany** nie jest podpisem osoby: podpis kryptograficzny składa Ministerstwo Cyfryzacji certyfikatem „Minister do spraw informatyzacji - pieczęć podpisu zaufanego” (polityka QCP-l, czyli certyfikat kwalifikowany dla osoby prawnej, bez `QcSSCD`). Dane osoby (imię, nazwisko, PESEL i login ePUAP opisany jako „PZ ID”) są zapisane tekstem w polu `/Reason` słownika podpisu, a imię i nazwisko także w polu `/Name`.
- **Podpis osobisty** w mObywatelu i w eDO App używa tego samego klucza z dowodu osobistego (identyczny klucz publiczny w obu plikach). Certyfikat nie ma QCStatements, więc nie jest certyfikatem kwalifikowanym.

## 5. Znaczniki czasu

| | TSA | Wystawca certyfikatu TSA | Klucz TSA | Polityka TSA (OID) |
|---|---|---|---|---|
| Cencert | CenCert QTSP TSA ECC | Narodowe Centrum Certyfikacji | EC P-256 | `2.5.29.32.0` (anyPolicy) |
| SIGILLUM | CUZ Sigillum - QTSU1 (podpis), QTSU2 (DocTS) | CUZ Sigillum - QTSA3 | RSA 3072 | `1.2.616.1.113725.0.0.5` |
| SimplySign | Certum QTSA G3 R35 | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113527.2.4.1.14` |
| mSzafir | SZAFIR TSA | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113571.1.3` |
| doPodpisu | EuroCert QTSA RSA 2024 | Narodowe Centrum Certyfikacji | RSA 4096 | `1.2.616.1.113791.1.2.9` |

Każdy dostawca QES używa własnego TSA. Wszystkie znaczniki liczą skrót SHA-256. doPodpisu podaje czas z dokładnością do milisekund.
Narodowe Centrum Certyfikacji (NCCert) to polski główny urząd certyfikacji prowadzony przez Narodowy Bank Polski.

## 6. Długoterminowa walidacja (LTV)

| | Certyfikaty w DSS | OCSP | CRL | DocTS |
|---|---|---|---|---|
| Cencert | 6 (8,5 kB; m.in. dwa certyfikaty CenCert QTSP CA – z 2017 i 2023 r. – oraz dwukrotnie certyfikat TSA) | 2 (2,9 kB) – ta sama odpowiedź dla certyfikatu podpisującego zapisana dwukrotnie, status `good` | – | – |
| SIGILLUM | 7 (11,6 kB; cały łańcuch z NCCert) | 2 (7,6 kB), status `good` | – | ✓ |
| SimplySign | 2 (3,6 kB; podpisujący i TSA) | – | 1 (**79,6 kB**, 1 636 unieważnionych certyfikatów) | ✓ |
| mSzafir | – | – | – | – |
| doPodpisu | – | – | – | – |

Dane walidacyjne zapisane w pliku pozwalają sprawdzić podpis po latach, nawet gdy serwery OCSP/CRL przestaną działać – o ile są kompletne i dotyczą właściwego certyfikatu.
SimplySign wybiera pełną listę CRL zamiast odpowiedzi OCSP, co odpowiada za większość przyrostu pliku. Ta lista została jednak wydana przed wystawieniem certyfikatu podpisującego, więc nie potwierdza jego statusu (patrz przypis ¹).
mSzafir i doPodpisu nie zapisują danych walidacyjnych – program do PDF musi je pobrać z sieci.

## 7. Wygląd podpisu (sygnaturka)

| | Grafika | Font | Uwagi |
|---|---|---|---|
| Cencert | JPEG 960×237, 63,5 kB | – | „I sign with Cencert” + dane podpisu |
| SIGILLUM | PNG 800×511 (7,9 kB) + maska 9,1 kB | **pełny Open Sans Regular, bez okrojenia** (130 832 B, 78 kB po kompresji) | największy przyrost pliku |
| SimplySign | brak (tylko tekst) | Arial, okrojony (12,5 kB po kompresji) | tylko w narożniku strony |
| mSzafir | JPEG 720×312, **88,7 kB** | – | grafika z tekstem jako obraz |
| doPodpisu | PNG 908×257 (5,9 kB) + maska | Open Sans, okrojony (9,2 kB po kompresji) | najmniejszy przyrost wśród QES |
| Podpis zaufany | PNG 570×297 (19,2 kB) + maska | Helvetica (nieosadzona) | domyślnie prawy górny róg, nachodzi na nagłówek; miejsce można zmienić w podglądzie (według gov.pl i sprawdzone przez autora testu) |
| Podpis osobisty (mObywatel) | ikona 96×96 | Roboto, okrojony | stałe miejsce w prawym górnym rogu, nachodzi na nagłówek |
| Podpis osobisty (eDO App) | PNG 380×380 (14,4 kB) + maska 13,8 kB | – | |

Położenie sygnaturek: [images/signature-positions-pl.png](../../images/signature-positions-pl.png).

## 8. Porównanie z artykułem Informatyka Zakładowego

Artykuł [„Jak darmowe podpisy kwalifikowane wyglądają w 2026 roku”](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
opisuje testy z 10.10.2026. Autor podpisywał inny plik (PDF 1.7 z obrazem JPG, 100 006 B), więc przyrosty są porównywalne tylko orientacyjnie. Nasze wyniki z 30.11.2026:

| | Artykuł (10.10.2026) | Ten test (30.11.2026) |
|---|---|---|
| Cencert | brak sygnaturki, +27 412 B | **jest sygnaturka graficzna**, +95 292 B |
| SIGILLUM | pełny font Open Sans, +185 744 B | to samo, +185 746 B |
| SimplySign | sygnaturka tekstowa, CRL 69 878 B, +119 753 B | to samo, CRL 79 580 B, +134 295 B |
| mSzafir | JPEG 720×312 (84 570 B), +138 710 B | JPEG 720×312 (88 659 B), +142 892 B |
| doPodpisu | +36 073 B | +36 275 B |

Wzrost pliku SimplySign wynika głównie z rosnącej listy CRL – obserwacja autora artykułu się potwierdza.
Cencert w międzyczasie dodał sygnaturkę graficzną.

## 9. Skróty SHA-256 podpisanych plików

Same pliki nie są publikowane (zawierają dane osobowe), ale ich skróty pozwalają potwierdzić, które pliki przeanalizowano.

| Plik | SHA-256 |
|---|---|
| Cencert | `4f123ef15b8d5382b04b0d08dba054df8ea74f0cca68d97ee10f1cf0235c98c1` |
| SIGILLUM | `9c1d79c9abb03356cca853399bebeb045294337861ddd699a3d0545437fc275a` |
| SimplySign | `c0e8e57b54bf397c5f77eea281fbb0bad565494ff1054dae2fccb17b52b64f3f` |
| mSzafir | `b7d7a25fb392584a4933f0888d90363fad380c8bc1f15b82a519e756cf23600b` |
| doPodpisu | `0face53062294af06f995510055beae381500ba7ae5c29b5506df3d5a8cb1c45` |
| Podpis zaufany (PAdES) | `a4d23b89a25c8b6e4f5267e59c70b1220d1833dd6eb5d6e21b34c8222e86921f` |
| Podpis osobisty (mObywatel) | `61311352a6fcd8493d13a37558d6a13c1b709c56c25dcbc5665ce695a4a3c0f1` |
| Podpis osobisty (eDO App) | `bccb3b569a38241d83b8ee1723e25a4f77d3d45f94199f66787f349e0f839935` |

## 10. Podpis zaufany w formacie XAdES

Na podpis.gov.pl ten sam wzorzec podpisano też jako XAdES otaczający i XAdES otoczony.
Pliki przeanalizowano skryptem [`tools/analyze_xades.py`](../../tools/analyze_xades.py).

| | XAdES otaczający (*enveloping*) | XAdES otoczony (*enveloped*) |
|---|---|---|
| Korzeń pliku | `ds:Signature` | `Dokument` w przestrzeni nazw ePUAP (`…/wzor_lokalny/EPUAP-----/podpisanyPlik/`) |
| Gdzie jest PDF | w `ds:Object`, Base64 | w `Zalacznik/DaneZalacznika`, Base64 (nazwa pliku też w Base64) |
| Co obejmuje referencja | bajty PDF (transformacja `base64`) | cały dokument XML bez elementu `Signature` (XPath Filter 2.0, `subtract`) |
| Właściwości podpisane | SigningTime, **SigningCertificateV2** (skrót SHA-512, IssuerSerialV2), **SignerRoleV2**, DataObjectFormat (`application/pdf`) | SigningTime, **SigningCertificate** (skrót SHA-256), SignaturePolicyImplied, SignerRole |
| Kanonikalizacja / podpis | exc-c14n, RSA-SHA256 | exc-c14n, RSA-SHA256 |
| Znacznik czasu | ✗ | ✗ |
| Rozmiar pliku | 95 710 B | 96 981 B |

Wspólne obserwacje:

- **Ten sam certyfikat co w PAdES** – pieczęć „Minister do spraw informatyzacji - pieczęć podpisu zaufanego” (RSA 2048, wystawca Centrum Kwalifikowane EuroCert).
- **Dane podpisującego są ustrukturyzowane i podpisane.** W XAdES imię, nazwisko, PESEL, numeryczny identyfikator profilu zaufanego i login ePUAP są w elemencie `PodpisZP/DaneZP/DaneZPOsobyFizycznej` wewnątrz `ClaimedRole`, czyli w podpisanych właściwościach (login także w `PodpisZP/DanePodpisu`). W PAdES część tych danych (bez numerycznego identyfikatora profilu) jest tylko tekstem w polu `/Reason`.
- **Ta sama osobliwość RSA co w PAdES:** `DigestInfo` bez parametru `NULL`. Skróty obu referencji i skrót `SignedInfo` się zgadzają, ale ścisła weryfikacja (OpenSSL) odrzuca podpis. Skoro występuje we wszystkich trzech formatach, jest to cecha usługi podpisującej, a nie pojedynczego pliku.
- **Plik PDF w środku jest identyczny z wzorcem** (SHA-256 zgodny), ale zakodowany w Base64, więc plik XAdES jest o ok. 43–45% większy od samego PDF.
- **Oba warianty są bez znacznika czasu, ale tylko otaczający ma strukturę XAdES-B-B** z normy ETSI EN 319 132-1 (`SigningCertificateV2`, `SignerRoleV2`, `DataObjectFormat` z typem MIME). Wariant otoczony używa starszych elementów `SigningCertificate` i `SignerRole` z XAdES 1.3.2 (ETSI TS 101 903), których EN 319 132-1 na poziomie B-B nie dopuszcza, i nie ma `DataObjectFormat` – to podpis wg starszej specyfikacji, poza profilem baseline. EU DSS klasyfikuje go jako XAdES-EPES (zawiera `SignaturePolicyIdentifier`), patrz [validation-results.md](validation-results.md). Oba warianty powstają więc w różnych generatorach albo konfiguracjach.

| Plik | SHA-256 |
|---|---|
| XAdES otaczający | `105b8fd42aa589091a3ad6269ebbc238348a13cb4564849a9658715f497dc8f2` |
| XAdES otoczony | `6b43356778fa4a7b4b0b5d40af6bc6c73acbafb0f16a831f3d870e6e50e50266` |
