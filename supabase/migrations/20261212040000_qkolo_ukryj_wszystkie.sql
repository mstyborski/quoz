-- Q Koło: jednorazowo ukrywamy wszystkie zadania wszystkich spotkań przed zajęciami 12.12.2026 (prośba właściciela;
-- poprzednia migracja obejmowała tylko spotkania z wpisaną datą 12.12). Odsłania je praca własna albo panel.
update qkolo.zadania set ukryte = true where not ukryte;
update qkolo.zajecia set stan = '{}'::jsonb, wersja = wersja + 1, zmiana = now() where stan->>'tryb' in ('praca', 'pytanie');
update qkolo.zajecia set wersja = wersja + 1, zmiana = now();
