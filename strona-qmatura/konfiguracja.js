// Q Matura – strona sprzedażowa: ustawienia w jednym miejscu.
// Po przeniesieniu strony na docelowy serwer zwykle wystarczy zmienić tylko ten plik.
window.QM_STRONA = {
  // true: pasek „Wersja robocza” i wyróżnienie miejsc do uzupełnienia; false: strona gotowa do publikacji
  robocza: true,

  // skórka strony: daltonizm (niebieska), stokrotki, japonia, misa, alhambra, nokturn (ciemna);
  // w wersji roboczej można ją podejrzeć adresem …/?skora=stokrotki
  skora: 'daltonizm',

  // cena regularna i promocyjna w złotych (liczby, np. 249 i 199); null = „do ustalenia”
  cena: null,
  cenaPromo: null,
  // ostatni dzień ceny promocyjnej w formacie RRRR-MM-DD; po tym dniu strona sama pokaże cenę regularną
  promoDo: '2027-02-07',

  // dostęp dla nauczycieli: cena dla ucznia z kodem nauczyciela i cena jednego miejsca w pakiecie (złote); null = do ustalenia
  cenaKod: null,
  cenaMiejsce: null,

  // adres strony płatności (np. Stripe Checkout albo własny endpoint po migracji); pusty = przycisk nieaktywny
  zakupUrl: '',
  // nowy adres tej strony, np. 'https://qmatura.pl/'; wpisany przekierowuje ze starego adresu na GitHub Pages, pusty = bez przekierowania
  nowyAdres: 'https://qmatura.pl/',
  // adres aplikacji, do którego prowadzi „Mam już dostęp”
  aplikacjaUrl: '../matura/',
  // adres kontaktowy pokazywany w stopce; pusty = miejsce do uzupełnienia
  kontakt: '',

  // termin matury z matematyki (poziom podstawowy) do odliczania dni
  matura: '2027-05-05T09:00:00+02:00',
  // koniec dostępu (tekst na stronie)
  dostepDo: '31 sierpnia 2027'
};
