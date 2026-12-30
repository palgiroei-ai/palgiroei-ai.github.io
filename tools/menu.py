"""The site menu, shared by the home page, the generated pages and the legal pages."""
HEAD = '<link rel="stylesheet" href="/menu.css?v=4">\n<script src="/menu.js?v=2" defer></script>\n<script src="/consent.js?v=1" defer></script>'
_lang = lambda u, en: (f'<a class="lang-btn" href="{u}" lang="en" hreflang="en" dir="ltr" aria-label="English site">EN</a>' if en
                       else f'<a class="lang-btn" href="{u}" lang="he" hreflang="he" dir="rtl">עברית</a>')
_burger = lambda label: (f'<button class="menu-btn" type="button" aria-haspopup="dialog" aria-controls="site-menu" aria-label="{label}">'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>')
def button(en="/en/"):      # Hebrew top bar; en = the matching English page
    return _lang(en, True) + "\n          " + _burger("תפריט")
def button_en(he="/"):      # English top bar; he = the matching Hebrew page
    return _lang(he, False) + "\n          " + _burger("Menu")
LINKS = [("/", "דף הבית"), ("/online-coaching/", "אימון מרחוק"), ("/climbing-coach/", "אימון תחרותי"),
         ("/climbing-technique/", "שיעורי טכניקה"), ("/climbing-physiotherapy/", "פיזיותרפיה"), ("/climbing-for-kids/", "להורים"), ("/articles/", "מאמרים")]
_main = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in LINKS)
def dialog(en="/en/"):
    return f'''<dialog class="menu" id="site-menu" aria-label="תפריט האתר">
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
    <a class="menu__en" href="{en}" lang="en" hreflang="en" dir="ltr">Switch to English</a>
  </div>
</dialog>'''

LINKS_EN = [("/en/", "Home"), ("/en/online-coaching/", "Online coaching"), ("/en/talks/", "Talks and lectures"), ("/en/climbing-for-kids/", "For parents"), ("/en/articles/", "Articles")]
_main_en = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in LINKS_EN)
def dialog_en(he="/"):
    return f'''<dialog class="menu" id="site-menu" aria-label="Site menu">
  <div class="menu__in">
    <div class="menu__top">
      <a href="/en/" aria-label="PalgiTraining, home"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt=""></a>
      <button class="menu__close" type="button" aria-label="Close menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
    <nav aria-label="Site pages"><ul class="menu__main">
{_main_en}
    </ul></nav>
    <nav class="menu__sub" aria-label="Athlete login">
      <p>Athlete login</p>
      <a href="https://app.palgitraining.com">PalgiTraining</a>
    </nav>
    <a class="menu__wa" href="https://wa.me/972507721477">Message me on WhatsApp</a>
    <a class="menu__en" href="{he}" lang="he" hreflang="he" dir="rtl">מעבר לעברית</a>
  </div>
</dialog>'''
