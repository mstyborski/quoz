-- Q Impreza: co gość przyniesie do jedzenia i powiadomienia gospodarza o odpowiedziach (prośba właściciela, 2026-12-18).
-- Dane osobowe: nowe pole gościa „jedzenie” (krótki opis potrawy, do 120 znaków) – potrzebne gospodarzowi do zaplanowania stołu;
-- inni goście widzą tylko listę potraw bez imion. Adres e-mail gospodarza do powiadomień (do 3 adresów) leży przy wydarzeniu
-- i znika razem z nim.
alter table qimpreza.goscie add column jedzenie text not null default '';
alter table qimpreza.wydarzenia
  add column jedzenie_pyt  boolean not null default false,   -- pytać gości, co przyniosą do jedzenia
  add column jedzenie_podp text[]  not null default '{}',    -- podpowiedzi potraw od gospodarza
  add column powiadom      text    not null default '';      -- adresy e-mail gospodarza (po przecinku) do powiadomień o odpowiedziach
