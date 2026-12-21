-- Q Matura: oznaczenie ucznia (np. „Próba FB” dla uczestników dostępu próbnego) i data, do której działa dostęp.
-- etykieta: krótki napis prowadzącego, widoczny w panelu i w raporcie; pusty = bez oznaczenia. Nie jest daną osobową.
-- dostep_do: ostatni dzień (czasu warszawskiego), w którym uczeń może się zalogować i wysyłać wyniki; null = bez terminu.
-- Po tym dniu serwer odmawia logowania tak jak przy wyłączonym uczniu; konto i rozwiązania zostają, a prowadzący może
-- przedłużyć dostęp albo usunąć ucznia. Kolumna posłuży też później do pakietów płatnych z datą ważności.
alter table qmatura.uczniowie
  add column etykieta text not null default '',
  add column dostep_do date;
create index uczniowie_etykieta on qmatura.uczniowie (etykieta) where etykieta <> '';
