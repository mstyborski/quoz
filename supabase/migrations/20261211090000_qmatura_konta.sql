-- Q Matura: logowanie przez Google, Apple albo link z wiadomości e-mail (Supabase Auth), obok dotychczasowego kodu ucznia.
-- Konto zewnętrzne (użytkownik Supabase Auth) jest połączone z uczniem w tej tabeli. Uczeń może mieć kilka kont
-- (np. Google na telefonie i e-mail na komputerze); jedno konto należy najwyżej do jednego ucznia.
--
-- Dane osobowe i uzasadnienie (zasada minimalizacji): przechowujemy identyfikator konta (auth_id, bez niego nie da się
-- rozpoznać ucznia po zalogowaniu), nazwę dostawcy i adres e-mail (żeby uczeń i prowadzący widzieli, które konto jest
-- połączone, i mogli je odłączyć). Imienia ani zdjęcia z konta Google lub Apple nie zapisujemy.
-- Okres przechowywania: do odłączenia konta albo usunięcia ucznia (kaskadowo). Eksport danych ucznia obejmuje tę tabelę.
create table qmatura.konta (
  auth_id   uuid primary key,                      -- auth.users.id w Supabase Auth
  kod       text not null references qmatura.uczniowie (kod) on update cascade on delete cascade,
  dostawca  text not null default '' check (dostawca in ('', 'google', 'apple', 'email')),
  email     text not null default '',
  polaczono timestamptz not null default now(),
  ostatnio  timestamptz
);
create index konta_kod on qmatura.konta (kod);

-- Adres e-mail wpisany przez prowadzącego (kolumna email ucznia) pozwala połączyć konto bez kodu przy pierwszym logowaniu.
-- Wyszukujemy go bez rozróżniania wielkości liter.
create index uczniowie_email on qmatura.uczniowie (lower(email)) where email <> '';

alter table qmatura.konta enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qmatura.konta from %I', r);
    end if;
  end loop;
end $$;
