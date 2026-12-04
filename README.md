# Podpisy elektroniczne w Polsce – porównanie techniczne

🇵🇱 **Polski** | 🇬🇧 [English](README.en.md)

Hobbystyczne porównanie bezpłatnych podpisów elektronicznych dostępnych dla obywatela w Polsce:

- **podpisu kwalifikowanego w mObywatelu** u pięciu dostawców: Cencert (Enigma), SIGILLUM (PWPW), SimplySign (Asseco Data Systems), mSzafir (KIR) i doPodpisu (EuroCert),
- **podpisu osobistego** z e-dowodu (aplikacje mObywatel i eDO App),
- **podpisu zaufanego** (podpis.gov.pl) w formatach PAdES, XAdES otaczający i XAdES otoczony.

Ten sam wzorcowy plik PDF podpisano każdym sposobem, a następnie przeanalizowano strukturę podpisów:
format PAdES, kryptografię, certyfikaty, znaczniki czasu, dane do długoterminowej walidacji i wygląd sygnaturek.

## Najważniejsze wnioski

1. **Wszyscy dostawcy QES wystawiają certyfikat krótkoterminowy tuż przed podpisem** (najwyżej minutę wcześniej) – ważny 15 minut (Cencert), 1 godzinę (SIGILLUM) albo 24 godziny (SimplySign, mSzafir, doPodpisu).
2. **Poziom PAdES jest różny:** SIGILLUM i SimplySign osiągają B-LTA (gotowe do weryfikacji po latach; SimplySign bez certyfikatu CA w pliku), Cencert B-LT, mSzafir B-T, a doPodpisu używa starszego formatu `adbe.pkcs7.detached`, poza profilem PAdES baseline.
3. **U dostawców QES rozmiar pliku rośnie od +36 kB (doPodpisu) do +186 kB (SIGILLUM).** Przyczyną są osadzone grafiki, nieokrojony font (SIGILLUM) albo pełna lista CRL (SimplySign).
4. **Podpis zaufany to pieczęć Ministerstwa Cyfryzacji**, a nie podpis osoby. Dane podpisującego (z PESEL i loginem ePUAP) są zapisane tekstem w polu `/Reason` (PAdES) albo w podpisanym elemencie `PodpisZP` (XAdES). We wszystkich trzech formatach podpis nie przechodzi ścisłej weryfikacji RSA w OpenSSL (brak parametru `NULL` w `DigestInfo`), choć skróty się zgadzają.
5. **Podpis osobisty** w mObywatelu i eDO App używa tego samego klucza z chipu dowodu (ECDSA P-384), bez znacznika czasu. Wersja z mObywatela dodaje atrybut `signing-time`, którego profil PAdES baseline nie dopuszcza, więc formalnie wypada poza ten profil.

![Położenie sygnaturek](grafiki/polozenie-podpisow.png)

## Zawartość

| Ścieżka | Opis |
|---|---|
| [docs/rodzaje-podpisow.md](docs/rodzaje-podpisow.md) | Czym różnią się podpis kwalifikowany, osobisty i zaufany |
| [docs/porownanie-techniczne.md](docs/porownanie-techniczne.md) | Szczegółowe wyniki analizy technicznej |
| [docs/porownanie-funkcjonalne.md](docs/porownanie-funkcjonalne.md) | Porównanie z perspektywy użytkownika |
| [docs/metodologia.md](docs/metodologia.md) | Przebieg testu, ograniczenia i kwestie prywatności |
| [dokument-testowy/](dokument-testowy/) | Wzorcowy PDF, skrypt, który go generuje, i suma SHA-256 |
| [narzedzia/analiza_podpisow.py](narzedzia/analiza_podpisow.py) | Skrypt do analizy podpisów w PDF (maskuje dane osobowe) |
| [narzedzia/analiza_xades.py](narzedzia/analiza_xades.py) | Skrypt do analizy podpisów XAdES (nie wypisuje danych osobowych) |

## Dlaczego nie ma tu podpisanych plików?

Każdy podpisany plik zawiera imię, nazwisko i **PESEL** podpisującego (w certyfikacie albo w treści podpisu).
Tych danych nie da się usunąć bez unieważnienia podpisu, dlatego repozytorium zawiera tylko wzorzec,
wyniki analizy i skróty SHA-256 podpisanych plików. Szczegóły: [docs/metodologia.md](docs/metodologia.md#prywatność).

## Jak powtórzyć test

```bash
pip install -r narzedzia/requirements.txt

# 1. wygeneruj wzorzec (lub użyj gotowego pliku z katalogu dokument-testowy)
(cd dokument-testowy && python3 generuj_dokument_testowy.py && sha256sum -c SHA256SUMS)

# 2. podpisz osobne kopie wzorca, zapisz je np. w katalogu podpisane/ (ignorowanym przez git)

# 3. przeanalizuj
python3 narzedzia/analiza_podpisow.py dokument-testowy/qes_test_document.pdf podpisane/*.pdf > wynik.json
python3 narzedzia/analiza_xades.py dokument-testowy/qes_test_document.pdf podpisane/*.xml > wynik-xades.json
```

Skrypt generujący wzorzec korzysta z fontów DejaVu z `/usr/share/fonts/truetype/dejavu/` (pakiet `fonts-dejavu-core`).
Inna wersja ReportLab lub fontów może dać plik o innym skrócie – wtedy użyj gotowego pliku z repozytorium.

## Źródła

- [Jak darmowe podpisy kwalifikowane wyglądają w 2026 roku – Informatyk Zakładowy](https://informatykzakladowy.pl/jak-darmowe-podpisy-kwalifikowane-wygladaja-w-2026-roku/)
- [Podpis kwalifikowany – mObywatel](https://info.mobywatel.gov.pl/uslugi/podpis-kwalifikowany)
- [Podpisz dokument elektronicznie – gov.pl](https://www.gov.pl/gov/podpisz-dokument-elektronicznie---wykorzystaj-podpis-zaufany)
- [ETSI EN 319 142-1 – PAdES baseline](https://developer.adobe.com/document-services/docs/assets/70fef5ab21077e8ef86384a148080a0d/ETSI_EN_319_142-1.pdf)
- ETSI EN 319 412-1/-2/-5 – profile certyfikatów i QCStatements
- ETSI EN 319 411-2 – polityki certyfikatów kwalifikowanych (QCP-n-qscd, QCP-l)
- ETSI EN 319 132-1 – XAdES baseline

Pozostałe źródła są podane w poszczególnych dokumentach.

## Licencja

[MIT](LICENSE)
