// Ustawienia nowej strony głównej QUOZ. Jedno miejsce na decyzje, które mogą się jeszcze zmienić.
window.STRONA = {
  kolokwium: false,                  // true: w dziale „Do nauki i na zajęcia” widać Kolokwium (decyzja właściciela z 2027-01-02: niewidoczne z wejścia na quoz.pl)
  fiszki: '../fiszki/',              // adres Fiszek dla uczestników; po wyborze poddomeny wystarczy wpisać ją tutaj
  test: '../../test/',               // adres Kolokwium
  matura: 'https://qmatura.pl/',     // strona kursu, osobny serwis
  // Scena na początku strony. Zdjęcie zmienia się tylko po dotknięciu kafelka. Która scena wita gości, mówi kalendarz:
  // pierwszy wpis, w którego okresie (miesiąc-dzień) mieści się dzisiejsza data; bez wpisu „dom” ze zdjęciem domyślnym.
  kalendarz: [
    { od: '01-02', do: '01-22', kafelek: 'dom', foto: 'dziadek', opis: 'Dzień Babci i Dziadka: dziadkowie kontra wnuki.' },
    { od: '05-15', do: '09-15', kafelek: 'wesele' }
  ]
};
