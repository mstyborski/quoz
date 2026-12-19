-- Q Impreza: powiadomienia gospodarza przez WhatsApp (CallMeBot), prośba właściciela z 2026-12-19.
-- Nowe dane osobowe: numer telefonu gospodarza i jego klucz CallMeBot (do 3 par). Potrzebne wyłącznie do wysłania
-- gospodarzowi wiadomości o odpowiedzi gościa; klucz nie wraca do przeglądarki, dane znikają razem z wydarzeniem (usun_po).
alter table qimpreza.wydarzenia add column whatsapp jsonb not null default '[]';
