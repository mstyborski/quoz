-- Q Koło: zadania są ukryte, dopóki prowadzący ich nie odsłoni albo nie rozpocznie pracy własnej (prośba właściciela, 2026-12-12).
-- Nowe zadania wstawia serwer z ukryte = true. Jednorazowo ukrywamy zadania, przy których nie ma jeszcze żadnej aktywności uczniów.
alter table qkolo.zadania alter column ukryte set default true;
update qkolo.zadania z set ukryte = true where not z.ukryte and not exists (select 1 from qkolo.zdarzenia e where e.zadanie = z.id);
