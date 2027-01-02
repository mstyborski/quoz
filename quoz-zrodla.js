// Skąd przychodzą goście: dopisek ?z=miejsce w adresie z kodu QR albo linku (np. ?z=uczelnia) i kolejne etapy.
// Serwer (supabase/functions/qgra, type 'krok') dodaje jedynkę do dziennej sumy i nic więcej: bez identyfikatora, bez zapisu na urządzeniu,
// więc powrotów tej samej osoby nie rozpoznajemy. Bez dopisku źródłem jest „inne”. Fiszki i Kolokwium są poza tym pomiarem.
//   <script src="quoz-zrodla.js" data-krok="strona"> – liczy otwarcie strony; QZrodla.krok('wybor') – etap, raz na otwarcie strony.
(function () {
  var s = document.currentScript, u = new URL(location.href), z = (u.searchParams.get('z') || '').toLowerCase(), byly = {};
  if (!/^[a-z0-9][a-z0-9-]{1,29}$/.test(z)) z = '';
  if (u.searchParams.has('z')) { u.searchParams.delete('z'); history.replaceState(history.state, '', u.pathname + u.search + u.hash); }   // link skopiowany z paska nie przypisuje znajomych do plakatu
  function prow() { try { return !!(window.QNav && QNav.isHost()) || !!localStorage.getItem('quoz_prow'); } catch (e) { return false; } }
  function krok(k) {
    var api = (window.QUOZ_API || {}).gra; if (!api || byly[k] || prow()) return; byly[k] = 1;
    try { fetch(api, { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ type: 'krok', k: k, z: z }), keepalive: true }).catch(function () {}); } catch (e) { /* pomiar nigdy nie przeszkadza stronie */ }
  }
  window.QZrodla = { z: z, krok: krok };
  var n = performance.getEntriesByType && performance.getEntriesByType('navigation')[0], d = s && s.dataset.krok;
  if (d && !(n && n.type !== 'navigate')) addEventListener('DOMContentLoaded', function () { krok(d); });   // odświeżenie i „wstecz” nie są nowym wejściem
})();
