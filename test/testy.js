// Q Test: rejestr testów (skoroszytów). Każdy skoroszyt to osobny test w bazie QUOZ (…/functions/v1/qtest/<skrót>) z własnym linkiem:
//   uczestnik: https://mstyborski.github.io/quoz/test/?t=SKRÓT
//   prowadzący: https://mstyborski.github.io/quoz/test/?t=SKRÓT#host
// Link bez ?t= prowadzi do testu domyślnego (QUOZ_API.test w quoz-config.js, obecnie ARiZ).
// bezAlbumu: true – formularz bez numeru albumu (uczniowie), identyfikatorem jest imię i nazwisko.
// pary: true – pytania parzyste (uzasadnienia) otwierają się po odpowiedzi w poprzednim, a wynik potem się blokuje.
// Nowy wpis: skrót z małych liter i cyfr (bez polskich znaków), pełna nazwa i adres testu w bazie (skrót na końcu adresu).
// Instrukcja zakładania skoroszytu dla nowego przedmiotu: panel prowadzącego → „Testy i nowy przedmiot”, albo test/README.md.
window.QTESTY = {
  // rr2: { n: 'Równania różniczkowe 2', url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qtest/rr2' },
  kolosp: { n: 'Kółko olimpijskie SP – test wejścia', url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qtest/kolosp', bezAlbumu: true, pary: true },
  kolospp: { n: 'Kółko olimpijskie SPP – test wejścia', url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qtest/kolospp', bezAlbumu: true, pary: true },
  klasa2: { n: 'Matematyka – klasa 2', url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qtest/klasa2', bezAlbumu: true },
};
