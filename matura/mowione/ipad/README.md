# Q Mówione na iPada (PencilKit)

Aplikacja do nagrywania rozwiązań mówionych natywnym pismem Apple Pencil (PencilKit: przewidywanie ruchu,
nacisk, odrzucanie dłoni). Zapisuje to samo co narzędzie WWW (`../nagraj.html`): ślady pióra z czasem
i naciskiem oraz głos, osobno dla każdego kroku i odgałęzienia, w formacie `qm-mowione/1`.

Projekt `QMowione.swiftpm` to aplikacja Swift Playgrounds (iPadOS 17+). Otwiera się:

- **w Swift Playgrounds na iPadzie** (bezpłatna aplikacja Apple): skopiować folder (lub rozpakować ZIP) do Plików, stuknąć, ▶ Uruchom;
- **w Xcode na Macu**: File → Open → folder `QMowione.swiftpm`, wybrać podłączony iPad (na iPadzie włączony Tryb programisty:
  Ustawienia → Prywatność i ochrona → Tryb programisty), w ustawieniach podpisu wybrać swój Apple ID (Personal Team), ▶.
  Bez płatnego konta aplikacja działa 7 dni, potem wystarczy ponowne ▶ z Xcode.

Działanie: identyfikator zadania → „Wczytaj” pobiera kroki (pytanie, zapis, plan wypowiedzi) z
`https://mstyborski.github.io/quoz/matura/mowione/dane/<ID>.json`. Scenariusz kroku jest po lewej, kartka po prawej.
„Nagraj krok” włącza mikrofon i pisanie (tylko rysikiem, chyba że włączone „Pisz też palcem”), „Zakończ krok” zapisuje.
Po każdym nagraniu i przed zastąpieniem powstaje kopia na iPadzie („Kopie”, 15 ostatnich). „Plik dla Q Matury” daje
`mowione-<ID>.json` do przesłania w projekcie albo do „Wczytaj plik” w `../nagraj.html`.

Zapis: punkty kreski PencilKit (`PKStrokePoint`: położenie, czas, siła) przeliczone na jednostki strony (szerokość 1000),
nacisk 1–9 z siły (`force / 2,2 · 9`), grubość `w` ze średniej szerokości kreski; głos AAC 32 kb/s mono jako data URL
`audio/mp4`. Plik ma `"wygladzanie": 0`, bo PencilKit wygładza już przy pisaniu.

Kodu nie kompilowano w środowisku Claude (brak narzędzi Apple); pierwsze uruchomienie w Xcode albo Swift Playgrounds
jest zarazem testem kompilacji.
