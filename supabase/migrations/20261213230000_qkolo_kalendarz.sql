-- Q Koło: kalendarz spotkań (prośba właściciela, 2026-12-13). Do spotkania dochodzą godziny, miejsce (np. sala)
-- i uwagi do kalendarza (np. zmiana sali). Uczeń widzi w kalendarzu wszystkie spotkania swojej grupy z datą,
-- także te, których materiały są jeszcze ukryte (wtedy bez tematu). Bez danych osobowych.
alter table qkolo.spotkania
  add column godz_od time,
  add column godz_do time,
  add column miejsce text not null default '',
  add column uwagi   text not null default '';
