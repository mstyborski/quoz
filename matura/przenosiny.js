// Q Matura: przeprowadzka ze starego adresu (mstyborski.github.io/quoz/matura/) na app.qmatura.pl.
// NOWY pusty = nic się nie dzieje. Wpisanie adresu włącza przekierowanie (decyzja właściciela z 2026-12-23: 2 stycznia 2027).
// Stary adres: czeka, aż wyniki ucznia trafią na serwer, sprawdza, czy nowy adres odpowiada, i dopiero wtedy przenosi.
//   Pamięć przeglądarki jest osobna dla każdego adresu, więc kod ucznia, ustawienia i zakreślenia jadą we fragmencie adresu
//   (po znaku #, nie trafia do serwera ani do dziennika). PIN-ów i loginów prowadzących nie przenosimy.
// Aplikacja otwarta z ikony nie może sama zmienić swojego adresu: uczeń dostaje wiadomość z kodem, a stara ikona dalej działa.
// Nowy adres: przyjmuje dane tylko od starej strony i nie nadpisuje tego, co już zapisano; bez pewności nadawcy wstawia jedynie kod do pola logowania.
(function () {
  'use strict';
  var NOWY = '';
  var KLUCZE = /^(qm_(code|set|polecRef|polecTs|rm_seen|t_def|ank_[A-Z0-9]+|rd_[A-Z0-9]+|hl_[\w-]+)|quoz_haptyka)$/;
  var get = function (k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } };
  var KOD = /^[A-Z0-9]{6,12}$/;

  // ---- nowy adres: przyjęcie danych ----
  var m = location.hash.match(/^#przenosiny=([\w-]+)$/);
  if (m) {
    var d = null;
    try { d = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(m[1].replace(/-/g, '+').replace(/_/g, '/')), function (c) { return c.charCodeAt(0); }))); } catch (e) {}
    var h = d && typeof d.h === 'string' && /^#/.test(d.h) ? d.h : '', q = location.search, dane = d && d.d && typeof d.d === 'object' ? d.d : {}, kod = String(dane.qm_code || '');
    var stara = /^https:\/\/mstyborski\.github\.io\//.test(document.referrer);
    if (KOD.test(kod) && stara && (!get('qm_code') || get('qm_code') === kod)) {
      Object.keys(dane).forEach(function (k) { try { if (KLUCZE.test(k) && typeof dane[k] === 'string' && localStorage.getItem(k) === null) localStorage.setItem(k, dane[k]); } catch (e) {} });
    } else if (KOD.test(kod) && !get('qm_code') && !/[?&]k=/.test(q)) q += (q ? '&' : '?') + 'k=' + kod;
    history.replaceState(null, '', location.pathname + q + h);
  }

  // ---- stary adres: przekierowanie ----
  var KAT = '/quoz/matura/';
  if (!NOWY || location.hostname !== 'mstyborski.github.io' || location.pathname.indexOf(KAT) !== 0) return;
  try { if (window.top !== window.self) return; } catch (e) { return; }   // animacja w oknie aplikacji: przenosi się cała strona
  var sciezka = location.pathname.slice(KAT.length).replace(/^index\.html$/, ''), start = sciezka === '';

  function cel() {
    var u = NOWY + sciezka + location.search, h = location.hash;
    if (/^proba\//.test(sciezka)) return u + (h || (get('qm_proba_klucz') ? '#' + get('qm_proba_klucz') : ''));   // klucz prośby o dostęp
    if (!start || /^#(admin|podglad)/.test(h) || !get('qm_code')) return u + h;
    var d = {};
    for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (KLUCZE.test(k)) d[k] = localStorage.getItem(k); }
    var b = new TextEncoder().encode(JSON.stringify({ h: h, d: d })), s = '';
    for (var j = 0; j < b.length; j++) s += String.fromCharCode(b[j]);
    return u + '#przenosiny=' + btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function wyslane() { try { return !JSON.parse(get('qm_q_' + get('qm_code')) || '[]').length; } catch (e) { return true; } }
  function wolne() { return !start || (wyslane() && !(document.body && document.body.dataset.zadanie)); }

  var ikona = navigator.standalone === true || (window.matchMedia && matchMedia('(display-mode: standalone)').matches);
  function wiadomosc() {
    if (document.getElementById('przen')) return;
    var kod = get('qm_code'), e = document.createElement('div');
    e.id = 'przen'; e.setAttribute('role', 'dialog'); e.setAttribute('aria-modal', 'true'); e.setAttribute('aria-labelledby', 'przh');
    e.style.cssText = 'position:fixed;inset:0;z-index:200;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;padding:16px';
    e.innerHTML = '<div style="background:var(--card,#fff);color:var(--ink,#1c2526);border-radius:16px;padding:20px;max-width:420px;max-height:100%;overflow:auto;box-sizing:border-box">' +
      '<h2 id="przh" style="margin:0 0 8px">Q Matura ma nowy adres</h2>' +
      '<p style="margin:0 0 10px">Otwórz w przeglądarce <b>app.qmatura.pl</b>, zaloguj się swoim kodem i dodaj Q Maturę do ekranu jeszcze raz. Potem możesz usunąć starą ikonę.</p>' +
      (KOD.test(kod) ? '<p style="margin:0 0 10px">Twój kod: <b style="letter-spacing:.08em;user-select:all;-webkit-user-select:all">' + kod + '</b></p>' : '') +
      '<p style="margin:0 0 14px">Wyniki są zapisane na serwerze, więc zobaczysz je także pod nowym adresem.</p>' +
      '<button class="btn" id="przo" style="width:100%">Otwórz nowy adres</button><button class="btn sec" id="przp" style="width:100%;margin-top:8px">Później</button></div>';
    document.body.appendChild(e);
    document.getElementById('przo').onclick = function () { location.href = cel(); };
    document.getElementById('przp').onclick = function () { e.remove(); };
    document.getElementById('przo').focus();
  }

  // nowy adres musi odpowiadać (np. telefon bez sieci albo DNS jeszcze bez zmian: zostajemy tutaj)
  var stop = false;
  fetch(NOWY + 'favicon.svg', { mode: 'no-cors', cache: 'no-store' }).then(function () {
    (function sprawdz() {
      if (stop) return;
      if (wolne()) { stop = true; if (!ikona || !start) return location.replace(cel()); return document.body ? wiadomosc() : document.addEventListener('DOMContentLoaded', wiadomosc); }
      setTimeout(sprawdz, 500);
    })();
  }).catch(function () {});
})();
