# 6. Q Pytania

Pytania z sali w trakcie wykładu, z głosowaniem: najczęściej wybierane trafiają na górę listy. Przydaje się, gdy sala nie zadaje pytań na głos, a prowadzący chce wiedzieć, co sprawia trudność.

## Uczestnik

Wchodzi kodem sesji albo przez kod QR (`pytania/?s=KOD`), bez logowania i pseudonimu. Zadaje pytanie, domyślnie anonimowo; gdy prowadzący włączył podpisy, może dopisać podpis. Wzory pisze między znakami dolara. Głosuje „▲” na pytania innych (na własne nie może) i może głos cofnąć. Własne pytanie może wycofać. Lista ma zakładki Popularne, Najnowsze i Odpowiedziane.

Podczas pisania aplikacja pokazuje do trzech **podobnych pytań** z przyciskiem „▲ Też pytam”, żeby głosy nie rozpraszały się na kilka wersji tego samego. Metoda: z obu pytań bierze słowa co najmniej czteroliterowe bez słów pomocniczych i bez polskich znaków. Pytania są podobne, gdy mają co najmniej 2 wspólne słowa, a wspólne słowa stanowią co najmniej połowę słów krótszego pytania.

## Prowadzący

`pytania/#host` (PIN) to lista sesji i przycisk nowej sesji. W sesji przy każdym pytaniu są trzy działania: **★ Pokaż sali** (wyróżnienie na ekranie i u uczestników), **Odpowiedziane** (pytanie przechodzi do osobnej zakładki; „Odpowiedziane, pokaż następne” od razu wyróżnia kolejne) i **Ukryj** (pytanie znika z list, zostaje w danych).

Przełączniki sesji: **przyjmowanie pytań** (wyłączone: można tylko głosować), **moderacja** (nowe pytania czekają na zatwierdzenie, widzi je tylko autor; „Zatwierdź wszystkie”) i **podpisy**. Domyślne wartości dla nowych sesji ustawia karta Sterowanie arkusza.

**Ekran dla sali** (`pytania/#sala/KOD`, bez PIN-u) pokazuje wyróżnione pytanie, sześć najczęściej wybieranych i mały kod QR. Nigdy nie pokazuje pytań czekających na zatwierdzenie ani ukrytych.

Po zakończeniu sesji **podsumowanie** wymienia pytania bez odpowiedzi według głosów i pozwala przenieść je razem z głosami do nowej sesji, np. na początek następnego wykładu. Zakończoną sesję można otworzyć ponownie albo usunąć. Usunięcie kasuje sesję i wszystkie jej pytania i jest nieodwracalne, więc dane warto wcześniej pobrać.

## Ochrona przed nadużyciami

| Zasada | Wartość |
| --- | --- |
| odstęp między pytaniami jednej osoby | ze Sterowania (0–600 s) |
| pytań z jednego urządzenia w sesji | najwyżej 15 |
| pytań w sesji | najwyżej 250 |
| maksymalna długość pytania | ze Sterowania |
| identyczne pytanie | odrzucone z prośbą o głos na istniejące |

Autor i głosujący są zapisani jako skróty urządzeń. Pozwalają policzyć osoby, ale nie ustalić, kto pytał.

## Dane i eksport

Na liście sesji: „XLSX” przy sesji, „Wszystkie do XLSX” i „Wszystkie do arkusza Google”; w sesji „Pobierz jako XLSX”. Plik ma kartę Pytania (bez wycofanych, według głosów) i kartę Sesje. Arkusz Q Pytania pobiera dane co 5 minut i publikuje kartę Sterowanie co minutę. Menu arkusza „Odśwież kartę Podsumowanie” tworzy tabelę sesji: liczba pytań, odpowiedzianych, głosów, autorów i pięć najwyżej ocenionych pytań.
