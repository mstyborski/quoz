# 4. Głosowanie i opinie

Tryb do zbierania głosów i opinii, bez punktów i rankingu. Uczestnik wchodzi pod adres `v2/?glosowanie` (kod QR na ekranie dla sali). Stan głosowań jest niezależny od quizu, więc oba można prowadzić na zmianę.

## Tematy

Temat jest jednego z trzech rodzajów.

**Głosowanie** jest tajne. Uczestnik wybiera jedną z opcji (do sześciu), a ekran pokazuje tylko rozkład głosów.

**Głosowanie jawne** wymaga podania imienia i nazwiska. Ekran pokazuje osoby przy każdej opcji, a arkusz zapisuje protokół. Aplikacja nie sprawdza tożsamości głosującego, dlatego głosowanie jawne nadaje się do zebrań, na których wszyscy się widzą.

**Opinia** zbiera krótkie wypowiedzi, które ekran układa w chmurę. Prowadzący może ukryć niestosowną opinię.

Tematy łączy się w **zestawy** (kolumna Zestaw). Ustawienie „Zestaw głosowań i opinii” wybiera zestaw na dane zajęcia; „Wszystkie” bierze wszystkie aktywne tematy. Tematy redaguje się w zakładce „Głosowania i opinie” w panelu, także z pliku XLSX albo CSV (kolumny karty Ankiety, A–J).

## Prowadzenie

Sesję prowadzi się z zakładki ▶ Prowadzenie: strona startowa z kodem QR, potem kolejne tematy, na końcu podsumowanie. Ekran dla sali pokazuje wynik bieżącego tematu na żywo.

## Bilet wyjścia

Przycisk „+ Bilet wyjścia” dodaje gotowy zestaw na koniec zajęć i od razu go wybiera:

| Temat | Rodzaj | Opcje |
| --- | --- | --- |
| Jak pewnie czujesz się z dzisiejszym materiałem? | głosowanie | 1 (zupełnie niejasne) – 5 (wszystko jasne) |
| Tempo zajęć | głosowanie | za wolne, w sam raz, za szybkie |
| Co było dziś najmniej jasne? | opinia | dowolny tekst |

Treść tematów jest stała, więc Historia porównuje bilety z kolejnych zajęć. **Średnia pewności** to średnia z ocen 1–5; rozkład pokazuje, czy niepewność dotyczy całej grupy, czy kilku osób.

## Historia

`v2/#historia` (PIN panelu) zbiera wszystkie sesje głosowań: rozkłady, opinie, porównanie sesji z trendem tych samych tematów (także średniej skali). Sesjom można nadać nazwy, np. „RR2 – wykład 7”. Historię można przeszukiwać i eksportować do XLSX albo do nowego arkusza Google z wykresami. W arkuszu quizu jest karta Historia głosowań.
