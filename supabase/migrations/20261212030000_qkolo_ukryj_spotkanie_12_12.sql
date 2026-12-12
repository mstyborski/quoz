-- Q Koło: jednorazowo ukrywamy wszystkie zadania spotkań z 12.12.2026 przed zajęciami (prośba właściciela, 2026-12-12),
-- także te, przy których są już zdarzenia z kont próbnych. Odsłania je praca własna albo panel.
update qkolo.zadania z set ukryte = true from qkolo.spotkania s where s.id = z.spotkanie and s.dzien = date '2026-12-12';
update qkolo.zajecia set stan = '{}'::jsonb, wersja = wersja + 1, zmiana = now() where stan->>'tryb' in ('praca', 'pytanie');
