/* Google Analytics, only after the visitor agrees. Until then nothing is loaded from Google and no cookie is set.
   GA_ID empty = the whole thing is off (no banner). */
(function () {
  var GA_ID = 'G-32JJ69DRZW', KEY = 'palgi-analytics', en = document.documentElement.lang === 'en';
  var local = /^(localhost|127\.|192\.168\.|10\.)/.test(location.hostname);   // previews: show the banner, never send data
  if (!GA_ID && !local) return;
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var on = false;
  function load() {
    if (on || local) return;
    on = true;
    window['ga-disable-' + GA_ID] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  function stop() {
    on = false;
    window['ga-disable-' + GA_ID] = true;
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (n.indexOf('_ga') === 0) ['', '; domain=.' + location.hostname].forEach(function (d) { document.cookie = n + '=; max-age=0; path=/' + d; });
    });
  }
  // WhatsApp clicks: which page brings inquiries. No message text is sent.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="wa.me"]');
    if (a && on) gtag('event', 'whatsapp_click', { page_path: location.pathname });
  });
  var T = en
    ? { t: 'May I use Google Analytics to see which pages are useful? It uses cookies. The site works the same either way.', y: 'Allow', n: 'No thanks', p: 'Privacy policy', u: '/en/privacy/', l: 'Analytics choice' }
    : { t: 'אפשר להשתמש ב-Google Analytics כדי לראות אילו עמודים עוזרים? זה כולל עוגיות. האתר עובד אותו דבר גם בלי זה.', y: 'מאשרים', n: 'לא תודה', p: 'מדיניות פרטיות', u: '/privacy.html', l: 'בחירה לגבי סטטיסטיקה' };
  var box;
  function ask() {
    if (box) return;
    box = document.createElement('section');
    box.className = 'consent'; box.setAttribute('aria-label', T.l);
    box.innerHTML = '<p>' + T.t + ' <a href="' + T.u + '">' + T.p + '</a></p><div><button type="button" data-v="yes">' + T.y + '</button><button type="button" data-v="no">' + T.n + '</button></div>';
    box.addEventListener('click', function (e) {
      var v = e.target.getAttribute && e.target.getAttribute('data-v');
      if (!v) return;
      set(v); if (v === 'yes') load(); else stop();
      box.remove(); box = null;
    });
    document.body.appendChild(box);
  }
  var css = document.createElement('style');
  css.textContent = '.consent{position:fixed;z-index:60;inset:auto 0.75rem calc(0.75rem + env(safe-area-inset-bottom)) 0.75rem;max-width:30rem;margin-inline:auto;box-sizing:border-box;padding:0.9rem 1rem;border:1px solid #85603f;border-radius:8px;background:#fff;color:#1f1434;font-size:0.9375rem;line-height:1.5;box-shadow:0 8px 30px rgb(17 10 31/0.25)}'
    + '.consent p{margin:0 0 0.7rem;font-size:inherit}.consent a{color:#3a2168;text-decoration:underline}.consent div{display:flex;gap:0.6rem}'
    + '.consent button{flex:1;min-height:2.75rem;border:1px solid #2a1a45;border-radius:6px;background:#fff;color:#2a1a45;font:inherit;font-weight:700;cursor:pointer}'
    + '.consent :focus-visible{outline:2px solid #85603f;outline-offset:2px}';
  document.head.appendChild(css);
  function start() {
    var v = get();
    if (v === 'yes') load(); else if (v !== 'no') ask();
    document.querySelectorAll('[data-consent-open]').forEach(function (b) { b.hidden = false; b.addEventListener('click', ask); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
