-- Q Koło: ruch w aplikacji i frekwencja (prośba właściciela, 2026-12-14).
-- ruch: anonimowy licznik wejść do aplikacji (grupa, dzień, godzina), bez żadnego identyfikatora ucznia.
-- aktywnosc: godziny, w których uczeń miał aplikację otwartą (kod, dzień, godzina) – tylko do listy obecności;
--   znika razem z kontem ucznia (on delete cascade), a serwer usuwa wpisy starsze niż 400 dni.
-- obecnosc: ręczne poprawki listy obecności prowadzącego (obecny / nieobecny), też usuwane razem z kontem.
create table qkolo.ruch (
  grupa   text not null references qkolo.grupy (id) on update cascade on delete cascade,
  dzien   date not null,
  godz    smallint not null,
  wejscia integer not null default 0,
  primary key (grupa, dzien, godz)
);
create table qkolo.aktywnosc (
  kod   text not null references qkolo.uczniowie (kod) on update cascade on delete cascade,
  dzien date not null,
  godz  smallint not null,
  primary key (kod, dzien, godz)
);
create table qkolo.obecnosc (
  spotkanie bigint not null references qkolo.spotkania (id) on delete cascade,
  kod       text not null references qkolo.uczniowie (kod) on update cascade on delete cascade,
  obecny    boolean not null,
  primary key (spotkanie, kod)
);
alter table qkolo.ruch enable row level security;
alter table qkolo.aktywnosc enable row level security;
alter table qkolo.obecnosc enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qkolo.ruch, qkolo.aktywnosc, qkolo.obecnosc from %I', r);
    end if;
  end loop;
end $$;
