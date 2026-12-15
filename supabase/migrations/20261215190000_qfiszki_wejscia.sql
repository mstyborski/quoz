-- Q Fiszki: licznik wejść uczestników (prośba właściciela, 2026-12-15).
-- Wejście to otwarcie aplikacji po co najmniej 30 minutach bez aktywności; odświeżenie strony nie liczy się podwójnie.
-- Dane znikają razem z kontem (on delete cascade), tak jak postępy.
alter table qfiszki.uczestnicy add column wejscie timestamptz;

create table qfiszki.wejscia (
  klucz text not null references qfiszki.uczestnicy (klucz) on delete cascade on update cascade,
  dzien date not null,                            -- dzień w strefie Europe/Warsaw
  n     integer not null default 0,
  primary key (klucz, dzien)
);
create index wejscia_dzien on qfiszki.wejscia (dzien);

-- RLS bez polityk i odebrane uprawnienia ról API: tabelę widzi tylko serwer.
alter table qfiszki.wejscia enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qfiszki.wejscia from %I', r);
    end if;
  end loop;
end $$;
