-- Q Impreza: kilka pytań do Quizu z jednego osobistego linku (np. para z jednym zaproszeniem), prośba właściciela z 2026-12-26.
-- Znosimy zasadę „jedno pytanie na gościa” (limit sprawdza teraz serwer: tyle wpisów, ile osób w odpowiedzi, para co najmniej 2).
-- Nowa kolumna podpis: nieobowiązkowe imię osoby z pary, która napisała pytanie (pokazywane zamiast nazwy wpisu, gdy autor
-- zgodzi się na podpis). Uzasadnienie: bez niej pytania obojga partnerów miałyby ten sam podpis „Ania i Bartek K.”.
-- Dane usuwa się razem z gościem i wydarzeniem, jak resztę pytań.
do $$
declare c text;
begin
  for c in select con.conname from pg_constraint con
    join pg_attribute a on a.attrelid = con.conrelid and a.attnum = any (con.conkey)
    where con.conrelid = 'qimpreza.pytania'::regclass and con.contype = 'u' and a.attname = 'autor' and array_length(con.conkey, 1) = 1
  loop
    execute format('alter table qimpreza.pytania drop constraint %I', c);
  end loop;
end $$;
create index if not exists pytania_autor on qimpreza.pytania (autor);
alter table qimpreza.pytania add column if not exists podpis text not null default '';
