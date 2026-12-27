"""Builds the service pages (HE), the English page, sitemap.xml and robots.txt, and refreshes the JSON-LD in index.html.
Run: python3 tools/build-pages.py   (from the repo root). Edit the texts here, not the generated files.
Facts only: everything here already appears on the site or was approved by Roei. No prices, no promises of results."""
import menu
import datetime, html, json, os, re, sys
import urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from articles import ARTICLES, FEATURED
ARTICLES = {k: v for k, v in ARTICLES.items() if not v.get("draft")}

SITE = "https://palgitraining.com"
TODAY = datetime.date.today().isoformat()
WA = "https://wa.me/972507721477"
SAME_AS = [
    "https://www.instagram.com/palgi.roei/",
    "https://www.facebook.com/palgiroei/",
    "https://climbingcoaches.com/listing/roei-palgi-palgitraining/",
]

PERSON = {
    "@type": "Person", "@id": SITE + "/#roei",
    "name": "רועי פלגי", "alternateName": "Roei Palgi",
    "url": SITE + "/", "image": SITE + "/assets/about.webp",
    "jobTitle": ["מאמן טיפוס תחרותי", "פיזיותרפיסט"],
    "description": "מאמן טיפוס תחרותי, פיזיותרפיסט והמאמן הראשי באקדמיית הטיפוס של וינגייט.",
    "knowsAbout": ["טיפוס ספורטיבי", "בולדרינג", "אימון טיפוס תחרותי", "טכניקת טיפוס", "אימון כוח למטפסים", "פיזיותרפיה למטפסים"],
    "knowsLanguage": ["he", "en"],
    "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                      "name": "רישיון פיזיותרפיסט, משרד הבריאות", "identifier": "10-169471"},
    "worksFor": {"@id": SITE + "/#business"}, "sameAs": SAME_AS,
}

PAGES = {}
PAGES["climbing-coach"] = dict(
    nav="אימון תחרותי", img="svc-comp.webp", w=1000, h=666, alt="רועי ומטפס בוחנים ניסיון בטלפון במתחם תחרות בינלאומית", credit="",
    title="מאמן טיפוס תחרותי: ליווי אישי לתחרויות | רועי פלגי",
    desc="מאמן טיפוס תחרותי עם יותר מ-10 שנות ניסיון. תכנון עונה, תוכנית אימון אישית וליווי בתחרויות בולדר והובלה בארץ ובחו״ל, לספורטאיות ולספורטאים.",
    h1="מאמן טיפוס תחרותי",
    lead="ליווי צמוד שמחבר תכנון עונה, אימונים יומיומיים והכנה מדויקת לתחרויות.",
    body="""
<p>אני רועי פלגי, מאמן טיפוס תחרותי, פיזיותרפיסט והמאמן הראשי באקדמיית הטיפוס של וינגייט. אני מאמן ספורטאיות וספורטאים תחרותיים, בהם חברי וחברות נבחרת ישראל, ומלווה אותם באימונים ובתחרויות בארץ ובעולם.</p>
<section class="band band--sand">
<h2>מה כולל אימון טיפוס תחרותי</h2>
<ul class="cards cards--even">
  <li><strong>תכנון עונה</strong>התוכנית נבנית לאחור מתחרויות היעד, עם תקופות של עומס, חידוד והתאוששות.</li>
  <li><strong>תוכנית אישית</strong>אימוני קיר, כוח ואצבעות לפי הרמה, הלו״ז והגוף של כל ספורטאי.</li>
  <li><strong>ליווי בתחרויות</strong>טקטיקה, ניהול ניסיונות וראש שקט ברגע האמת, בארץ ובחו״ל.</li>
  <li><strong>מעטפת</strong>קשר פתוח עם ההורים, וליווי תזונתי ופסיכולוגי.</li>
</ul>
</section>
<section class="band band--dark band--next">
<h2>הניסיון שלי</h2>
<ul class="nums">
  <li><strong>+10</strong>שנות אימון תחרותי</li>
  <li><strong>+70</strong>ספורטאיות וספורטאי הישג</li>
  <li><strong>+40</strong>משלחות בינלאומיות בהובלתי כמאמן ראשי</li>
  <li><strong>+60</strong>פודיומים ארציים של ספורטאים שאימנתי</li>
  <li><strong>+25</strong>גמרים בינלאומיים של ספורטאים שאימנתי</li>
</ul>
</section>""",
    faq=[("למי מתאים אימון טיפוס תחרותי?", "לספורטאיות ולספורטאים שמתחרים או רוצים להתחיל להתחרות, מנוער ועד בוגרים. בשיחת ההיכרות מגדירים מטרות ומעריכים את נקודת הפתיחה."),
         ("באילו מקצועות טיפוס מתמקד האימון?", "האימון נבנה סביב תחרויות היעד של כל ספורטאי, בעיקר בולדר והובלה."),
         ("האם ספורטאים מתחת לגיל 18 יכולים להתאמן?", "כן, בהסכמת הורה או אפוטרופוס. אני שומר על קשר פתוח עם ההורים לאורך הדרך.")])

PAGES["online-coaching"] = dict(
    nav="אימון מרחוק", img="svc-remote.webp", w=1000, h=1000, alt="רועי מצלם בטלפון על חצובה בתחרות", credit="",
    title="תוכנית אימון טיפוס אישית וליווי אונליין | רועי פלגי",
    desc="תוכנית אימון טיפוס אישית עם ליווי אונליין של מאמן טיפוס ופיזיותרפיסט: אפליקציה עם התוכנית והמעקב, ניתוח וידאו וזמינות לשאלות בוואטסאפ.",
    h1="תוכנית אימון טיפוס וליווי אונליין",
    lead="מאמן של חברי וחברות נבחרת ישראל, שהוא גם פיזיותרפיסט. תוכנית שנבנית סביבכם ומשתנה לפי מה שקורה באימונים, בכל מקום בארץ ובכל קיר.",
    photo_in_body=True, cta="לשיחת היכרות בוואטסאפ", wa="היי רועי, אשמח לשמוע על ליווי אונליין", ask="ספרו לי מה המטרה הבאה שלכם.",
    body="""
<section class="band band--dark">
<h2>ככה זה נראה</h2>
<div class="shots" tabindex="0" role="group" aria-label="צילומי מסך מהאפליקציה">
<figure><img src="/assets/app-plan.webp" alt="מסך התוכנית השבועית באפליקציה" width="780" height="852"><figcaption><strong>התוכנית שלכם</strong>מה עושים השבוע, כמה ובאיזו רמה, עם הערות ממני.</figcaption></figure>
<figure><img src="/assets/app-home.webp" alt="מסך הבית: כמה אימונים בוצעו השבוע" width="780" height="852"><figcaption><strong>השבוע שלכם</strong>מתאמנים מתי שנוח, מסמנים מה עשיתם ורואים מה נשאר.</figcaption></figure>
<figure><img src="/assets/app-chat.webp" alt="צ׳אט עם רועי באפליקציה" width="780" height="852"><figcaption><strong>אני בצד השני</strong>קורא את התיעוד, עונה ומעדכן את האימון הבא.</figcaption></figure>
</div>
<p class="note">הצילומים מהאפליקציה, עם נתונים לדוגמה.</p>
</section>
<h2>למי זה מתאים</h2>
<ul class="ticks">
<li>תקועים באותו דירוג ולא בטוחים על מה לעבוד.</li>
<li>מתאמנים הרבה, אבל בלי תוכנית.</li>
<li>חוזרים לטפס אחרי פציעה ורוצים לעלות בעומס בהדרגה.</li>
<li>מתכוננים לתחרות או לפרויקט.</li>
<li>גרים רחוק ממאמן או מאמנת, או מתאמנים בשעות לא קבועות.</li>
</ul>
<section class="band band--sand">
<h2>מה כלול</h2>
<ul class="cards">
<li><strong>תוכנית אישית</strong>טיפוס, כוח, אצבעות ומוביליטי, לפי המטרה, הציוד והזמן שלכם.</li>
<li><strong>אפליקציה</strong>התוכנית, התיעוד והמעקב במקום אחד.</li>
<li><strong>ניתוח וידאו</strong>שולחים ניסיון או תרגיל ומקבלים פידבק.</li>
<li><strong>קשר איתי</strong>שאלות והתאמות לאורך הדרך.</li>
<li><strong>עין של פיזיותרפיסט</strong>אם מופיע כאב, מתאימים את התוכנית.</li>
</ul>
</section>
<h2>מה כותבים לי</h2>
<p class="note">מתוך הודעות שקיבלתי לאורך השנים, במילים המקוריות. חלקן קוצרו.</p>
<figure class="big"><blockquote>חייב להתלהב על עצמי קצת, <bdi dir="ltr">7a</bdi> ל־<bdi dir="ltr">7c+</bdi> בשנה. חייב לומר תודה על הכל... לא היה קורה בלעדיך.</blockquote><figcaption>מתאמן אחרי שנה של תוכניות ואימונים אישיים</figcaption></figure>
<h3 id="fb-progress">התקדמות על הקיר</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-progress">
<li class="q"><blockquote>הגעתי ליכולות שלא דמיינתי שיש בי, בטח לא כל כך מהר ולא בגילי. והכל בכיף ועם מוטיבציה.</blockquote><p>מתאמן</p></li>
<li class="q"><blockquote>לא דמיינתי שאני אהיה ברמה של לחבר 7c ובטח לא שאחשוב שאפשרי לסגור אותו</blockquote><p>מתאמן בתוכנית אישית</p></li>
<li class="q"><blockquote>התכנית אש אחי! אני דיי בשוק כמה מהר אני משתפר בהובלה</blockquote><p>מתאמן בתוכנית אישית</p></li>
<li class="q"><blockquote>היה ממש מרגש, שנים אני מפנטז לעלות אותו והצלחתי בנסיון שלישי</blockquote><p>מתאמן, על מסלול בסלע</p></li>
<li class="q"><blockquote>הצלחתי לסגור כמה וכמה מסלולים שכבר ניסיתי בעבר ולא הצלחתי</blockquote><p>ספורטאי תחרותי</p></li>
</ul>
<h3 id="fb-strength">מתחזקים</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-strength">
<li class="q"><blockquote>ובאמת מרגיש שהתחזקתי בטירוף, אני ממש מרוצה מהתוכנית</blockquote><p>מתאמן בתוכנית אישית</p></li>
<li class="q"><blockquote>זו התקופה הכי חזקה שהייתה לי לדעתי</blockquote><p>מתאמנת בתוכנית אישית</p></li>
<li class="q"><blockquote>הרגשתי חזקה בטירוף... לפני חודש וחצי לא הצלחתי כלום והיום סגרתי איזה 4 מסלולים שממש התקשיתי עליהם</blockquote><p>מתאמנת</p></li>
<li class="q"><blockquote>מרגיש שכל התרגילים בשליטה ובשיפור ביחס לפעמים קודמות</blockquote><p>מתאמן אונליין</p></li>
</ul>
<div class="gain"><table class="stat"><caption>מתאמנת אחת, שלושה מבחני כוח</caption>
<thead><tr><th scope="col">מבחן</th><th scope="col">ראשון</th><th scope="col">שני</th><th scope="col">שלישי</th></tr></thead>
<tbody><tr><th scope="row">מקסימום מתח</th><td>כמעט 6</td><td>10</td><td>13.5</td></tr>
<tr><th scope="row">מתח עם 7.5 ק״ג</th><td>1</td><td>3</td><td>4.5</td></tr>
<tr><th scope="row">תלייה על 25 מ״מ</th><td>17 שנ׳</td><td>27 שנ׳</td><td>42 שנ׳</td></tr></tbody></table>
<p>ובהמשך כתבה: <strong>״הצלחתי גם 17.5 ק״ג במתח, זה לא חשבתי שזה יקרה״</strong></p>
<p class="note">תוצאות של מתאמנת אחת. הקצב שונה מאדם לאדם.</p></div>
<h3 id="fb-support">הליווי</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-support">
<li class="q"><blockquote>תשמע אני חייב להודות לך על הזמינות וההשקעה... מתאר לעצמי כמה עומס יש לך ועדיין מרגיש שאני מקבל יחס אישי כאילו אני המתאמן היחיד שלך</blockquote><p>מתאמן</p></li>
<li class="q"><blockquote>רועי! זאת התוכנית הכי יסודית שקיבלתי בחיים שלי, תענוג</blockquote><p>מתאמן בתוכנית אישית</p></li>
<li class="q"><blockquote>תודה על הפידבק. המהירות והיסודיות שלך מדהימות.</blockquote><p>מתאמן אונליין, אחרי סיכום שבוע</p></li>
<li class="q"><blockquote>אתה לא נחת לרגע, תמיד מכיל, מייעץ, מלווה, תומך עם אמונה מלאה ב[ו] ובדרך.</blockquote><p>אמא של ספורטאי תחרותי</p></li>
<li class="q"><blockquote>אתה אדם נדיר, מקור לעוצמה ורוגע, מלא ברגישות ואכפתיות יחד עם מקצועיות מעוררת השראה.</blockquote><p>אמא של ספורטאי תחרותי</p></li>
<li class="q"><blockquote>אני מרגיש שממש השתפרתי בפאן המנטלי וזה עוזר לי הרבה.</blockquote><p>ספורטאי תחרותי</p></li>
</ul>
<section class="band band--lilac">
<div class="split">
<div><h2>איך מתחילים</h2>
<ol class="steps"><li><strong>שיחת היכרות:</strong> מטרות, ניסיון, ציוד וזמן פנוי.</li><li><strong>תוכנית ראשונה</strong> באפליקציה.</li><li><strong>מתאמנים ומתעדים,</strong> ואני מתאים תוך כדי.</li></ol></div>
<figure><img src="/assets/svc-remote.webp" loading="lazy" alt="רועי מצלם בתחרות" width="1000" height="1000"></figure>
</div>
</section>
<div class="pair">
<div><h2>מסגרת ומחיר</h2>
<p>מחיר ופרטים בשיחת ההיכרות, אחרי שמבינים מה אתם צריכים.</p></div>
<div><h2>רוצים להתחיל בקטן?</h2>
<p><strong>פגישת ייעוץ של 90 דקות.</strong> עוברים על המטרות ועל האימונים שלכם, ומקבלים סיכום כתוב והכוונה לאימון עצמאי.</p>
<p><a href="https://wa.me/972507721477?text=%D7%94%D7%99%D7%99%20%D7%A8%D7%95%D7%A2%D7%99%2C%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%A9%D7%9E%D7%95%D7%A2%20%D7%A2%D7%9C%20%D7%A4%D7%92%D7%99%D7%A9%D7%AA%20%D7%99%D7%99%D7%A2%D7%95%D7%A5">לשאול על פגישת ייעוץ</a></p></div>
</div>""",
    faq=[("האם צריך להיות מטפסים מתקדמים?", "לא. התוכנית נבנית לפי הרמה והניסיון שלכם."),
         ("מה ההבדל בין ליווי אונליין לתוכנית מוכנה?", "תוכנית מוכנה זהה לכולם. בליווי אישי התוכנית נבנית סביבכם ומשתנה לפי הביצוע, העומס וההתקדמות."),
         ("כמה פעמים בשבוע צריך להתאמן?", "אין מספר קבוע. התוכנית נבנית סביב הזמן שיש לכם בפועל."),
         ("אין לי חדר כושר. אפשר?", "כן. בשיחת ההיכרות עוברים על הציוד שיש לכם, ובונים לפיו.")])

PAGES["climbing-technique"] = dict(
    nav="שיעורי טכניקה", img="svc-tech.webp", w=1000, h=1778, alt="רועי מצביע על הקיר ומסביר למטפסת", credit="צילום: CROATIA CLIMBING CLUB",
    title="אימון טיפוס אישי ושיעורי טכניקה בתל אביב ובנתניה | רועי פלגי",
    desc="אימון טיפוס אישי אחד על אחד באזור תל אביב ונתניה: ניתוח תנועה ווידאו על הקיר, זיהוי הרגלים ובניית טכניקת טיפוס נכונה. לכל הרמות.",
    h1="אימון טיפוס אישי ושיעורי טכניקה",
    lead="שיעור אחד על אחד על הקיר: מפרקים את התנועה, מזהים הרגלים ובונים דפוסים נכונים.",
    body="""
<p>הרבה מטפסים מתחזקים ועדיין נשארים באותה דרגה, כי הטכניקה לא מתקדמת יחד עם הכוח. בשיעור אישי מסתכלים על איך שאתם זזים, מוצאים מה עוצר אתכם ועובדים בדיוק על זה.</p>
<h2>על מה עובדים</h2>
<ul class="ticks">
  <li>עבודת רגליים, מיקום גוף והעברת משקל.</li>
  <li>קריאת מסלולים ובעיות בולדר ותכנון התנועה.</li>
  <li>תנועות דינמיות, תזמון ודיוק.</li>
  <li>ניתוח וידאו תוך כדי השיעור, כדי לראות את ההבדל במקום.</li>
</ul>
<section class="band band--lilac">
<h2>איפה</h2>
<p class="say">השיעורים מתקיימים בקירות טיפוס באזור תל אביב ונתניה. את המקום והזמן מתאמים מראש.</p>
</section>""",
    faq=[("האם השיעור מתאים למתחילים?", "כן. שיעור טכניקה מתאים לכל הרמות, ומתחילים מרוויחים מבניית הרגלים נכונים כבר בהתחלה."),
         ("כמה שיעורים צריך?", "זה תלוי במטרה. אפשר לקבוע שיעור ממוקד אחד, ואפשר לשלב שיעורים עם תוכנית אימון אישית."),
         ("אפשר לשלב עם ליווי אונליין?", "כן. שיעור על הקיר ותוכנית מרחוק משלימים זה את זה.")])

PAGES["climbing-physiotherapy"] = dict(
    nav="פיזיותרפיה", img="svc-physio-2.webp", w=1020, h=1274, alt="רועי מטפל ברגל של ספורטאי ששוכב על ספסל בתחרות", credit="צילום: גלעד טל",
    title="פיזיותרפיה למטפסים ושיקום פציעות טיפוס | רועי פלגי",
    desc="פיזיותרפיה למטפסים: אבחון, טיפול ושיקום של פציעות טיפוס וספורט, וחזרה מדורגת לקיר. פיזיותרפיסט מוסמך שמטפס ומאמן בעצמו.",
    h1="פיזיותרפיה למטפסים",
    lead="אבחון וטיפול בפציעות טיפוס וספורט, מפיזיותרפיסט שמטפס ומאמן בעצמו.",
    body="""
<p>פציעות נפוצות בטיפוס הן באצבעות, במרפק ובכתף. כדי לשקם אותן צריך להבין גם את הרקמה וגם את הספורט: איזו אחיזה מעמיסה, מה אפשר להמשיך לעשות ומתי חוזרים לקיר.</p>
<section class="band band--sand">
<h2>מה כולל התהליך</h2>
<ol class="cards cards--even cards--num">
  <li><strong>אבחון</strong>בדיקה, היסטוריית הפציעה ועומסי האימון.</li>
  <li><strong>תוכנית שיקום מדורגת</strong>עם יעדים ברורים לכל שלב.</li>
  <li><strong>חזרה מדורגת לטיפוס</strong>העלאת עומס מבוקרת עד לחזרה לאימון.</li>
  <li><strong>חיבור לאימון</strong>התאמת תוכנית האימון לתקופת השיקום.</li>
</ol>
</section>
<p class="lic"><strong>פיזיותרפיסט מוסמך,</strong> רישיון משרד הבריאות מס׳ <bdi dir="ltr" style="white-space:nowrap">10-169471</bdi>.</p>
<p class="note">המידע בעמוד כללי ואינו ייעוץ רפואי או תחליף לבדיקה אישית. בפציעה חריפה, כאב חזק או נפיחות משמעותית, פנו לבדיקה רפואית.</p>""",
    faq=[("האם חייבים להפסיק לטפס בזמן פציעה?", "לא תמיד. זה תלוי בסוג הפציעה ובחומרתה, ולכן מתחילים בבדיקה אישית ורק אז מחליטים מה ממשיכים ומה עוצרים."),
         ("האם הטיפול מיועד רק למטפסים?", "לא. אני מטפל בפציעות טיפוס ובפציעות ספורט."),
         ("איך קובעים?", "כותבים לי בוואטסאפ, מתארים בקצרה את הבעיה ומתאמים.")])

EN = dict(
    title="Roei Palgi | Climbing Coach & Physiotherapist in Israel",
    desc="Roei Palgi is a competition climbing coach and physiotherapist in Israel, head coach of the Wingate Climbing Academy. Competition, online and technique coaching, and physio for climbers.",
    h1="Climbing coach and physiotherapist in Israel",
    lead="Professional coaching for climbers, from the first session to international competitions.",
    body="""
<p>I'm Roei Palgi, a competition climbing coach, physiotherapist and head coach of the Wingate Climbing Academy. I coach competitive climbers, including members of the Israeli national team, and support them in training, planning and competitions in Israel and abroad.</p>
<h2>Ways to work together</h2>
<ul>
  <li><strong>Competition coaching:</strong> season planning, daily training and on-site support at competitions.</li>
  <li><strong>Online climbing coaching:</strong> a personal training plan in an app, video feedback and ongoing contact.</li>
  <li><strong>Technique lessons:</strong> one-on-one sessions on the wall with video analysis, in the Tel Aviv and Netanya area.</li>
  <li><strong>Physiotherapy for climbers:</strong> assessment, rehab and a gradual return to climbing. Licensed by the Israeli Ministry of Health, no. 10-169471.</li>
</ul>
<h2>Experience</h2>
<ul>
  <li>10+ years of competition coaching, with more than 70 competitive athletes.</li>
  <li>40+ international delegations led as head coach.</li>
  <li>60+ national podiums and 25+ international finals.</li>
</ul>""")

esc = lambda s: html.escape(s, quote=True)
def ld(graph):
    return '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1) + "\n</script>"

BUSINESS = {
    "@type": "ProfessionalService", "@id": SITE + "/#business",
    "name": "PalgiTraining", "alternateName": ["PalgiTraining - אימון טיפוס", "רועי פלגי"],
    "description": "אימון טיפוס תחרותי, ליווי אונליין, שיעורי טכניקה ופיזיותרפיה למטפסים.",
    "url": SITE + "/", "logo": SITE + "/assets/favicon-palgi.png", "image": SITE + "/assets/og.png",
    "telephone": "+972-50-772-1477", "email": "palgitraining@gmail.com",
    "address": {"@type": "PostalAddress", "addressLocality": "תל אביב", "addressCountry": "IL"},
    "areaServed": [{"@type": "City", "name": "תל אביב"}, {"@type": "City", "name": "נתניה"}, {"@type": "Country", "name": "ישראל"}],
    "founder": {"@id": SITE + "/#roei"}, "sameAs": SAME_AS,
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "שירותים", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["h1"], "url": f"{SITE}/{s}/"}} for s, p in PAGES.items()]},
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "PalgiTraining", "alternateName": "רועי פלגי",
           "inLanguage": "he", "publisher": {"@id": SITE + "/#business"}}

HEAD = """<!doctype html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}
<meta name="theme-color" content="#f5f1ea">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://palgitraining.com/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon-palgi.png">
<link rel="stylesheet" href="/fonts.css?v=1">
<link rel="stylesheet" href="/legal.css?v=11">
{menu}{ld}
</head>
<body class="service">
"""
# English version of the privacy page. Hebrew source: tools/build-legal.py; change both together.
EN_PRIVACY = """
<h1>Privacy policy</h1>
<p>Last updated: 27 December 2026. This is a translation of the <a href="/privacy.html" hreflang="he">Hebrew policy</a>.</p>
<p>This policy explains how I, Roei Palgi (PalgiTraining), handle personal information related to palgitraining.com and to inquiries that come through it. I collect as little as I can and use it only for the purpose it was given for.</p>
<h2>Who is responsible</h2>
<p>Roei Palgi, PalgiTraining, licensed business 204483234, Tel Aviv, Israel. Email: <a href="mailto:palgitraining@gmail.com">palgitraining@gmail.com</a>. Phone: <a href="tel:+972507721477">+972-50-772-1477</a>.</p>
<h2>What the site collects</h2>
<ul>
<li>The site has no forms and no advertising tools. Fonts and images load from the site itself.</li>
<li>The site is hosted on GitHub Pages (GitHub, owned by Microsoft). Like any web server, it logs basic technical data such as IP address and browser type for security and operation. I have no access to that data.</li>
</ul>
<h2>Google Analytics and cookies</h2>
<ul>
<li><strong>Only with your consent.</strong> Unless you choose "Allow", the tool is not loaded and none of its cookies are set.</li>
<li><strong>What is collected if you allow it:</strong> pages you visited, length of the visit, how you reached the site, device and browser type, approximate location, and a click on the WhatsApp button (without the message). Cookies with a random identifier, starting with _ga, are stored in your browser.</li>
<li><strong>Why:</strong> to see which pages are useful and improve the site. Personalised advertising options are off, and I do not try to identify visitors.</li>
<li><strong>Where:</strong> Google processes and stores the data, including on servers outside your country, under <a href="https://policies.google.com/privacy?hl=en">Google's privacy policy</a>.</li>
<li><strong>Withdrawing consent:</strong> you can change your choice at any time. Choosing "No thanks" stops the collection and deletes the tool's cookies from your browser.</li>
</ul>
<p><button type="button" class="consent-open" data-consent-open hidden>Change my analytics choice</button></p>
<h2>When you contact me</h2>
<p>If you contact me by WhatsApp, email, phone or Instagram, I receive what you choose to send: name, contact details and your message, sometimes including details about training or an injury. I use it to reply and to arrange the service you asked for, and nothing else. You are not required to provide anything, but without contact details I can't get back to you. Messages are kept in the service you used: WhatsApp and Instagram (Meta) or Gmail (Google), which may store data outside your country. If we don't continue working together, I will delete our correspondence on request.</p>
<h2>Athletes and patients</h2>
<ul>
<li>Information about athletes who train with me is managed in the PalgiTraining app, which has <a href="https://app.palgitraining.com/privacy">its own privacy policy</a>.</li>
<li>Medical information given during physiotherapy is kept confidential under Israel's Patient's Rights Law and used only for treatment.</li>
<li>Information about athletes under 18 is collected and used with their parents' knowledge and consent.</li>
</ul>
<h2>Photos</h2>
<p>Athletes appear in photos only with their consent, and minors with their parents' consent. To have a photo removed, write to me.</p>
<h2>Sharing</h2>
<p>I do not sell, rent or pass on personal information, except to the service providers named above, where it is stored, or when the law requires it.</p>
<h2>Marketing messages</h2>
<p>I won't send you marketing messages unless you explicitly agreed in advance. You can ask me to stop at any time.</p>
<h2>Your rights</h2>
<p>You can ask to see the information I hold about you, to correct it, or to delete what does not have to be kept by law. If you are in the European Union, you may also have further rights under the GDPR, including to object to or restrict processing, to receive a copy of your data, and to complain to your local data protection authority. Write to <a href="mailto:palgitraining@gmail.com">palgitraining@gmail.com</a>.</p>
<h2>Security and changes</h2>
<p>I keep information in protected accounts and give access only to those who need it for the service. If this policy changes, the updated version will appear here with its date.</p>
"""
HREFLANG = ''.join(f'\n<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l, u in (("he", "/"), ("en", "/en/"), ("x-default", "/")))

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(text); print("wrote", path)

for slug, p in PAGES.items():
    url = f"{SITE}/{slug}/"
    graph = [
        {"@type": "Service", "@id": url + "#service", "name": p["h1"], "description": p["desc"], "url": url, "image": f"{SITE}/assets/{p['img']}",
         "provider": {"@id": SITE + "/#business"}, "areaServed": BUSINESS["areaServed"]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "PalgiTraining", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        {k: v for k, v in BUSINESS.items() if k != "hasOfferCatalog"}, PERSON]
    others = "\n".join(f'    <li><a href="/{s}/">{o["h1"]}</a></li>' for s, o in PAGES.items() if s != slug)
    wa = WA + ("?text=" + urllib.parse.quote(p["wa"]) if p.get("wa") else "")
    ask = f'<strong>{p["ask"]}</strong></p>\n  <p><a class="cta" href="{esc(wa)}">כתבו לי בוואטסאפ</a>' if p.get("ask") else f'<strong>מתחילים בשיחת היכרות.</strong> כתבו לי ונחשוב יחד מה מתאים לכם.</p>\n  <p><a class="cta" href="{esc(wa)}">כתבו לי בוואטסאפ</a>'
    credit = f'<figcaption>{p["credit"]}</figcaption>' if p["credit"] else ""
    # photo_in_body: the page places its photo itself
    photo = "" if p.get("photo_in_body") else f'<figure><img src="/assets/{p["img"]}" width="{p["w"]}" height="{p["h"]}" alt="{p["alt"]}">{credit}</figure>'
    faq = "\n".join(f"<div><h3>{q}</h3>\n<p>{a}</p></div>" for q, a in p["faq"])
    write(f"{slug}/index.html", HEAD.format(menu=menu.HEAD + "\n", lang="he", dir="rtl", title=esc(p["title"]), desc=esc(p["desc"]), url=url, alt="", ld=ld(graph)) + f"""<a class="skip" href="#main">דלגו לתוכן הראשי</a>
<header><div class="wrap">
  <a href="/"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt="PalgiTraining, לדף הבית"></a>
  <div class="top"><a class="cta cta--sm" href="{WA}">דברו איתי</a>{menu.BUTTON}</div>
</div></header>
{menu.DIALOG}
<main id="main"><div class="wrap">
<div class="intro{"" if photo else " intro--solo"}"><div>
<h1>{p["h1"]}</h1>
<p class="lead">{p["lead"]}</p>
<p><a class="cta" href="{esc(wa)}">{p.get("cta", "דברו איתי בוואטסאפ")}</a></p>
</div>
{photo}</div>
{p["body"].strip()}
<h2>שאלות נפוצות</h2>
<div class="faq">
{faq}
</div>
<div class="box{" ask" if p.get("ask") else ""}">
  <p>{ask}</p>
  <p><a href="{WA}">וואטסאפ</a> · <a href="tel:+972507721477" dir="ltr">050-7721477</a> · <a href="mailto:palgitraining@gmail.com">palgitraining@gmail.com</a></p>
</div>
<nav aria-label="שירותים נוספים">
  <h2>עוד דרכים לעבוד יחד</h2>
  <ul class="rows">
{others}
  </ul>
</nav>
</div></main>
<footer>
  <p>© רועי פלגי · PalgiTraining · עוסק מורשה 204483234 · תל אביב</p>
  <nav aria-label="מידע ומסמכים">
    <a href="/accessibility.html">הצהרת נגישות</a>
    <a href="/privacy.html">מדיניות פרטיות</a>
    <a href="/terms.html">תנאי שימוש ושירות</a>
  </nav>
</footer>
</body>
</html>
""")

FOOT = """<footer>
  <p>© רועי פלגי · PalgiTraining · עוסק מורשה 204483234 · תל אביב</p>
  <nav aria-label="מידע ומסמכים">
    <a href="/accessibility.html">הצהרת נגישות</a>
    <a href="/privacy.html">מדיניות פרטיות</a>
    <a href="/terms.html">תנאי שימוש ושירות</a>
  </nav>
</footer>
</body>
</html>
"""
TOP = f"""<a class="skip" href="#main">דלגו לתוכן הראשי</a>
<header><div class="wrap">
  <a href="/"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt="PalgiTraining, לדף הבית"></a>
  <div class="top"><a class="cta cta--sm" href="{WA}">דברו איתי</a>{menu.BUTTON}</div>
</div></header>
{menu.DIALOG}
<main id="main" class="art"><div class="wrap">
"""
BIZ_SHORT = {k: v for k, v in BUSINESS.items() if k != "hasOfferCatalog"}
for slug, a in ARTICLES.items():
    url = f"{SITE}/articles/{slug}/"
    published = a.get("published", TODAY)   # set "published" in articles.py on the day it goes live
    graph = [{"@type": "Article", "@id": url + "#article", "headline": a["h1"], "description": a["desc"], "inLanguage": "he", "mainEntityOfPage": url,
              "image": SITE + "/assets/og.png", "datePublished": published, "author": {"@id": SITE + "/#roei"}, "publisher": {"@id": SITE + "/#business"}},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in a["faq"]]},
             BIZ_SHORT, PERSON]
    faq = "\n".join(f"<div><h3>{q}</h3>\n<p>{t}</p></div>" for q, t in a["faq"])
    src = "\n".join(f'  <li><a href="{esc(u)}" rel="noopener">{n}</a></li>' for n, u in a["sources"])
    svc = PAGES[a["service"]]
    # The message names the article, so Roei can see which one brought the enquiry.
    wa = WA.split("?")[0] + "?text=" + urllib.parse.quote(f'היי רועי, קראתי את המאמר "{a["h1"]}" ורציתי לשאול')
    write(f"articles/{slug}/index.html", HEAD.format(menu=menu.HEAD + "\n", lang="he", dir="rtl", title=esc(a["title"]), desc=esc(a["desc"]), url=url, alt="", ld=ld(graph)) + TOP + f"""<h1>{a["h1"]}</h1>
<p class="lead">{a["lead"]}</p>
<p class="note">מאת <a href="/">רועי פלגי</a>, מאמן טיפוס תחרותי ופיזיותרפיסט</p>
{a["body"].strip()}
<h2>שאלות נפוצות</h2>
<div class="faq">
{faq}
</div>
<div class="box ask">
  <p><strong>{a.get("cta", "רוצים עזרה אישית?")}</strong></p>
  <p><a class="cta" href="{esc(wa)}">כתבו לי בוואטסאפ</a></p>
  <p class="note">עוד על השירות: <a href="/{a["service"]}/">{svc["h1"]}</a></p>
</div>
<h2>מקורות</h2>
<ul class="note">
{src}
</ul>
<p class="note">המידע כללי ואינו ייעוץ רפואי או תחליף לבדיקה אישית.</p>
</div></main>
""" + FOOT)
url = SITE + "/articles/"
items = '<ul class="rows">\n' + "\n".join(f'<li><a href="/articles/{s}/"><h2>{a["h1"]}</h2><span>{a["lead"]}</span></a></li>' for s, a in ARTICLES.items()) + "\n</ul>"
write("articles/index.html", HEAD.format(menu=menu.HEAD + "\n", lang="he", dir="rtl", title="מאמרים על אימון טיפוס, פציעות ותחרויות | רועי פלגי",
      desc="מאמרים מאת רועי פלגי, מאמן טיפוס ופיזיותרפיסט: אימון אצבעות, פציעות טיפוס, הכנה לתחרויות ועוד.", url=url, alt="", ld=ld([BIZ_SHORT, PERSON])) + TOP + f"""<h1>מאמרים</h1>
<p class="lead">אימון, פציעות ותחרויות, בגובה העיניים.</p>
{items}
</div></main>
""" + FOOT)

url = SITE + "/en/"
write("en/index.html", HEAD.format(menu='<link rel="stylesheet" href="/menu.css?v=3">\n<script src="/consent.js?v=1" defer></script>', lang="en", dir="ltr", title=esc(EN["title"]), desc=esc(EN["desc"]), url=url, alt=HREFLANG,
      ld=ld([{k: v for k, v in BUSINESS.items() if k != "hasOfferCatalog"}, PERSON])) + f"""<a class="skip" href="#main">Skip to main content</a>
<header><div class="wrap">
  <a href="/en/"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt="PalgiTraining"></a>
  <div class="top"><a class="lang-btn" href="/" lang="he" hreflang="he" dir="rtl">עברית</a><a class="cta cta--sm" href="{WA}">WhatsApp</a></div>
</div></header>
<main id="main"><div class="wrap">
<h1>{EN["h1"]}</h1>
<p class="lead">{EN["lead"]}</p>
<p><a class="cta" href="{WA}">Message me on WhatsApp</a></p>
<figure><img src="/assets/svc-comp.webp" width="1000" height="666" alt="Roei and a climber reviewing an attempt on a phone at an international competition"></figure>
{EN["body"].strip()}
<div class="box">
  <p><strong>Start with an intro call.</strong> Write to me and we'll work out what fits you.</p>
  <p><a class="cta" href="{WA}">Message me on WhatsApp</a></p>
  <p><a href="{WA}">WhatsApp</a> · <a href="tel:+972507721477">+972-50-772-1477</a> · <a href="mailto:palgitraining@gmail.com">palgitraining@gmail.com</a> · <a href="https://www.instagram.com/palgi.roei/">Instagram</a></p>
</div>
</div></main>
<footer>
  <p>© Roei Palgi · PalgiTraining · Tel Aviv, Israel</p>
  <nav aria-label="Legal">
    <a href="/accessibility.html" hreflang="he">Accessibility (Hebrew)</a>
    <a href="/en/privacy/">Privacy policy</a>
    <a href="/terms.html" hreflang="he">Terms (Hebrew)</a>
  </nav>
</footer>
</body>
</html>
""")

url = SITE + "/en/privacy/"
write("en/privacy/index.html", HEAD.format(menu='<link rel="stylesheet" href="/menu.css?v=3">\n<script src="/consent.js?v=1" defer></script>', lang="en", dir="ltr", title="Privacy policy · PalgiTraining",
      desc="What information palgitraining.com collects, why, and your rights.", url=url, alt="", ld="") + f"""<a class="skip" href="#main">Skip to main content</a>
<header><div class="wrap">
  <a href="/en/"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt="PalgiTraining, home"></a>
  <div class="top"><a class="lang-btn" href="/privacy.html" lang="he" hreflang="he" dir="rtl">עברית</a></div>
</div></header>
<main id="main"><div class="wrap">
{EN_PRIVACY.strip()}
</div></main>
<footer>
  <p>© Roei Palgi · PalgiTraining · Tel Aviv, Israel</p>
  <nav aria-label="Site"><a href="/en/">Home</a></nav>
</footer>
</body>
</html>
""")

# home page: the block between the markers is regenerated
home = open("index.html").read()
block = "<!-- seo:start (tools/build-pages.py) -->\n" + f'<link rel="canonical" href="{SITE}/">' + HREFLANG + "\n" + ld([WEBSITE, BUSINESS, PERSON]) + "\n<!-- seo:end -->"
new, n = re.subn(r"<!-- seo:start.*?<!-- seo:end -->", lambda m: block, home, flags=re.S)
assert n == 1, "seo markers missing in index.html"
new, n = re.subn(r"<!-- menu:start.*?<!-- menu:end -->", lambda m: "<!-- menu:start (tools/menu.py) -->\n" + menu.DIALOG + "\n<!-- menu:end -->", new, flags=re.S)
assert n == 1, "menu markers missing in index.html"
rows = "\n".join(f'''      <li><a class="read__row" href="/articles/{s}/">
        <span class="read__topic">{topic}</span>
        <span class="read__main"><strong>{ARTICLES[s]["h1"]}</strong><span>{line}</span></span>
      </a></li>''' for s, topic, line in FEATURED[:3])
section = f'''<!-- articles:start (tools/build-pages.py) -->
  <section id="articles" class="read" data-sc-act="flow" data-sc-drift="#f5f1ea">
    <div class="read__head">
      <h2 class="h2">מהקיר ומהקליניקה.</h2>
      <p class="body">מאמרים קצרים על אימון, אצבעות ופציעות, על בסיס מחקר.</p>
    </div>
    <ul class="read__list">
{rows}
    </ul>
    <a class="read__all" href="/articles/">לכל המאמרים</a>
  </section>
  <!-- articles:end -->'''
new, n = re.subn(r"<!-- articles:start.*?<!-- articles:end -->", lambda m: section, new, flags=re.S)
assert n == 1, "articles markers missing in index.html"
write("index.html", new)

urls = ["/"] + [f"/{s}/" for s in PAGES] + ["/articles/"] + [f"/articles/{s}/" for s in ARTICLES] + ["/en/", "/en/privacy/", "/accessibility.html", "/privacy.html", "/terms.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{SITE}{u}</loc>" + (f"<lastmod>{TODAY}</lastmod>" if not u.endswith(".html") else "") + "</url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"# Open to all crawlers, including search and AI assistants.\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
