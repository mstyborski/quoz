# Q Matura: logowanie przez Google, Apple i link z wiadomości e-mail

Ten dokument opisuje, jak działa logowanie bez kodu i co trzeba ustawić ręcznie w Google Cloud, w Apple Developer i w panelu Supabase. Kod aplikacji jest gotowy; dopóki właściciel nie włączy któregoś sposobu w panelu Q Matury (Konta → Logowanie uczniów), uczniowie widzą wyłącznie dotychczasowe logowanie kodem.

## 1. Jak to działa

Kod od prowadzącego pozostaje podstawowym kluczem do konta ucznia i działa zawsze. Konto Google, konto Apple albo adres e-mail są dodatkowymi kluczami, które uczeń łączy ze swoim kodem. Połączenie powstaje na jeden z trzech sposobów:

1. Uczeń loguje się przyciskiem po raz pierwszy. Aplikacja prosi go raz o kod od prowadzącego i od tej chwili konto jest połączone.
2. Uczeń zalogowany kodem otwiera Ustawienia → „Logowanie bez kodu” i wybiera „Połącz z kontem Google”, „Połącz z kontem Apple” albo „Połącz z adresem e-mail”.
3. Prowadzący wpisuje w raporcie ucznia (karta „Dane ucznia”) jego adres e-mail. Gdy uczeń zaloguje się kontem z tym samym, potwierdzonym adresem, połączenie nastąpi bez kodu.

Z jednym uczniem można połączyć do pięciu kont, a jedno konto należy najwyżej do jednego ucznia. Uczeń i prowadzący mogą konto odłączyć; wtedy znika ono także z Supabase Auth.

Strona korzysta z Supabase Auth w przepływie PKCE, bez zewnętrznych bibliotek (`quoz-konto.js`). Po powrocie od Google lub Apple strona wymienia jednorazowy kod na token, wysyła go serwerowi Q Matury, a serwer sam sprawdza token w Supabase Auth i odpowiada danymi ucznia. Potem aplikacja pracuje tak jak dotąd, z kodem ucznia zapisanym na urządzeniu, a token zostaje unieważniony. Uprawnienia sprawdza wyłącznie serwer.

Wiadomość e-mail zawiera link i sześciocyfrowy kod. Kod przydaje się, gdy link otwiera się w innej przeglądarce niż aplikacja, na przykład gdy uczeń zainstalował Q Maturę na ekranie początkowym iPhone'a, a link z poczty otwiera Safari.

Obecni użytkownicy: włączenie i wyłączenie tych sposobów niczego im nie zmienia. Zalogowani pozostają zalogowani, kody, terminy dostępu i wyniki się nie zmieniają, a połączenie konta jest dobrowolne. Nauczyciele logują się nadal loginem i PIN-em. Konto Google samo nie daje dostępu: osoba bez kodu dojdzie tylko do ekranu z prośbą o kod.

Kolejność uruchamiania: (1) adresy powrotu, (2) Google w trybie testowym i próba na własnym koncie, (3) publikacja w Google, gdy jest publiczna polityka prywatności, (4) poczta i logowanie e-mailem, (5) Apple później.

Dane osobowe: serwer zapisuje identyfikator konta, nazwę dostawcy (Google, Apple, e-mail) i adres e-mail, żeby uczeń i prowadzący widzieli, które konto jest połączone. Baza Q Matury nie zawiera imienia ani zdjęcia z konta Google, ale Supabase Auth trzyma je we własnym zapisie użytkownika (`user_metadata`); Q Matura z nich nie korzysta. Dane znikają po odłączeniu konta albo po usunięciu ucznia; eksport danych ucznia obejmuje połączone konta.

## 2. Supabase: adresy powrotu

Panel Supabase → projekt `quoz` → Authentication → URL Configuration.

1. **Site URL:** `https://app.qmatura.pl/`
2. **Redirect URLs:** dodaj oba adresy (wcześniejszych wpisów nie trzeba usuwać):
   - `https://app.qmatura.pl/**`
   - `https://mstyborski.github.io/quoz/matura/**` (stary adres; zostaje także po przekierowaniu z 2 stycznia 2027, bo aplikacja otwarta z dawnej ikony nadal pod nim działa)
3. Zapisz.

## 3. Google

Konsola Google Cloud: https://console.cloud.google.com/

1. U góry wybierz projekt albo utwórz nowy, np. „QUOZ”.
2. Menu → **Google Auth Platform** (dawniej „Ekran zgody OAuth”). Przy pierwszym wejściu kliknij „Rozpocznij” i podaj nazwę aplikacji („Q Matura”), adres e-mail pomocy i adres kontaktowy.
3. **Odbiorcy (Audience):** wybierz „Zewnętrzni” i kliknij „Opublikuj aplikację”, aby stan zmienił się z „Testowanie” na „W wersji produkcyjnej”. W trybie testowym zalogować się mogą tylko osoby wpisane na listę testerów (Test users), dlatego od niego zaczynamy. Przycisk publikacji bywa nieaktywny, dopóki w „Marce” brakuje adresu polityki prywatności; ma to być prawdziwa, publiczna strona, a nie projekt z pustymi polami.
4. **Dostęp do danych (Data Access):** „Dodaj lub usuń zakresy” → zaznacz `openid`, `.../auth/userinfo.email`, `.../auth/userinfo.profile` → Zapisz.
5. **Marka (Branding):** nazwa „Q Matura”, logo (np. `matura/icon-512.png`), strona główna `https://qmatura.pl/`, polityka prywatności `https://qmatura.pl/prywatnosc.html` (dopiero po uzupełnieniu), autoryzowana domena `qmatura.pl`. Logo dodaj dopiero przy weryfikacji marki, bo jego przesłanie ją uruchamia. Weryfikacja marki jest nieobowiązkowa i trwa kilka dni; bez niej ekran zgody pokazuje adres `gdpleiaywthxlvdpnhml.supabase.co`.
6. **Klienci (Clients)** → „Utwórz klienta”:
   - typ aplikacji: **Aplikacja internetowa**, nazwa: „Q Matura – Supabase”,
   - **Autoryzowane źródła JavaScriptu:** `https://app.qmatura.pl` i `https://mstyborski.github.io`
   - **Autoryzowane identyfikatory URI przekierowania:** `https://gdpleiaywthxlvdpnhml.supabase.co/auth/v1/callback`
   - Utwórz. Skopiuj **identyfikator klienta** i **tajny klucz klienta** (nie wklejaj ich do czatu).
7. Panel Supabase → Authentication → Sign In / Providers → **Google**: włącz, wklej identyfikator klienta i tajny klucz, zapisz.

## 4. Apple

Wymaga członkostwa w Apple Developer Program (99 USD rocznie): https://developer.apple.com/account

1. Zanotuj **Team ID** (10 znaków, w prawym górnym rogu albo w Membership details).
2. Certificates, Identifiers & Profiles → **Identifiers** → „+” → **App IDs** → App → opis „Q Matura”, Bundle ID (Explicit) np. `pl.quoz.matura` → zaznacz **Sign in with Apple** → Continue → Register.
3. Identifiers → „+” → **Services IDs** → opis „Q Matura (strona)”, identyfikator np. `pl.quoz.matura.web` → Register.
4. Otwórz utworzony Services ID → zaznacz **Sign in with Apple** → Configure:
   - Primary App ID: `pl.quoz.matura`,
   - **Domains and Subdomains:** `gdpleiaywthxlvdpnhml.supabase.co`
   - **Return URLs:** `https://gdpleiaywthxlvdpnhml.supabase.co/auth/v1/callback`
   - Next → Done → Continue → Save.
5. **Keys** → „+” → nazwa „Q Matura Sign in with Apple” → zaznacz **Sign in with Apple** → Configure → wybierz `pl.quoz.matura` → Save → Continue → Register. Pobierz plik `AuthKey_XXXXXXXXXX.p8` (Apple pozwala zrobić to tylko raz) i zapisz go w bezpiecznym miejscu poza repozytorium. Zanotuj **Key ID**.
6. Tajny klucz dla Supabase: na stronie https://supabase.com/docs/guides/auth/social-login/auth-apple jest generator (działa w Chrome lub Firefoksie, nie w Safari). Podaj Team ID, Key ID, Services ID (`pl.quoz.matura.web`) i zawartość pliku `.p8`. Generator działa w przeglądarce i niczego nie wysyła.
7. Panel Supabase → Authentication → Sign In / Providers → **Apple**: włącz; **Client IDs:** `pl.quoz.matura.web` (Services ID musi być pierwszy na liście); **Secret Key:** wygenerowany klucz; zapisz.
8. **Co 6 miesięcy** wygeneruj nowy tajny klucz z tego samego pliku `.p8` i wklej go w Supabase. Apple nie przyjmuje starszych kluczy, a logowanie przez Apple przestaje wtedy działać. Warto ustawić przypomnienie w kalendarzu.

Uwagi: Apple pozwala uczniowi ukryć adres e-mail; serwer zobaczy wtedy adres w domenie `privaterelay.appleid.com` i połączenie przez adres wpisany przez prowadzącego nie zadziała (pozostaje kod). Apple w przepływie przez stronę nie przekazuje imienia, ale Q Matura go nie potrzebuje.

## 5. Link i kod w wiadomości e-mail

### 5.1. Serwer poczty (SMTP)

Wbudowana poczta Supabase wysyła tylko na adresy członków zespołu w organizacji i najwyżej 2 wiadomości na godzinę, więc uczniom trzeba wysyłać pocztę przez własny serwer SMTP.

Wybrany sposób: Resend z domeną `qmatura.pl` (plan darmowy: 100 wiadomości dziennie, 3000 miesięcznie, stan z grudnia 2026).

1. https://resend.com → Domains → Add Domain → `qmatura.pl`, region w UE (Irlandia). Rekordy DNS (SPF, DKIM) dodaj w Cloudflare; Resend potrafi zrobić to sam po zalogowaniu do Cloudflare. Adres powrotny leży w subdomenie `send`, więc nie koliduje z odbieraniem poczty w domenie. Dodaj też rekord TXT `_dmarc` o wartości `v=DMARC1; p=none;`.
2. API Keys → Create API Key, uprawnienie „Sending access”, tylko domena `qmatura.pl`. Klucz wklej wyłącznie w Supabase.
3. Dane SMTP: host `smtp.resend.com`, port `465`, użytkownik `resend`, hasło = klucz API, nadawca `logowanie@qmatura.pl`.

Panel Supabase → Authentication → Emails → **SMTP Settings**: włącz „Enable custom SMTP”, wpisz nadawcę (adres i nazwę „Q Matura”), host, port, użytkownika i hasło, zapisz. W Authentication → Rate Limits ustaw limit wiadomości na godzinę, np. 60 (po włączeniu własnego SMTP jest 30).

### 5.2. Szablony wiadomości

Authentication → Emails → Templates. Ten sam tekst wklej w dwa szablony: **Magic Link** (uczeń, który już logował się e-mailem) i **Confirm signup** (pierwsze logowanie danym adresem).

Temat: `Logowanie do Q Matury`

Treść:

```html
<h2>Logowanie do Q Matury</h2>
<p>Aby się zalogować, kliknij link:</p>
<p><a href="{{ .ConfirmationURL }}">Zaloguj się do Q Matury</a></p>
<p>Możesz też wpisać w aplikacji kod:</p>
<p style="font-size:24px;letter-spacing:4px"><b>{{ .Token }}</b></p>
<p>Link i kod są ważne przez godzinę i działają tylko raz.</p>
<p>Jeśli ta wiadomość trafiła do Ciebie przez pomyłkę, po prostu ją zignoruj.</p>
<p style="color:#888">Q Matura · qmatura.pl</p>
```

### 5.3. Dostawca e-mail

Authentication → Sign In / Providers → **Email**: włączone, „Confirm email” włączone. Długość i ważność kodu zostaw domyślne (6 cyfr, 1 godzina).

## 6. Włączenie w Q Maturze

1. Wejdź do panelu Q Matury jako właściciel (https://app.qmatura.pl/panel) → **Konta** → karta „Logowanie uczniów”.
2. Zaznacz sposoby, które skonfigurowano w Supabase. Przyciski pojawią się uczniom od razu na ekranie logowania i w Ustawieniach. Odznaczenie ukrywa przycisk i wstrzymuje logowanie tym sposobem; połączone konta zostają.
3. Sprawdź na telefonie: wyloguj się, wybierz „Zaloguj się przez Google”, wpisz swój testowy kod ucznia, wyloguj się i zaloguj ponownie tym samym przyciskiem.

Adres i klucz publiczny Supabase Auth serwer Q Matury odczytuje sam ze zmiennych środowiska funkcji, więc nie trzeba ich nigdzie wpisywać. Jeśli karta „Logowanie uczniów” pokazuje ostrzeżenie, że serwer nie widzi adresu albo klucza, zgłoś to w wątku.

## 7. Znane ograniczenia

- Google nie pozwala logować się w przeglądarkach wbudowanych w aplikacje (Messenger, Instagram, TikTok). Uczeń, który otworzy link do Q Matury z takiej aplikacji, powinien otworzyć stronę w Safari lub Chrome albo użyć kodu lub wiadomości e-mail.
- Aplikacja zainstalowana na ekranie początkowym iPhone'a może otworzyć logowanie Google lub Apple w osobnym oknie Safari. Jeśli po powrocie uczeń nie jest zalogowany, najprostsza droga to wiadomość e-mail i wpisanie kodu w aplikacji.
- Ekran zgody Google pokazuje adres `gdpleiaywthxlvdpnhml.supabase.co`, dopóki projekt Supabase nie ma własnej domeny (dodatek „Custom Domain”, około 10 USD miesięcznie) albo marka nie przejdzie weryfikacji Google.
- Konta w Supabase Auth, których nikt nie połączył z uczniem (np. ktoś spoza kursu wpisał swój adres), nie dają dostępu do żadnych danych. Serwer usuwa je sam 30 dni po ostatnim logowaniu (`dropOrphans`, raz na dobę, gdy ktoś korzysta z aplikacji).
