-- Q Fiszki: dziennik odpowiedzi z oceną pewności i trybem nauki (prośba właściciela, 2026-12-15).
-- Jeden wiersz na pierwszą ocenę karty w sesji (tę samą, która zmienia pudełko w qfiszki.postepy).
-- ocena: 0 – nie wiem, 1 – prawie, 2 – wiem; pewnosc (przed odsłonięciem odpowiedzi): 0 – zgaduję, 1 – chyba wiem,
-- 2 – wiem na pewno, null – bez oceny; tryb: p – plan powtórek, w – wszystkie karty, m – przeplatane, r – powtórka po sesji.
-- Dane znikają razem z kontem (on delete cascade), tak jak postępy i licznik wejść.
create table qfiszki.odpowiedzi (
  id      bigint generated always as identity primary key,
  klucz   text not null references qfiszki.uczestnicy (klucz) on delete cascade on update cascade,
  karta   text not null,
  talia   text not null default '',
  czas    timestamptz not null default now(),
  ocena   smallint not null,
  pewnosc smallint,
  tryb    text not null default 'p'
);
create index odpowiedzi_klucz on qfiszki.odpowiedzi (klucz, czas);
create index odpowiedzi_talia on qfiszki.odpowiedzi (talia);

-- RLS bez polityk i odebrane uprawnienia ról API: tabelę widzi tylko serwer.
alter table qfiszki.odpowiedzi enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qfiszki.odpowiedzi from %I', r);
    end if;
  end loop;
end $$;
