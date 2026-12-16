-- Q Test: link ogólny (…/quoz/test/ bez ?t=). Domyślnie nie prowadzi do żadnego testu; prowadzący może wskazać w panelu
-- swój test („Więcej → Pokaż pod linkiem ogólnym”). Najwyżej jeden test naraz pilnuje częściowy indeks unikalny.
-- Bez danych osobowych.

alter table qtest.testy add column ogolny boolean not null default false;
create unique index testy_jeden_ogolny on qtest.testy ((true)) where ogolny;
