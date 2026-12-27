"""The site menu, shared by the home page, the generated pages and the legal pages."""
HEAD = '<link rel="stylesheet" href="/menu.css?v=3">\n<script src="/menu.js?v=1" defer></script>\n<script src="/consent.js?v=1" defer></script>'
BUTTON = ('<a class="lang-btn" href="/en/" lang="en" hreflang="en" dir="ltr" aria-label="English site">EN</a>'
          '<button class="menu-btn" type="button" aria-haspopup="dialog" aria-controls="site-menu" aria-label="תפריט">'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>')
LINKS = [("/", "דף הבית"), ("/online-coaching/", "אימון מרחוק"), ("/climbing-coach/", "אימון תחרותי"),
         ("/climbing-technique/", "שיעורי טכניקה"), ("/climbing-physiotherapy/", "פיזיותרפיה"), ("/articles/", "מאמרים")]
_main = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in LINKS)
DIALOG = f'''<dialog class="menu" id="site-menu" aria-label="תפריט האתר">
  <div class="menu__in">
    <div class="menu__top">
      <a href="/" aria-label="PalgiTraining, לדף הבית"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt=""></a>
      <button class="menu__close" type="button" aria-label="סגירת התפריט"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
    <nav aria-label="עמודי האתר"><ul class="menu__main">
{_main}
    </ul></nav>
    <nav class="menu__sub" aria-label="כניסה לספורטאים">
      <p>כניסה לספורטאים</p>
      <a href="https://app.palgitraining.com">PalgiTraining</a>
      <a href="/Climbing-Academy/">האקדמיה</a>
    </nav>
    <a class="menu__wa" href="https://wa.me/972507721477">כתבו לי בוואטסאפ</a>
    <a class="menu__en" href="/en/" lang="en" hreflang="en" dir="ltr">Switch to English</a>
  </div>
</dialog>'''
