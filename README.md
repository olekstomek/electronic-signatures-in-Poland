# Podpisy elektroniczne w Polsce – porównanie techniczne

🇵🇱 **Polski** | 🇬🇧 [English](README.en.md)

Hobbystyczne porównanie bezpłatnych podpisów elektronicznych dostępnych dla obywatela w Polsce:

- **podpisu kwalifikowanego w mObywatelu** u pięciu dostawców: Cencert (Enigma), SIGILLUM (PWPW), SimplySign (Asseco Data Systems), mSzafir (KIR) i doPodpisu (EuroCert),
- **podpisu osobistego** z e-dowodu (aplikacje mObywatel i eDO App),
- **podpisu zaufanego** (podpis.gov.pl) w formatach PAdES, XAdES otaczający i XAdES otoczony.

Skróty i pojęcia (np. PAdES, B-LTA, CRL, PESEL) wyjaśnia [słownik](docs/pl/glossary.md).

Ten sam wzorcowy plik PDF podpisano każdym sposobem, a następnie przeanalizowano strukturę podpisów:
format PAdES, kryptografię, certyfikaty, znaczniki czasu, dane do długoterminowej walidacji i wygląd sygnaturek.

## Najważniejsze wnioski

1. **Wszyscy dostawcy QES wystawiają certyfikat krótkoterminowy tuż przed podpisem** (od 0 s do ok. 2 minut wcześniej) – ważny 15 minut (Cencert), 1 godzinę (SIGILLUM) albo 24 godziny (SimplySign, mSzafir, doPodpisu). [Druga runda testów](docs/pl/second-round.md) (20.12.2026) pokazała, że **każdy dostawca użył nowego klucza**: nikt nie trzyma stałego klucza przypisanego do osoby.
2. **Poziom PAdES jest różny:** SIGILLUM i SimplySign mają strukturę B-LTA, ale komplet danych do weryfikacji po latach zawiera tylko SIGILLUM (w SimplySign brakuje certyfikatu CA, a osadzona lista CRL pochodzi sprzed wystawienia certyfikatu, więc EU DSS jej nie uznał), Cencert B-LT, mSzafir B-T, a doPodpisu używa starszego formatu `adbe.pkcs7.detached`, poza profilem PAdES baseline.
3. **U dostawców QES rozmiar pliku rośnie od +36 kB (doPodpisu) do +186 kB (SIGILLUM).** Przyczyną są osadzone grafiki, nieokrojony font (SIGILLUM) albo pełna lista CRL (SimplySign).
4. **Podpis zaufany to pieczęć Ministerstwa Cyfryzacji**, a nie podpis osoby. Dane podpisującego (z PESEL i loginem ePUAP) są zapisane tekstem w polu `/Reason` (PAdES) albo w podpisanym elemencie `PodpisZP` (XAdES). We wszystkich trzech formatach podpis nie przechodzi ścisłej weryfikacji RSA w OpenSSL (brak parametru `NULL` w `DigestInfo`), choć skróty się zgadzają.
5. **Podpis osobisty** w mObywatelu i eDO App używa tego samego klucza z chipu dowodu (ECDSA P-384), bez znacznika czasu. Wersja z mObywatela dodaje atrybut `signing-time`, którego profil PAdES baseline nie dopuszcza, więc formalnie wypada poza ten profil.
6. **Walidacja w EU DSS 6.5.1 potwierdziła** wszystkie pięć podpisów kwalifikowanych (QESig) i poziomy PAdES z analizy. Spośród podpisów kwalifikowanych Adobe Acrobat Reader w pełni potwierdził tylko Cencert, a zaraz po podpisaniu także mSzafir (do wygaśnięcia certyfikatu). SIGILLUM, SimplySign i doPodpisu Adobe uznaje za niezaufane nawet przy ważnym certyfikacie – szczegóły w [docs/pl/validation-results.md](docs/pl/validation-results.md) i [docs/pl/second-round.md](docs/pl/second-round.md).

![Położenie sygnaturek](images/signature-positions-pl.png)

## Zawartość

| Ścieżka | Opis |
|---|---|
| [docs/pl/glossary.md](docs/pl/glossary.md) | Słownik skrótów i pojęć (PAdES, B-LTA, CRL, PESEL, mObywatel…) |
| [docs/pl/signature-types.md](docs/pl/signature-types.md) | Czym różnią się podpis kwalifikowany, osobisty i zaufany |
| [docs/pl/technical-comparison.md](docs/pl/technical-comparison.md) | Szczegółowe wyniki analizy technicznej |
| [docs/pl/functional-comparison.md](docs/pl/functional-comparison.md) | Porównanie z perspektywy użytkownika |
| [docs/pl/validation-results.md](docs/pl/validation-results.md) | Wyniki walidacji w EU DSS i Adobe Acrobat Reader |
| [docs/pl/second-round.md](docs/pl/second-round.md) | Druga runda testów (20.12.2026): nowe klucze, walidacja zaraz po podpisaniu, e-maile od dostawców |
| [docs/pl/methodology.md](docs/pl/methodology.md) | Przebieg testu, ograniczenia i kwestie prywatności |
| [test-document/](test-document/) | Wzorcowy PDF, skrypt, który go generuje, i suma SHA-256 |
| [tools/analyze_pdf_signatures.py](tools/analyze_pdf_signatures.py) | Skrypt do analizy podpisów w PDF (maskuje dane osobowe) |
| [tools/analyze_xades.py](tools/analyze_xades.py) | Skrypt do analizy podpisów XAdES (nie wypisuje danych osobowych) |

## Dlaczego nie ma tu podpisanych plików?

Każdy podpisany plik zawiera imię, nazwisko i **PESEL** podpisującego (w certyfikacie albo w treści podpisu).
Tych danych nie da się usunąć bez unieważnienia podpisu, dlatego repozytorium zawiera tylko wzorzec,
wyniki analizy i skróty SHA-256 podpisanych plików. Szczegóły: [docs/pl/methodology.md](docs/pl/methodology.md#prywatność).

## Jak powtórzyć test

```bash
pip install -r tools/requirements.txt

# 1. (opcjonalnie) sprawdź, czy generator odtwarza wzorzec – w katalogu tymczasowym,
#    żeby nie nadpisać pliku z repozytorium; skrót powinien być taki jak w SHA256SUMS
REPO=$PWD; (cd "$(mktemp -d)" && python3 "$REPO/test-document/generate_test_document.py" && sha256sum qes_test_document.pdf)
cat test-document/SHA256SUMS

# 2. podpisz osobne kopie wzorca, zapisz je np. w katalogu signed/ (ignorowanym przez git)

# 3. przeanalizuj
python3 tools/analyze_pdf_signatures.py test-document/qes_test_document.pdf signed/*.pdf > result.json
python3 tools/analyze_xades.py test-document/qes_test_document.pdf signed/*.xml > result-xades.json
```

Skrypt generujący wzorzec korzysta z fontów DejaVu z `/usr/share/fonts/truetype/dejavu/` (pakiet `fonts-dejavu-core`).
Inna wersja ReportLab lub fontów może dać plik o innym skrócie – wtedy użyj gotowego pliku z repozytorium.

## Źródła

- [Jak darmowe podpisy kwalifikowane wyglądają w 2026 roku – Informatyk Zakładowy](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany)
- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany)
- ETSI EN 319 142-1 – PAdES baseline (aktualna wersja V1.2.1, 2024-01); normy ETSI z tej serii są wymienione na [stronie komitetu ETSI ESI](https://portal.etsi.org/esi/esi_activities.asp) i do pobrania bezpłatnie w [wyszukiwarce norm ETSI](https://www.etsi.org/standards-search)
- ETSI EN 319 412-1/-2/-5 – profile certyfikatów i QCStatements
- ETSI EN 319 411-2 – polityki certyfikatów kwalifikowanych (QCP-n-qscd, QCP-l)
- ETSI EN 319 132-1 – XAdES baseline

Pozostałe źródła są podane w poszczególnych dokumentach.

## Licencja

[MIT](LICENSE)
