-- Q Impreza: link podglądu dla współgospodarza (tylko do odczytu, bez Quizu).
-- Kolumna przechowuje losowy kod (16 znaków) dołączany do linku we fragmencie adresu; pusta = podgląd wyłączony.
-- Nie jest to nowe pole danych osobowych: kod nie identyfikuje osoby, znika razem z wydarzeniem (usun_po).
alter table qimpreza.wydarzenia add column if not exists podglad text;
