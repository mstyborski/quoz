// QUOZ: logowanie przez konto Google, Apple albo link z wiadomości e-mail (Supabase Auth), bez zewnętrznych bibliotek.
// Strona dostaje od serwera modułu adres Supabase Auth i klucz publiczny (GET ?action=config → auth: {url, key, p}).
// Przepływ PKCE: przed wyjściem do Google lub Apple zapisujemy w przeglądarce losowy weryfikator, a po powrocie
// (adres z ?code=…) wymieniamy kod na token dostępu. Token trafia jednorazowo do serwera modułu, który sam sprawdza
// go w Supabase Auth i odpowiada danymi ucznia. Sesji Supabase nie przechowujemy: po użyciu token jest unieważniany.
// Wiadomość e-mail zawiera link i kod (szablon „Magic Link” w Supabase), więc logowanie działa także wtedy,
// gdy link otwiera się w innej przeglądarce niż aplikacja (np. aplikacja zainstalowana na ekranie początkowym iPhone'a).
(function () {
  var KEY = 'quoz_auth', TTL = 3600e3, C = null;
  function b64u(buf) { var s = '', a = new Uint8Array(buf); for (var i = 0; i < a.length; i++) s += String.fromCharCode(a[i]); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function pkce() {
    var v = b64u(crypto.getRandomValues(new Uint8Array(48)));
    return crypto.subtle.digest('SHA-256', new TextEncoder().encode(v)).then(function (h) { return { v: v, c: b64u(h) }; });
  }
  function back() { return location.origin + location.pathname.replace(/index\.html$/, ''); }
  function put(o) { o.t = Date.now(); try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { } }
  function get() { try { var o = JSON.parse(localStorage.getItem(KEY) || 'null'); return o && Date.now() - o.t < TTL ? o : null; } catch (e) { return null; } }
  function drop() { try { localStorage.removeItem(KEY); } catch (e) { } }
  function api(path, body, token) {
    var h = { apikey: C.key, 'Content-Type': 'application/json' }; if (token) h.Authorization = 'Bearer ' + token;
    return fetch(C.url + '/auth/v1/' + path, { method: 'POST', headers: h, body: JSON.stringify(body || {}) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw new Error(msg(j)); return j; }); });
  }
  // Komunikaty Supabase Auth po polsku (najczęstsze przypadki); resztę zastępuje ogólny opis.
  function msg(j) {
    var s = String((j && (j.error_description || j.msg || j.message || j.error)) || '');
    if (/rate|seconds|too many/i.test(s)) return 'Wysłaliśmy już wiadomość. Następną można wysłać za chwilę.';
    if (/expired|invalid/i.test(s)) return 'Kod lub link wygasł albo jest nieprawidłowy. Poproś o nową wiadomość.';
    if (/email/i.test(s) && /valid|format/i.test(s)) return 'Sprawdź adres e-mail.';
    if (/not authorized|signups not allowed/i.test(s)) return 'Na ten adres nie możemy teraz wysłać wiadomości. Zaloguj się kodem od prowadzącego.';
    if (/cancel|denied|access_denied/i.test(s)) return 'Logowanie zostało przerwane.';
    return 'Logowanie się nie powiodło. Spróbuj ponownie albo zaloguj się kodem.';
  }
  function bye(token) { if (token) api('logout?scope=local', {}, token).catch(function () { }); }

  var ICON = {
    google: '<svg viewBox="0 0 48 48" width="20" height="20" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.6 5.4 2.7 13.3l7.9 6.1C12.5 13.7 17.8 9.5 24 9.5z"/><path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.3-4.6 6.9l7.4 5.7c4.3-4 6.9-9.9 6.9-17.1z"/><path fill="#FBBC05" d="M10.6 28.6c-.5-1.4-.8-3-.8-4.6s.3-3.2.8-4.6l-7.9-6.1C1 16.6 0 20.2 0 24s1 7.4 2.7 10.7l7.9-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.4-5.7c-2.1 1.4-4.8 2.3-8.5 2.3-6.2 0-11.5-4.2-13.4-9.9l-7.9 6.1C6.6 42.6 14.6 48 24 48z"/></svg>',
    apple: '<svg viewBox="0 0 384 512" width="18" height="20" aria-hidden="true"><path fill="currentColor" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>',
    email: '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M3 6h18v12H3z M3 7l9 6 9-6"/></svg>'
  };
  var NAME = { google: 'Google', apple: 'Apple', email: 'e-mail' };

  window.QKonto = {
    NAME: NAME, ICON: ICON,
    init: function (cfg) { C = cfg && cfg.url && cfg.key ? { url: String(cfg.url).replace(/\/+$/, ''), key: cfg.key, p: cfg.p || [] } : null; return !!C; },
    providers: function () { return C ? C.p.slice() : []; },
    // Przyciski w kolejności: Google, Apple, e-mail. Wygląd przycisków Google i Apple zgodny z wytycznymi obu firm
    // (biały z kolorowym „G”, czarny z jabłkiem; w trybie nocnym Apple biały).
    buttons: function (mode) {
      var T = mode === 'link' ? { google: 'Połącz z kontem Google', apple: 'Połącz z kontem Apple', email: 'Połącz z adresem e-mail' }
        : { google: 'Zaloguj się przez Google', apple: 'Zaloguj się przez Apple', email: 'Wyślij mi link na e-mail' };
      return this.providers().map(function (p) {
        return '<button type="button" class="qk-btn qk-' + p + '" data-qk="' + p + '">' + ICON[p] + '<span>' + T[p] + '</span></button>';
      }).join('');
    },
    // Wyjście do Google lub Apple. intent: 'login' albo 'link' (połączenie z kontem ucznia zalogowanego kodem).
    go: function (provider, intent) {
      if (!C) return Promise.reject(new Error('Logowanie przez konta jest wyłączone.'));
      return pkce().then(function (k) {
        put({ v: k.v, i: intent || 'login', p: provider });
        location.href = C.url + '/auth/v1/authorize?provider=' + encodeURIComponent(provider) + '&redirect_to=' + encodeURIComponent(back()) +
          '&code_challenge=' + k.c + '&code_challenge_method=s256';
      });
    },
    // Wiadomość z linkiem i kodem. create_user: konto w Supabase Auth powstaje przy pierwszym logowaniu;
    // dostęp do danych daje dopiero połączenie z uczniem na serwerze modułu.
    mail: function (email, intent) {
      if (!C) return Promise.reject(new Error('Logowanie przez e-mail jest wyłączone.'));
      var e = String(email || '').trim().toLowerCase();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return Promise.reject(new Error('Sprawdź adres e-mail.'));
      return pkce().then(function (k) {
        put({ v: k.v, i: intent || 'login', p: 'email', e: e });
        return api('otp?redirect_to=' + encodeURIComponent(back()), { email: e, create_user: true, code_challenge: k.c, code_challenge_method: 's256' });
      }).then(function () { return e; });
    },
    pending: function () { var o = get(); return o && o.p === 'email' && o.e ? { email: o.e, intent: o.i } : null; },
    // Kod z wiadomości wpisany ręcznie (6–10 cyfr, zależnie od ustawień Supabase).
    code: function (email, token) {
      var o = get() || {}, t = String(token || '').replace(/\D/g, '');
      if (t.length < 6) return Promise.reject(new Error('Kod z wiadomości ma co najmniej 6 cyfr.'));
      return api('verify', { type: 'email', email: email, token: t }).then(function (j) {
        drop(); if (!j.access_token) throw new Error(msg(j));
        return { token: j.access_token, via: 'email', intent: o.i || 'login' };
      });
    },
    // Powrót z Google, Apple albo z linku w wiadomości: zwraca obietnicę {token, via, intent} albo null, gdy to zwykłe wejście.
    back: function () {
      var q = new URLSearchParams(location.search), h = new URLSearchParams(location.hash.replace(/^#/, ''));
      var err = q.get('error_description') || q.get('error') || h.get('error_description') || (h.get('error') ? h.get('error') : '');
      var code = q.get('code');
      if (!code && !err) return null;
      ['code', 'error', 'error_code', 'error_description', 'state'].forEach(function (k) { q.delete(k); });
      history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : ''));
      var o = get();
      if (err) { drop(); return Promise.reject(new Error(msg({ error: err }))); }
      if (!C) return Promise.reject(new Error('Logowanie przez konta jest wyłączone.'));
      if (!o) return Promise.reject(new Error('Link otworzył się w innej przeglądarce niż aplikacja. Wpisz w aplikacji kod z wiadomości albo poproś o nową wiadomość.'));
      return api('token?grant_type=pkce', { auth_code: code, code_verifier: o.v }).then(function (j) {
        drop(); if (!j.access_token) throw new Error(msg(j));
        return { token: j.access_token, via: o.p, intent: o.i };
      });
    },
    done: bye, clear: drop
  };
})();
