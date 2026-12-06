# Q Lekcja – koncepcja wdrożeniowa

Wersja 1 · 2026-12-06 · dokument do decyzji, bez kodu modułu.

Q Lekcja ma obsłużyć lekcje indywidualne prowadzone online: zaplanowanie terminu, przygotowanie lekcji, samą lekcję
na iPadzie z rysikiem, zapis notatek prowadzącego i wysłanie uczniowi eksportu tablicy. Moduł ma też korzystać z tego,
co QUOZ już wie o uczniu, przede wszystkim z danych Q Matury. Stan wyjściowy: kilku uczniów, w tym dwie uczennice
na lekcjach online; rozmowa w Microsoft Teams, prowadzenie na iPadzie, rozmowa z iPhone'a albo komputera, kamera
dotychczas na Macu; po lekcji uczeń dostaje wyłącznie eksport tablicy.

## 1. Rekomendacja w skrócie

Tablicą lekcji proponuję uczynić **GoodNotes na iPadzie**, a Teams zostawić do rozmowy i obrazu. iPad dołącza do
spotkania w Teams jako drugie urządzenie i transmituje ekran z GoodNotes, podczas gdy iPhone albo Mac daje kamerę
i dźwięk. Uczeń widzi zatem prowadzącego i tablicę jednocześnie, tak jak dotąd, a prowadzący pisze rysikiem
w aplikacji, która ma najlepsze pióro, strony, import PDF i czysty eksport PDF. Na start wystarcza plan Essential
(około 12 USD rocznie, eksport bez znaku wodnego). Plan Pro (około 36 USD rocznie) jest potrzebny dopiero wtedy, gdy
uczeń ma pisać na tej samej stronie w czasie rzeczywistym; do sporadycznego wspólnego pisania wystarcza też
Whiteboard w Teams, który już jest w użyciu.

Sam moduł Q Lekcja proponuję zbudować **od razu na Supabase**, w tym samym projekcie, do którego przenoszony jest
Q Test (region UE, Frankfurt). Nowy moduł nie ma danych w arkuszu do przeniesienia, a budowanie go w Apps Script
oznaczałoby drugą migrację za kilka miesięcy. Q Lekcja nie zwiększa kosztu projektu Supabase, a dane uczniów (także
niepełnoletnich) od początku mają kopie zapasowe i kontrolę dostępu po stronie bazy.

Najcenniejsze połączenie z resztą QUOZ to Q Matura: agenda lekcji układa się sama ze zgłoszeń ucznia („Chcę omówić”)
i sygnałów z raportu, zadania z bazy Q Matury można jednym kliknięciem złożyć w kartę pracy PDF do GoodNotes, a po
lekcji zadania domowe trafiają do puli tygodnia ucznia w Q Maturze.

## 2. Porównanie narzędzi do pisania

Stan na grudzień 2026 r. według stron producentów (źródła w sekcji 11).

| Kryterium | Whiteboard w Teams | GoodNotes | Notability | Freeform |
|---|---|---|---|---|
| Pisanie rysikiem | poprawne, uproszczone pióro w spotkaniu | bardzo dobre, rozpoznawanie pisma i kształtów | bardzo dobre | dobre |
| Struktura | nieskończone płótno | zeszyty ze stronami, szablony (kratka, milimetrowy) | notatki ze stronami | nieskończone płótno |
| Import zadań (PDF) | tylko jako obraz; wstawianie dokumentów PDF i PPT wycofane na początku 2026 r. | pełny import PDF, pisanie po arkuszu | pełny import PDF | PDF jako załącznik, pisanie wokół |
| Pokazanie uczniowi na żywo | w spotkaniu, natywnie | transmisja ekranu iPada w Teams; współpraca przez link (Pro) | transmisja ekranu; współpraca na żywo przez link (także w przeglądarce) | transmisja ekranu; współpraca tylko dla kont Apple |
| Uczeń pisze razem z prowadzącym | tak, bez dodatkowych kont | tak, przez przeglądarkę; prowadzący potrzebuje planu Pro | tak, przez przeglądarkę | tylko z konta Apple na urządzeniu Apple |
| Eksport po lekcji | obraz (PNG); pełny eksport w aplikacji na Windows lub w przeglądarce | PDF wektorowy wybranych stron, obraz | PDF, obraz | PDF i obraz, ale wielkie płótno źle dzieli się na strony |
| Koszt | w ramach Microsoft 365 | darmowy do 3 plików; Essential ok. 12 USD/rok; Pro ok. 36 USD/rok | darmowy z miesięcznym limitem edycji; plany płatne | bezpłatny |
| Archiwum ucznia | rozproszone po spotkaniach w OneDrive | jeden zeszyt na ucznia, strona lub sekcja na lekcję | jedna notatka lub folder na ucznia | jedna tablica na lekcję |

Whiteboard w Teams ma jedną poważną zaletę: uczeń może pisać bez instalowania czegokolwiek. Jego słabością na iPadzie
jest uproszczone pióro w widoku spotkania, brak wygodnego eksportu do PDF i, od stycznia 2026 r., brak wstawiania
dokumentów PDF, więc zadania z Q Matury trzeba by wklejać jako obrazki. Tablica żyje w OneDrive konta, z którego
prowadzone jest spotkanie. Jeśli to konto uczelniane, warto rozważyć, czy prywatne lekcje i ich materiały powinny tam
leżeć.

GoodNotes i Notability są do siebie bardzo podobne. Za GoodNotes przemawia układ „jeden zeszyt na ucznia”, szablony
kratki, tryb prezentacji i to, że niski plan Essential wystarcza, gdy tablicę pokazuje się przez transmisję ekranu.
Notability ma lepszą współpracę na żywo w przeglądarce i nagrywanie dźwięku zsynchronizowane z pismem, ale nagrywania
lekcji z osobą niepełnoletnią nie proponuję bez osobnej zgody i decyzji prawnej. Jeśli Notability jest już kupione
(plan Classic obejmuje współpracę na żywo), to równie dobry wybór; reszta koncepcji nie zależy od aplikacji, bo
Q Lekcja przyjmuje po prostu plik PDF.

Freeform odpada jako narzędzie główne: współpraca wymaga konta Apple po stronie ucznia, a eksport nieskończonego
płótna do PDF jest niewygodny do archiwum.

## 3. Ustawienie sprzętu

**Wariant zalecany (dwa urządzenia).** iPhone na statywie albo Mac z kamerą dołącza do spotkania w Teams z obrazem
i dźwiękiem. iPad dołącza do tego samego spotkania jako drugie urządzenie z wyłączonym mikrofonem i głośnikiem
(bez echa), otwiera zeszyt ucznia w GoodNotes i uruchamia transmisję ekranu: Centrum sterowania → długie przytrzymanie
przycisku nagrywania ekranu → Microsoft Teams → Rozpocznij transmisję. Przed lekcją należy włączyć na iPadzie tryb
Skupienie (Nie przeszkadzać), bo transmisja pokazuje także powiadomienia.

**Wariant z samym iPadem.** Teams na iPadzie potrafi jednocześnie prowadzić rozmowę i transmitować ekran, ale wtedy
kamera iPada zwykle nie pokazuje prowadzącego w czasie udostępniania, a podgląd tablicy i rozmowa dzielą jeden ekran.
Ten wariant warto sprawdzić w etapie 0; jeśli obraz prowadzącego jest dla ucznia ważny, zostaje wariant z dwoma
urządzeniami.

**Wspólne pisanie.** Gdy uczeń ma sam coś zapisać, prowadzący wysyła w czacie Teams link do wspólnej strony
(GoodNotes Pro lub Notability, uczeń pisze w przeglądarce, myszą, palcem albo rysikiem) albo otwiera Whiteboard
w Teams. Po lekcji wynik i tak trafia do zeszytu ucznia i do eksportu.

## 4. Przepływ lekcji

**Planowanie.** Prowadzący ustala termin w Q Lekcji (albo proponuje kilka terminów do wyboru). Uczeń potwierdza
termin, wybiera jeden z proponowanych albo prosi o inny. Ten mechanizm już działa w Q Maturze (karta Spotkania,
statusy „pasuje”, „nie pasuje”, „do wyboru”, „prośba”) i należy go przejąć, nie budować od nowa. Każdy uczeń ma
zapisany stały link do spotkania w Teams (spotkanie cykliczne), więc integracja z Microsoft Graph nie jest potrzebna.
Terminy można subskrybować w kalendarzu iPhone'a lub Google przez prywatny adres ICS z losowym tokenem.

**Przygotowanie (dzień przed).** Ekran lekcji pokazuje propozycję agendy: otwarte zgłoszenia ucznia z Q Matury
według priorytetu, sygnały z raportu (powtarzający się błąd, zaległe powtórki, unikanie), notatkę „na następny raz”
z poprzedniej lekcji i niewykonane zadania domowe. Prowadzący wybiera tematy i zadania z bazy Q Matury, a Q Lekcja
składa z nich kartę pracy PDF (treść w KaTeX, miejsce na rozwiązanie, bez kluczy), którą otwiera się w GoodNotes
jako nowe strony zeszytu ucznia.

**Lekcja.** Teams i GoodNotes jak w sekcji 3. Q Lekcja w tym czasie nie musi być otwarta. Jeśli prowadzący chce,
na Macu lub iPhonie widzi ekran „Teraz” z agendą, kluczem do zadań i polem szybkiej notatki.

**Po lekcji (dwie minuty).** Prowadzący zaznacza w GoodNotes strony z lekcji i eksportuje je do PDF. Plik trafia do
Q Lekcji na jeden z dwóch sposobów: przez stronę Q Lekcji (wybór pliku z aplikacji Pliki) albo, wygodniej, przez skrót
iOS „Wyślij do Q Lekcja” w arkuszu udostępniania, który pyta o ucznia i wysyła plik. Następnie prowadzący wypełnia
krótką notatkę (co zrobiono, z czym był kłopot, na następny raz, zadanie domowe), oznacza zgłoszenia z Q Matury jako
omówione i ewentualnie ustawia nową pulę zadań. Uczeń dostaje powiadomienie i widzi eksport tablicy w swoim archiwum.
Notatki prowadzącego pozostają prywatne, zgodnie z obecną praktyką.

**Rozliczenie.** Znacznik „opłacone” i podsumowanie miesiąca (liczba lekcji, nieopłacone) – również istnieje już
w Spotkaniach Q Matury.

## 5. Co widzi uczeń

Uczeń nie potrzebuje nowej aplikacji. Uczeń Q Matury widzi w niej zakładkę „Lekcje”; uczeń spoza kursu maturalnego
dostaje prostą stronę `lekcja/` z logowaniem kodem, tak jak w Q Maturze. W obu przypadkach widzi najbliższy termin
z linkiem do spotkania, możliwość potwierdzenia lub zmiany terminu, archiwum eksportów tablicy (PDF otwierany przez
podpisany, krótko ważny link) i zadanie domowe. Opcjonalnie może przesłać zdjęcie zadania, z którym ma kłopot; plik
trafia do przygotowania następnej lekcji. Uczeń nie widzi notatek prowadzącego ani płatności.

## 6. Model danych (Postgres w Supabase)

Tabele wspólne dla QUOZ, które i tak powstaną przy migracji Q Matury, oraz tabele własne modułu.

| Tabela | Najważniejsze pola | Uwagi |
|---|---|---|
| `teachers` | `id`, `auth_user_id`, `name`, `role` (owner/teacher), `active` | logowanie e-mailem przez Supabase Auth zamiast PIN-u |
| `students` | `id`, `teacher_id`, `display_name`, `code_hash`, `level` (PP/PR/–), `modules` (matura, lekcja), `meeting_url`, `active`, `retain_until` | imię zamiast pełnych danych; kod przechowywany jako skrót |
| `lessons` | `id`, `student_id`, `teacher_id`, `starts_at`, `duration_min`, `kind`, `status` (planned, proposed, confirmed, done, cancelled), `options` (proponowane terminy), `student_note`, `paid`, `created_at` | następca karty Spotkania |
| `lesson_notes` | `lesson_id`, `done`, `difficulties`, `next_time`, `homework`, `wym` (kody wymagań), `updated_at` | wyłącznie prowadzący |
| `lesson_items` | `lesson_id`, `task_id` (np. `PP-2026-05-12`), `source` (agenda, karta pracy, domowe), `outcome` | łączy lekcję z bazą zadań Q Matury |
| `lesson_files` | `id`, `lesson_id`, `kind` (board, worksheet, student_upload), `path`, `pages`, `bytes`, `sha256`, `visible_to_student`, `created_at` | pliki w prywatnym koszyku Storage `lekcje/<student>/<lekcja>/` |
| `access_log` | `at`, `actor`, `action`, `object` | dziennik dostępu do danych osobowych |

Zasady dostępu realizuje Row Level Security w bazie: prowadzący widzi tylko swoich uczniów, właściciel wszystko,
uczeń tylko swoje lekcje, tylko pliki z `visible_to_student` i nigdy `lesson_notes`. Logowanie ucznia kodem przechodzi
przez funkcję brzegową, która sprawdza kod i wydaje krótko ważny token sesji z identyfikatorem ucznia. Kontrakt API
zachowuje konwencję QUOZ (`GET ?action=`, `POST` z polem `type`, odpowiedź `{ok:1,…}`), więc strony nie zależą od
Supabase i moduł da się przenieść dalej (`docs/ARCHITEKTURA.md`). Proponowane operacje: `config`, `login`, `lessons`,
`meet` (odpowiedź ucznia na termin), `file` (podpisany link), `upload` oraz panel `admin` z `op`: `load`, `lessonAdd`,
`lessonSet`, `note`, `fileAdd`, `fileSet`, `agenda`, `worksheet`, `export`, `erase`.

Dane osobowe i retencja: modułowi wystarczy imię, kod, poziom i link do spotkania. Eksport tablicy może zawierać imię
ucznia, więc pliki są prywatne i udostępniane tylko przez podpisane linki. Proponowany okres przechowywania: do końca
współpracy i 12 miesięcy po niej, potem automatyczne usunięcie (`retain_until`). Operacja `export` daje uczniowi
paczkę ZIP z jego lekcjami i plikami, `erase` usuwa ucznia wraz z plikami (prawa z RODO). Dokumenty prawne dla
uczniów niepełnoletnich pozostają do opinii prawnej, zgodnie z CLAUDE.md.

## 7. Integracje

**Q Matura.** Agenda z tabeli zgłoszeń i z sygnałów raportu; wybór zadań z `matura/data/katalog.json` według
wymagania, poziomu i łatwości; karta pracy PDF generowana w przeglądarce z plików arkuszy (ten sam renderer KaTeX co
w Q Maturze); po lekcji „omówione” w zgłoszeniach i nowa pula tygodnia jako zadanie domowe; w raporcie ucznia
oś czasu z lekcjami, dzięki której widać, czy po omówieniu wymagania wyniki w ćwiczeniach rosną. Najprostszy wspólny
klucz to kod ucznia; po migracji Q Matury na Supabase obie strony korzystają z tej samej tabeli `students`.

Do decyzji pozostaje kolejność, bo Q Matura działa jeszcze na Apps Script i ma własną kartę Spotkania. Proponuję, by
Q Lekcja od początku prowadziła terminy swoich uczniów, a karta Spotkania Q Matury działała bez zmian do migracji
Q Matury; wtedy obie tabele łączy się w jedną `lessons`. Do tego czasu agenda z Q Matury jest pobierana przez
istniejące API Q Matury (operacja `student` panelu, z PIN-em prowadzącego po stronie serwera Q Lekcji).

**Q Fiszki.** Zestaw fiszek jako zadanie domowe (np. wzory z omówionego działu). **Q Test.** Krótka wejściówka na
początek lekcji na telefonie ucznia. **Pomoce dydaktyczne Q Matury.** Link do narzędzia (np. schemat Hornera) wysłany
w czacie i zapisany przy lekcji. **Profil QUOZ.** Wspólna skórka i tryb nocny, jak w pozostałych modułach.

## 8. Koszty

| Pozycja | Koszt miesięczny |
|---|---|
| Supabase Pro (wspólny dla całego QUOZ, kopie zapasowe, brak usypiania) | ok. 25 USD, czyli ok. 90–95 zł; Q Lekcja nie dokłada nic (setki MB plików rocznie przy limicie 100 GB) |
| GoodNotes Essential | ok. 4 zł (12 USD rocznie) |
| GoodNotes Pro, jeśli potrzebne wspólne pisanie | ok. 11 zł (36 USD rocznie) zamiast Essential |
| Microsoft Teams | bez zmian |
| Powiadomienia e-mail (opcjonalnie, darmowy plan dostawcy poczty) | 0 zł |

Z Supabase Pro i GoodNotes Essential mieścimy się w budżecie 100 zł miesięcznie. Plan Pro w GoodNotes przekracza go
o kilka złotych, dlatego proponuję zacząć od Essential i wspólnego pisania w Whiteboard w Teams. Ceny w App Store
w złotych mogą się nieco różnić od cen w dolarach.

## 9. Etapy wdrożenia

**Etap 0 – próba narzędzi (tydzień, bez kodu).** Wersja próbna GoodNotes, jedna lekcja w wariancie z dwoma
urządzeniami i jedna z samym iPadem, eksport PDF i ręczne wysłanie uczennicy. Wynik: decyzja o aplikacji, wariancie
sprzętu i planie (Essential czy Pro).

**Etap 1 – minimum (po uruchomieniu projektu Supabase dla Q Testu).** Tabele z sekcji 6 i zasady dostępu; panel
`lekcja/#admin`: uczniowie, terminy, notatka, dodanie pliku PDF; strona ucznia z najbliższym terminem i archiwum
eksportów; testy e2e na lokalnym Supabase (jak `tests/e2e_*.py`). Po tym etapie Q Lekcja zastępuje ręczne wysyłanie
plików.

**Etap 2 – połączenie z Q Maturą.** Agenda ze zgłoszeń i sygnałów, wybór zadań z bazy, generator karty pracy PDF,
zadanie domowe jako pula tygodnia, zakładka „Lekcje” w Q Maturze.

**Etap 3 – wygoda.** Skrót iOS „Wyślij do Q Lekcja”, kalendarz ICS, powiadomienia (e-mail albo powiadomienia PWA
na ekranie głównym), zdjęcia zadań od ucznia, podsumowanie płatności.

**Etap 4 – reszta QUOZ i statystyki.** Q Fiszki i Q Test jako zadania domowe i wejściówki, scalenie z kartą Spotkania
po migracji Q Matury, statystyki właściciela (liczba lekcji, omówione wymagania, efekt omówienia w ćwiczeniach),
konta innych nauczycieli po przygotowaniu dokumentów RODO.

## 10. Decyzje dla właściciela

Pierwsza: aplikacja do pisania (rekomendacja GoodNotes Essential; Notability, jeśli jest już kupione). Druga: wariant
sprzętu po próbie z etapu 0. Trzecia: czy uczeń ma pisać na wspólnej tablicy regularnie (wtedy GoodNotes Pro), czy
sporadycznie (Whiteboard w Teams). Czwarta: czy uczniowie spoza Q Matury mają osobną stronę `lekcja/`, czy także
konto w Q Maturze. Piąta: okres przechowywania eksportów i notatek (propozycja: 12 miesięcy po zakończeniu
współpracy). Szósta: z jakiego konta Microsoft prowadzone są prywatne lekcje.

## 11. Źródła

- Microsoft: [Whiteboard w spotkaniach Teams na urządzeniach mobilnych](https://support.microsoft.com/en-au/whiteboard/use-whiteboard-in-teams-meetings-on-mobile),
  [eksport tablicy](https://support.microsoft.com/en-us/whiteboard/export-transfer-or-delete-a-whiteboard),
  [MC1189912 – wycofanie wstawiania dokumentów w Whiteboard](https://mc.merill.net/message/MC1189912).
- University of Oxford, Mathematical Institute: [udostępnianie ekranu iPada w Teams](https://www.maths.ox.ac.uk/node/35700).
- GoodNotes: [cennik](https://goodnotes.com/pricing), [współpraca](https://goodnotes.com/features/collaboration).
- Notability: [współpraca na żywo](https://intercom.help/notability/en-us/articles/16300019-live-collaboration),
  [plany](https://intercom.help/notability/en-us/articles/16300172-notability-subscription-faq).
- Apple: [udostępnianie tablic Freeform](https://support.apple.com/en-nz/guide/ipad/share-boards-and-collaborate-ipadc6d7301e/ipados).
- Supabase: cennik z grudnia 2026 r. (pamięć projektu, plan migracji).
