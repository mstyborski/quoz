-- Q Fiszki: redakcja kart w panelu prowadzącego.
-- panel = czas ostatniej zmiany karty w panelu (null: karta z arkusza). Publikacja karty Karty z arkusza
-- zachowuje karty zmienione w panelu, których arkusz jeszcze nie dostał w raporcie (porównanie z „ksince”).
alter table qfiszki.karty add column panel timestamptz;
