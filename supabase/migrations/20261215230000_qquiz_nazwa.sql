-- Q Quiz: nazwa „Quiz żeglarski” odziedziczona z pierwszej wersji arkusza zamieniona na neutralną „Quiz”
-- (prośba właściciela, 2026-12-15). Zmienia tylko pole „Nazwa quizu” z dokładnie tą wartością (także na liście
-- podpowiedzi); inne nazwy wpisane w panelu zostają bez zmian. Znacznik 'tresc' odświeża kartę Sterowanie w arkuszu.
update qquiz.kv set v = (
    select jsonb_agg(
      case when e->>'label' = 'Nazwa quizu' then
        (case when e->>'value' = 'Quiz żeglarski' then jsonb_set(e, '{value}', '"Quiz"') else e end)
        || (case when jsonb_typeof(e->'opts') = 'array' then jsonb_build_object('opts', coalesce((
              select jsonb_agg(case when o = '"Quiz żeglarski"'::jsonb then '"Quiz"'::jsonb else o end order by n)
              from jsonb_array_elements(e->'opts') with ordinality p(o, n)), '[]'::jsonb)) else '{}'::jsonb end)
      else e end order by i)
    from jsonb_array_elements(v) with ordinality t(e, i)),
  zmiana = now()
where klucz = 'ustawienia' and jsonb_typeof(v) = 'array' and jsonb_array_length(v) > 0
  and exists (select 1 from jsonb_array_elements(v) e where e->>'label' = 'Nazwa quizu' and e->>'value' = 'Quiz żeglarski');

insert into qquiz.kv (klucz, v, zmiana) select 'tresc', to_jsonb(to_char(now() at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.MS"Z"')), now()
where exists (select 1 from qquiz.kv where klucz = 'ustawienia' and zmiana > now() - interval '1 minute')
on conflict (klucz) do update set v = excluded.v, zmiana = now();
