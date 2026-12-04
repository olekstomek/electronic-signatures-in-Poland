# Metodologia, ograniczenia i prywatność

🇵🇱 **Polski** | 🇬🇧 [English](en/methodology.md)

## Przebieg testu

1. Wygenerowano wzorcowy dokument `dokument-testowy/qes_test_document.pdf` skryptem
   [`generuj_dokument_testowy.py`](../dokument-testowy/generuj_dokument_testowy.py) (ReportLab 5.0.1, fonty DejaVu).
   Skrypt daje plik identyczny co do bajtu (SHA-256 `b4e505fa323195060e2933df3ed719289d144c7a4a88285036c9f7a9feb8098c`).
2. Osobną kopię wzorca podpisano 30.11.2026:
   - u każdego z pięciu dostawców QES przez stronę podpis.mobywatel.gov.pl (z potwierdzeniem w aplikacji mObywatel i e-dowodem przez NFC),
   - podpisem osobistym w aplikacji mObywatel („Podpisz dokument”) i w aplikacji eDO App,
   - podpisem zaufanym na podpis.gov.pl w trzech formatach: PAdES, XAdES otaczający i XAdES otoczony.
3. Pliki PDF przeanalizowano skryptem [`narzedzia/analiza_podpisow.py`](../narzedzia/analiza_podpisow.py), a pliki XAdES skryptem [`narzedzia/analiza_xades.py`](../narzedzia/analiza_xades.py).

## Jak ocenić poziom PAdES

| Poziom | Warunek | Analogia |
|---|---|---|
| B-B | `SubFilter` = `ETSI.CAdES.detached`, atrybut `signing-certificate-v2` (lub v1), brak atrybutu `signing-time` (czas w `/M`), bez znacznika czasu | paragon bez daty |
| B-T | + znacznik czasu podpisu | paragon z pieczątką z datą |
| B-LT | + dane walidacyjne (certyfikaty, OCSP/CRL) w słowniku DSS | paragon z kopią regulaminu sklepu z tego dnia |
| B-LTA | + znacznik czasu dokumentu (DocTS) obejmujący DSS | całość zszyta i opieczętowana na lata |

Poziomy w raporcie to ocena na podstawie struktury pliku, a nie wynik certyfikowanego walidatora.

## Ograniczenia

- **Brak walidacji online.** Nie sprawdzano statusu certyfikatów w OCSP/CRL ani łańcucha zaufania do unijnych list zaufania (TSL). Sprawdzono tylko integralność (zgodność skrótu) i poprawność matematyczną podpisu.
- **Jeden podpis na dostawcę.** Nie da się stwierdzić, czy klucz jest generowany przy każdym podpisie, czy tylko certyfikat.
- **Jeden moment w czasie.** Dostawcy zmieniają swoje usługi (np. Cencert dodał sygnaturkę między październikiem a listopadem 2026).
- Funkcje opisane w artykule Informatyka Zakładowego (np. wysyłka e-mailem) nie były osobno weryfikowane.

Do pełnej walidacji można użyć demonstracyjnego walidatora Komisji Europejskiej (EU DSS) lub Adobe Acrobat Reader.

## Prywatność

**Podpisane pliki nie są publikowane w tym repozytorium.** Każdy z nich zawiera dane osobowe podpisującego:

- certyfikaty QES i podpisu osobistego mają w podmiocie imię, nazwisko i `serialNumber = PNOPL-<PESEL>`,
- podpis zaufany zapisuje imię, nazwisko, PESEL i login ePUAP tekstem w polu `/Reason` (PAdES) albo w elemencie `PodpisZP` (XAdES, dodatkowo z numerycznym identyfikatorem profilu zaufanego),
- pole `/Name` słownika podpisu zawiera imię i nazwisko (podpis zaufany, SimplySign, podpis osobisty w mObywatelu),
- sygnaturki graficzne pokazują imię i nazwisko.

Tych danych nie da się usunąć bez unieważnienia podpisu, bo są objęte podpisem albo są częścią certyfikatu.
Jeśli chcesz powtórzyć test i podzielić się wynikami, publikuj wynik narzędzia (maskuje dane osobowe), a nie podpisane pliki.

Narzędzie do PDF maskuje: imię, nazwisko, PESEL, numer seryjny certyfikatu, odcisk klucza osobistego i treść `/Reason`. Narzędzie do XAdES wypisuje tylko nazwy elementów, bez ich wartości.
