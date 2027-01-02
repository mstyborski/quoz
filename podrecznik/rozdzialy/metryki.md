# 13. Metryki w jednym miejscu

Zestawienie wszystkich liczb, które pokazują panele. Szczegóły i przykłady są w rozdziałach modułów.

## Quiz, Głosowanie i opinie

| Metryka | Definicja |
| --- | --- |
| punkty za pytanie | $\operatorname{round}(f\cdot(500+500s))$, $s=\max(0,1-t/T)$; $f=1$, a w pytaniu liczbowym $f=1-e/(2\delta)$ |
| bonus za serię | +100 za drugą poprawną odpowiedź z rzędu, +200 za trzecią…, najwyżej +500 |
| wynik drużyny | średnia albo suma punktów członków (ustawienie) |
| odsetek dobrych (pytanie, gra) | poprawne odpowiedzi / wszystkie odpowiedzi |
| częsty błąd | najczęstsza zła odpowiedź, gdy wybrało ją ≥ 25% odpowiadających i ≥ 2 osoby |
| średni czas | średni czas odpowiedzi na pytanie, w sekundach |
| wynik w Wyzwaniu | najlepsza próba albo pierwsza próba (ustawienie) |
| odsetek graczy z niższym wynikiem | pokazywany uczestnikowi po Wyzwaniu |
| średnia pewności (bilet wyjścia) | średnia z ocen 1–5 |
| wejścia i urządzenia (Ruch) | wejście = wczytanie strony; urządzenie = raz dziennie na stronie |

## Q Impo, Q Pytania

| Metryka | Definicja |
| --- | --- |
| punkty w Impo | odkryty impostor albo chybione zgadywanie: +1 dla znających hasło; nieodkryty, remis albo trafione zgadywanie: +2 dla impostorów |
| głosy na pytanie | liczba urządzeń, które zagłosowały „▲” |
| podobieństwo pytań | ≥ 2 wspólne słowa (≥ 4 litery) i ≥ połowa słów krótszego pytania |
| autorzy (Podsumowanie) | liczba różnych urządzeń, które zadały pytanie |

## Źródła wejść

| Metryka | Jak liczona |
|---|---|
| etapy według źródła | dzienne sumy zdarzeń z dopiskiem `?z=` w adresie, bez rozpoznawania osób; definicje w rozdziale „Gra dla bliskich” |

## Q Regaty

| Metryka | Definicja |
| --- | --- |
| dni do startu | pełne dni od dziś do pierwszego dnia najbliższych regat |
| starty, zwycięstwa, razy na podium | zakończone starty rodzaju „Puchar Polski” i „Mistrzostwa Polski”; podium to miejsca 1–3 |
| słupek na wykresie | (liczba załóg − miejsce + 1) / liczba załóg; pełna wysokość to zwycięstwo; bez startów, w których brakuje wyniku lub liczby załóg |
| liczba startów osoby | starty, w których osoba była sternikiem albo w załodze, wszystkie rodzaje regat |

## Q Impreza

| Metryka | Definicja |
| --- | --- |
| potwierdzone osoby | suma liczby osób w odpowiedziach „Będę” |
| obsada zadania | zapisani / limit (limit 0 = bez limitu) |
| pytania gości | goście z pytaniem / wszyscy goście |
| ciekawostki „Kto to?” | wpisy gości „Będę”/„Może”; do eksportu rundy co najmniej 4 różne imiona |

## Q Test

| Metryka | Definicja |
| --- | --- |
| punkty pozycji A–D | pełne albo 0 |
| punkty pozycji liczbowej | punkty pozycji / liczba pól, za każde pole z błędem ≤ tolerancja |
| czas testu | suma czasów pozycji albo liczba minut z ustawienia |
| wyjścia ze strony | liczba i łączny czas opuszczenia strony w trakcie testu |
| analiza pytań | odsetek osób z punktami w pozycji i średnia punktów z zakończonych prób |
| „W czym pomóc” (tryb ćwiczeń) | umiejętności (kolumna Źródło) rozwiązane w całości w < 70% zestawów osoby |

## Q Matura

| Metryka | Definicja |
| --- | --- |
| trudność zadania | $b=\ln\frac{1-\pi}{\pi}$, $\pi$ = łatwość CKE (albo szacowana) w przedziale [0,03; 0,97] |
| umiejętność θ i SE | filtr Wienera: model Rascha, $q=0{,}0035$ logitu² na dzień, osobno PP i PR |
| prognoza | $E(\hat\theta)$: oczekiwany odsetek punktów na majowych arkuszach referencyjnych |
| zakres 80% | $E(\hat\theta\pm1{,}2816\,SE)$ |
| szansa zdania (tylko prowadzący) | $\Phi((\hat\theta-\theta_{30})/SE)$ |
| wagi prób | arkusz 1; wybór 0,5; po opowieści i przykład z luką 0,25; ponowna próba ×0,5; podpowiedzi ×max(0,4; 1−0,3h) |
| krzywa kalibracji | średni wynik przy „zgaduję” (0,25), „raczej tak” (0,60), „na pewno” (0,90) |
| miara Briera | $\frac1n\sum(\hat p_i-y_i)^2$ |
| indeks pewności | $\bar{\hat p}-\bar y$ |
| stan wymagania | opanowane: ≥ 70% punktów, samodzielnie w 3 różnych dniach z 2 zadań; utrwalone: potwierdzone ≥ 7 dni później |
| strefa najbliższego rozwoju | mnożnik wagi $0{,}5+\exp(-((P-0{,}7)/0{,}2)^2)$ |
| normy czasu | zamknięte 120 s, krótka odpowiedź 150 s, uzupełnianie 60 s + 90 s/pkt, otwarte 240 s/pkt |
| trudność z zadaniem (Statystyki) | uczeń, który przy pierwszej próbie w okresie nie zdobył kompletu punktów, użył podpowiedzi, pominął zadanie albo zgłosił wątpliwość; zadanie razem z bliźniakami |
| wynik w dziale i umiejętności (Statystyki) | punkty / maksimum z pierwszych prób w okresie; punkt odniesienia: łatwość CKE albo szacowana tych samych zadań, ważona punktami |
| typowy czas (Statystyki) | mediana |
| wejście (Q Matura) | otwarcie aplikacji po ≥ 30 minutach przerwy |
| seria do końca | uczeń przeszedł przez wszystkie zadania serii; seria porzucona = aplikacja zamknięta w trakcie |
| czytanie rozwiązania | czas z rozwiązaniem otwartym na ekranie, od 3 s do 30 min |
| powtórki | po błędzie 2, 5, 12 dni; podtrzymujące co 15% dni do matury (3–21 dni) |

## Q Koło

| Metryka | Definicja |
| --- | --- |
| sposób rozwiązania | samodzielnie / ze wskazówkami / po rozwiązaniu; „w domu”, gdy innego dnia niż spotkanie |
| obecność | otwarta aplikacja, działanie przy zadaniu albo wynik testu w czasie spotkania (± 30 min); ręczna poprawka ma pierwszeństwo |
| wejście (Ruch) | otwarcie aplikacji albo powrót po ≥ 15 minutach |

Metryki Q Fiszek opisuje rozdział 8.
