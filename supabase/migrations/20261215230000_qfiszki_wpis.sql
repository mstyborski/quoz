-- Q Fiszki: czy uczestnik zapisał odpowiedź w aplikacji przed jej odsłonięciem (prośba właściciela, 2026-12-15).
-- Sama treść odpowiedzi zostaje na urządzeniu; serwer zna tylko fakt zapisu (do zestawienia „z zapisem / bez zapisu”).
alter table qfiszki.odpowiedzi add column wpis boolean not null default false;
