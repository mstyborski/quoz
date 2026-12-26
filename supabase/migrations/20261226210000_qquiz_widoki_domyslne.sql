-- Q Quiz: Wieżowce, Reflektory i Podium jako domyślne widoki wyników (decyzja właściciela, 2026-12-26).
-- Zapis dowolnego ustawienia w panelu utrwala całą listę, więc dotychczasowa domyślna „Lista” mogła się już znaleźć w bazie,
-- także w quizach bliskich. Jednorazowo zamienia ją na nowy widok; inne zapisane widoki i późniejsze wybory zostają.
update qquiz.kv set zmiana = now(), v = (
  select jsonb_agg(case when e.o->>'value' = 'Lista' and w.nowy is not null then jsonb_set(e.o, '{value}', to_jsonb(w.nowy)) else e.o end order by e.nr)
  from jsonb_array_elements(v) with ordinality e(o, nr)
  left join (values ('Ranking w trakcie gry', 'Wieżowce'), ('Wyniki na przerwie', 'Reflektory'), ('Wynik końcowy', 'Podium')) w(label, nowy)
    on w.label = e.o->>'label')
where (klucz = 'ustawienia' or klucz like '%/ustawienia') and jsonb_typeof(v) = 'array' and jsonb_array_length(v) > 0;
