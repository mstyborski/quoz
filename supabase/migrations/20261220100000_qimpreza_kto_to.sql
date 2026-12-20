-- Q Impreza: zabawa „Kto to?” (prośba właściciela z 2026-12-20). Gość wpisuje jedną mało znaną ciekawostkę o sobie
-- (para do dwóch, każda z imieniem osoby); z ciekawostek powstaje runda Quizu „zgadnij, kto to”.
-- Nowe dane osobowe: krótkie zdanie o sobie i imię, które gość sam podaje do zabawy; widzi je gospodarz, inni goście
-- dopiero w Quizie; znikają razem z gościem i z wydarzeniem (usun_po).
alter table qimpreza.wydarzenia add column kto_pyt boolean not null default false;
alter table qimpreza.goscie add column kto jsonb not null default '[]';
