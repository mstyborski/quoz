# 5. Q Impo

Gra towarzyska dla co najmniej 3 osób. Wszyscy gracze dostają na telefonie to samo tajne hasło, z wyjątkiem impostora albo impostorów. Gracze po kolei opisują hasło jednym słowem tak, żeby impostor się nie domyślił, a na koniec głosują w telefonach, kto nim jest.

## Przebieg

Prowadzący tworzy grę w `impo/#host`. Powstaje kod gry z kodem QR; gracze dołączają z telefonu (`impo/?g=KOD`), podając tylko pseudonim. Prowadzący też może grać, skanując kod. Na rzutnik albo telewizor otwiera się **Ekran dla sali** (`impo/#sala/KOD`): kod QR, lista graczy, zasady i punkty. Ten ekran nigdy nie pokazuje hasła i nie wymaga PIN-u.

Runda: „Rozdaj hasła” → gracze odkrywają kartę dotknięciem i opisują hasło → głosowanie w telefonach (głos można zmienić do odkrycia) → „Odkryj wynik”. Wynik wymienia impostorów, hasło i rozkład głosów. „Odkryj bez głosowania” kończy rundę bez punktów. Zakryta karta ma u wszystkich ten sam wzór z głów. Po odkryciu gracz z hasłem widzi osobę z maską zsuniętą na czoło, a impostor osobę z maską na oczach; układ i barwy obu kart są takie same, żeby z boku trudno było rozpoznać rolę. Gdy impostor dostaje podobne hasło i nie wie o swojej roli, ma zwykłą kartę z hasłem. Na urządzeniu ze skórką Galeria (wybraną w `nowy/`) karty są inne: na zakrytej jest przebrana ryba, na karcie z hasłem ławica, na karcie impostora ta sama ławica z jedną przebraną rybą. Tło i układ obu odkrytych kart są jednakowe, żeby z boku nie było widać roli.

## Ustawienia rundy

**Kategorie**: jedna, kilka albo wszystkie. **Liczba impostorów**: najwyżej $\lfloor (n-1)/2\rfloor$ przy $n$ graczach, czyli zawsze mniej niż połowa. **Czas rundy**: 0–60 minut (0 = bez limitu).

**Wariant** decyduje o tym, co dostaje impostor:

| Wariant | Impostor dostaje | Czy wie, że jest impostorem |
| --- | --- | --- |
| Klasyczny | nic (opcjonalnie kategorię) | tak |
| Z podpowiedzią | podobne słowo jako podpowiedź (opcjonalnie kategorię) | tak |
| Tajniak | podobne hasło jako swoje hasło, zawsze z kategorią | nie |

Podobne słowa pochodzą z bazy haseł. Gdy hasło ich nie ma, impostor dostaje inne hasło z tej samej kategorii.

**Kolejka wypowiedzi**: przy stole (bez aplikacji), aplikacja wskazuje kolejność albo słowa wpisywane w aplikacji (gra online, słowa widzą wszyscy). Liczba kolejek: 1–3.

## Punkty

Punktację można wyłączyć („Liczenie punktów przez całą grę”). Gdy jest włączona:

| Wynik rundy | Punkty |
| --- | --- |
| impostor odkryty (najwięcej głosów, bez remisu) | +1 dla każdego gracza znającego hasło |
| impostor nieodkryty albo remis w głosowaniu | +2 dla każdego impostora |
| impostor odgadł hasło | +2 dla każdego impostora |
| impostor nie odgadł hasła | +1 dla każdego gracza znającego hasło |

Odgadywanie hasła jest możliwe tylko w grze ze słowami wpisywanymi w aplikacji i poza wariantem Tajniak. Impostor ujawnia się wtedy przyciskiem i ma jedną próbę; przy porównaniu nie liczą się wielkość liter, polskie znaki, spacje ani znaki przestankowe.

## Gra na jednym telefonie

`impo/#jeden` (PIN; na pulpicie prowadzącego przycisk „Gra na jednym telefonie”) to gra bez dołączania, gdy przy stole jest jeden telefon. Prowadzący wpisuje imiona w kolejności, w jakiej gracze siedzą, zgodnie z ruchem wskazówek zegara (strzałka przesuwa osobę wyżej), i wybiera wariant, kategorie, liczbę impostorów oraz liczbę kolejek. Po „Rozdaj karty” telefon wędruje z rąk do rąk: ekran pokazuje imię osoby, która ma go teraz wziąć, ta dotyka karty, zapamiętuje hasło albo rolę i przyciskiem „Zakryj i podaj telefon dalej” zasłania ją przed następną osobą. Odświeżenie strony zawsze zakrywa kartę.

Gdy wszyscy znają swoje karty, aplikacja losuje osobę, która zaczyna (każdy z jednakowym prawdopodobieństwem), i wypisuje kolejkę od niej zgodnie z ruchem wskazówek zegara; „Gotowe, następna osoba” przesuwa wskazanie. Impostora gracze wskazują wspólnie przy stole, a „Odkryj impostora” pokazuje go razem z hasłem. „Następna runda” losuje nowe hasło, nowych impostorów i nową osobę zaczynającą.

Hasła pochodzą z bazy haseł; losuje je telefon, który zachowuje kopię bazy i listę ostatnich 150 haseł, żeby się nie powtarzały. Kolejne rundy działają więc także bez internetu. Tryb nie ma głosowania ani punktów, a rundy nie trafiają do karty Historia rund.

## Baza haseł

`impo/#admin` (PIN) to baza haseł w kategoriach: dodawanie pojedynczo albo wielu naraz („jedno hasło w linii, po średniku podobne”), podobne hasła dla impostora, włączanie i wyłączanie haseł i całych kategorii. Arkusz Q Impo co kilka minut pobiera kopię haseł (karta Hasła) i historię rund (karta Historia rund: czas, gra, runda, kategoria, hasło, podobne hasło, impostorzy, gracze).
