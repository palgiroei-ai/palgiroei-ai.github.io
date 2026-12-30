"""The English site: /en/, /en/online-coaching/, /en/talks/, /en/articles/... Called from build-pages.py.
Facts only, same as the Hebrew site. Nothing here claims past talks or online physiotherapy: Roei's licence is Israeli."""
import urllib.parse
import menu
from english_articles import EN_ARTICLES, SOURCE_TITLES

ONLINE = dict(
    title="Online Climbing Coaching & Training Plans | Roei Palgi, Coach and Physio",
    desc="Online climbing coaching in English: a personal training plan in an app, video feedback and ongoing contact with a national team climbers' coach who is also a physiotherapist.",
    h1="Online climbing coaching",
    lead="I coach members of the Israeli national team, and I'm also a physiotherapist. You get a plan built around you that changes with how training actually goes, wherever you live and climb.",
    wa="Hi Roei, I'd like to hear about online coaching",
    body="""
<section class="band band--dark">
<h2>What it looks like</h2>
<div class="shots" tabindex="0" role="group" aria-label="Screenshots from the app">
<figure><img src="/assets/app-plan-en.webp" alt="The weekly plan screen in the app" width="780" height="852"><figcaption><strong>Your plan</strong>What to do this week, how much and how hard, with notes from me.</figcaption></figure>
<figure><img src="/assets/app-home-en.webp" alt="The home screen: sessions completed this week" width="780" height="852"><figcaption><strong>Your week</strong>Train when it suits you, log what you did and see what's left.</figcaption></figure>
<figure><img src="/assets/app-chat-en.webp" alt="Chat with Roei in the app" width="780" height="852"><figcaption><strong>Me on the other side</strong>I read your log, reply and adjust the next session.</figcaption></figure>
</div>
<p class="note">Screenshots from the app, with sample data.</p>
</section>
<h2>Who it's for</h2>
<ul class="ticks">
<li>You're stuck at the same grade and not sure what to work on.</li>
<li>You train a lot, but without a plan.</li>
<li>You're returning to climbing after an injury and want to build load gradually.</li>
<li>You're preparing for a competition or a project.</li>
<li>You live far from a coach, or train at irregular hours.</li>
</ul>
<section class="band band--sand">
<h2>What's included</h2>
<ul class="cards">
<li><strong>A personal plan</strong>Climbing, strength, fingers and mobility, based on your goal, equipment and time.</li>
<li><strong>An app in English</strong>Your plan, training log and progress in one place.</li>
<li><strong>Video analysis</strong>Send an attempt or an exercise and get feedback.</li>
<li><strong>Direct contact</strong>Questions and adjustments along the way.</li>
<li><strong>A physio's eye</strong>If something starts to hurt, we adapt the plan.</li>
</ul>
</section>
<h2>What climbers write to me</h2>
<p class="note">From messages I've received over the years, translated from Hebrew. Some were shortened.</p>
<figure class="big"><blockquote>I have to brag a little, 7a to 7c+ in a year. Thank you for everything... it wouldn't have happened without you.</blockquote><figcaption>A climber after a year of plans and one-on-one sessions</figcaption></figure>
<h3 id="fb-progress">Progress on the wall</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-progress">
<li class="q"><blockquote>I've reached a level I never imagined I had in me, certainly not this fast and not at my age. And all of it with fun and motivation.</blockquote><p>Climber</p></li>
<li class="q"><blockquote>I never imagined I'd be at the level of linking a 7c, let alone think I could actually send it</blockquote><p>Climber on a personal plan</p></li>
<li class="q"><blockquote>The plan is fire! I'm pretty shocked at how fast I'm improving on lead</blockquote><p>Climber on a personal plan</p></li>
<li class="q"><blockquote>It was really moving. I'd been dreaming of climbing it for years and did it on my third try</blockquote><p>Climber, about a route on rock</p></li>
<li class="q"><blockquote>I managed to send quite a few routes I'd tried before and couldn't do</blockquote><p>Competitive athlete</p></li>
</ul>
<h3 id="fb-strength">Getting stronger</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-strength">
<li class="q"><blockquote>I really feel I've gotten so much stronger, I'm very happy with the plan</blockquote><p>Climber on a personal plan</p></li>
<li class="q"><blockquote>I think this is the strongest I've ever been</blockquote><p>Climber on a personal plan</p></li>
<li class="q"><blockquote>I feel like all the exercises are under control and improving compared to previous times</blockquote><p>Online athlete</p></li>
</ul>
<div class="gain"><table class="stat"><caption>One climber, three strength tests</caption>
<thead><tr><th scope="col">Test</th><th scope="col">First</th><th scope="col">Second</th><th scope="col">Third</th></tr></thead>
<tbody><tr><th scope="row">Max pull-ups</th><td>~6</td><td>10</td><td>13.5</td></tr>
<tr><th scope="row">Pull-ups with 7.5 kg</th><td>1</td><td>3</td><td>4.5</td></tr>
<tr><th scope="row">Hang on a 25 mm edge</th><td>17 s</td><td>27 s</td><td>42 s</td></tr></tbody></table>
<p class="note">One climber's results. Progress differs from person to person.</p></div>
<h3 id="fb-support">The support</h3>
<ul class="wall" tabindex="0" role="list" aria-labelledby="fb-support">
<li class="q"><blockquote>I have to thank you for your availability and effort... I can imagine how busy you are, and I still feel I get personal attention as if I were your only athlete</blockquote><p>Climber</p></li>
<li class="q"><blockquote>Roei! This is the most thorough plan I've ever been given, a pleasure</blockquote><p>Climber on a personal plan</p></li>
<li class="q"><blockquote>Thanks for the feedback. Your speed and thoroughness are amazing.</blockquote><p>Online athlete, after a weekly summary</p></li>
<li class="q"><blockquote>I feel I've really improved on the mental side, and it helps me a lot.</blockquote><p>Competitive athlete</p></li>
</ul>
<section class="band band--lilac">
<div class="split">
<div><h2>How to start</h2>
<ol class="steps"><li><strong>Intro call:</strong> goals, experience, equipment and available time.</li><li><strong>Your first plan</strong> in the app.</li><li><strong>Train and log,</strong> and I adjust as we go.</li></ol></div>
<figure><img src="/assets/svc-remote.webp" loading="lazy" alt="Roei filming at a competition" width="1000" height="1000"></figure>
</div>
</section>""",
    faq=[("Do we work in English?", "Yes. The plan, the feedback and our contact are in English, and the app has an English interface."),
         ("What level do I need?", "Any level. Your plan starts from where you are now, and we define the goal together in the intro call."),
         ("What equipment do I need?", "Access to a climbing gym or a board helps most. A hangboard and basic weights are useful, but the plan is built around what you have."),
         ("I'm injured. Can I join?", "It depends on the injury. Online coaching is training, not physiotherapy treatment or a diagnosis. If you need an assessment, see a clinician where you live first, and then we can plan your return to climbing around their guidance."),
         ("How much does it cost?", "Write to me. In the intro call we'll see what fits you, and I'll send you the price and details.")])

TALKS = dict(
    title="Climbing Talks & Lectures on Zoom or in Europe | Roei Palgi",
    desc="Invite Roei Palgi, climbing coach and physiotherapist, to give a talk in English for your gym, club, team or course: on Zoom, or in person in Europe by invitation.",
    h1="Talks for climbers and coaches",
    lead="Practical, research-based talks in English for gyms, clubs, teams and coaching courses. On Zoom, or in person in Europe by invitation.",
    wa="Hi Roei, we'd like to invite you to give a talk",
    body="""
<section class="band band--dark">
<h2>Two ways to do it</h2>
<ul class="cards cards--even">
<li><strong>On Zoom</strong>For a team, a club evening or a coaching course, anywhere. A talk with time for questions.</li>
<li><strong>In person in Europe</strong>By invitation, subject to dates. We agree on the content, format and travel in advance.</li>
</ul>
</section>
<h2>Topics</h2>
<ul class="rows">
<li><strong>Finger injuries in climbers</strong><span>Pulley, tendon sheath, joint or growth plate: how they differ, and how load comes back.</span></li>
<li><strong>Coaching young climbers safely</strong><span>Growth plates, weekly volume, finger training and when to send an athlete to be checked.</span></li>
<li><strong>Finger strength: train, don't test</strong><span>How to load, how much to keep in reserve and how to track progress.</span></li>
<li><strong>What an MRI does and doesn't tell you</strong><span>Common findings in people without pain, and how to talk about them with athletes.</span></li>
<li><strong>Planning a competition season</strong><span>Working back from target events, and supporting athletes at competitions.</span></li>
</ul>
<p>Want something else? Tell me who the audience is, and we'll build the talk around them.</p>
<section class="band band--sand">
<h2>Who is speaking</h2>
<p>I'm Roei Palgi, a competition climbing coach, a physiotherapist licensed in Israel, and head coach of the Wingate Climbing Academy. I coach competitive climbers, including members of the Israeli national team, and have led more than 40 international delegations as head coach.</p>
<p>To see how I explain things, <a href="/en/articles/">read my articles</a>. Each one lists its scientific sources.</p>
</section>""",
    faq=[("Who are the talks for?", "Climbers, parents, coaches and clinicians who work with climbers. The depth is adapted to the audience."),
         ("How long is a talk?", "We set the length together, according to your event and the time you want for questions."),
         ("What do you need from us to get started?", "The audience, the topic, a preferred date, and whether you'd like Zoom or an in-person talk. I'll reply with a proposal.")])

HOME = dict(
    title="Roei Palgi | Climbing Coach & Physiotherapist | Online Coaching",
    desc="Roei Palgi is a competition climbing coach and physiotherapist. Online climbing coaching in English, talks on Zoom and in Europe, and coaching and physio in Israel.",
    h1="Climbing coach and physiotherapist",
    lead="Online coaching for climbers anywhere, in English. In-person coaching and physiotherapy in Israel.",
    wa="Hi Roei, I found you through your website",
    body="""
<p>I'm Roei Palgi, a competition climbing coach, physiotherapist and head coach of the Wingate Climbing Academy in Israel. I coach competitive climbers, including members of the Israeli national team, and support them in training, planning and competitions in Israel and abroad.</p>
<h2>Wherever you are</h2>
<ul class="rows">
<li><a href="/en/online-coaching/"><h3>Online climbing coaching</h3><span>A personal training plan in an app, video feedback and ongoing contact.</span></a></li>
<li><a href="/en/talks/"><h3>Talks and lectures</h3><span>For gyms, clubs, teams and courses. On Zoom, or in Europe by invitation.</span></a></li>
<li><a href="/en/articles/"><h3>Articles</h3><span>Finger training, injuries and technique, based on research.</span></a></li>
</ul>
<section class="band band--dark">
<h2>My experience</h2>
<ul class="nums">
<li><strong>10+</strong>years of competition coaching</li>
<li><strong>70+</strong>competitive athletes</li>
<li><strong>40+</strong>international delegations led as head coach</li>
<li><strong>60+</strong>national podiums by athletes I coached</li>
<li><strong>25+</strong>international finals by athletes I coached</li>
</ul>
</section>
<section class="band band--sand">
<h2>In person, in Israel</h2>
<ul class="cards">
<li><strong>Competition coaching</strong>Season planning, daily training and support at competitions.</li>
<li><strong>Technique lessons</strong>One-on-one on the wall with video analysis, in the Tel Aviv and Netanya area.</li>
<li><strong>Physiotherapy for climbers</strong>Assessment, rehab and a gradual return to climbing. Israeli Ministry of Health licence no. 10-169471.</li>
</ul>
</section>
<figure class="big"><blockquote>I have to brag a little, 7a to 7c+ in a year. Thank you for everything... it wouldn't have happened without you.</blockquote><figcaption>A climber after a year of plans and one-on-one sessions. Translated from Hebrew.</figcaption></figure>""")

PARENTS = dict(
    title="Climbing for Kids and Teens: A Guide for Parents | Roei Palgi",
    desc="How to choose a climbing coach for your child, how much training is enough, when to start competing and when pain needs a check-up. From a youth coach and physiotherapist.",
    h1="Climbing for kids and teens: a guide for parents",
    lead="Your child has fallen in love with climbing and you want to do it right. Here is what matters, from a coach of young athletes who is also a physiotherapist.",
    wa="Hi Roei, I'm writing from the parents' page on your site. I'd like to ask about climbing for my child.",
    cta="Ask me on WhatsApp", ask="Tell me about your child: age, how long they've been climbing and what they want.",
    body="""
<h2>Which stage are you at?</h2>
<ul class="cards">
<li><strong>Just starting</strong>The goal is to have fun, move a lot and learn to fall. No training plan needed, and no finger exercises either.</li>
<li><strong>Training regularly</strong>Now it matters to have a coach who knows your child, rest days, and someone keeping track of everything they do in a week.</li>
<li><strong>Wanting to compete</strong>Add planning around competitions, tactics and handling pressure, at a pace that suits their age.</li>
</ul>
<section class="band band--sand">
<h2>How to choose a coach</h2>
<p>Go and watch one session, and ask:</p>
<ol class="steps">
<li><strong>What is the goal for this year?</strong> A good answer is about the child, not only grades and medals.</li>
<li><strong>What happens when something hurts?</strong> Look for someone who stops, tells you and sends the child to be checked.</li>
<li><strong>When do you start finger training?</strong> The answer should depend on age, growth and experience.</li>
<li><strong>How do you talk after a competition that went badly?</strong> Over time this affects a child no less than the training itself.</li>
</ol>
</section>
<h2>How many sessions a week?</h2>
<p>No single number suits everyone. Count all the sport in the same week: training, other clubs, PE lessons and "I just popped to the gym with friends".</p>
<p>In a study of about 1,190 children and teenagers from different sports, those who did more hours of sport a week than their age in years had a higher risk of a serious overuse injury. This is an association, not a safe limit, and the study wasn't about climbers. I see it as a handy signal to stop and check: a 12-year-old doing more than 12 hours a week? It's worth going over the schedule with the coach.</p>
<p>Signs that the load is too high: pain that keeps coming back, tiredness that doesn't pass, or a child who loved training and suddenly looks for reasons not to go.</p>
<section class="band band--lilac">
<h2>Fingers: the most important thing to know</h2>
<p>While children are growing, pain in the middle of a finger can be a growth plate injury. That is why finger pain in children and teenagers is a reason to stop and get checked, even without swelling, and even if it goes away with rest and comes back.</p>
<p>Intense or weighted finger training shouldn't start before age 15–16, and then only when growth is nearly complete and with professional guidance.</p>
<p><a href="/en/articles/youth-finger-pain/">The full guide to finger pain in young climbers</a></p>
</section>
<h2>What you can do from the side</h2>
<ul>
<li><strong>Ask "was it fun?"</strong> before "how many did you send?".</li>
<li><strong>Protect rest days,</strong> especially before and after a competition.</li>
<li><strong>Tell the coach</strong> about pain, poor sleep or a busy time at school.</li>
<li><strong>Leave the instructions on the wall</strong> to the coach. What your child needs from you is mostly support.</li>
</ul>
<section class="band band--dark">
<h2>How I can help</h2>
<p>I'm Roei Palgi, head coach of the Wingate Climbing Academy and a physiotherapist, with more than ten years of competition coaching. I coach young athletes and stay in open contact with their parents along the way.</p>
<ul>
<li>In Israel: competition coaching, one-on-one technique lessons and physiotherapy.</li>
<li>Anywhere else: <a href="/en/online-coaching/">online climbing coaching</a>.</li>
</ul>
</section>
<p class="note">Source for the hours of sport: <a href="https://doi.org/10.1177/0363546514567298">Sports-specialized intensive training and the risk of injury in young athletes (American Journal of Sports Medicine, 2015)</a>. This page is general information, not medical advice or a substitute for an individual assessment.</p>""",
    faq=[("At what age can children start climbing?", "There is no single age. For young children it's mostly play and movement with an adult, and later they can join a group. It matters more that the place is safe and the child enjoys it."),
         ("My child doesn't want to compete. Is that OK?", "Absolutely. You can improve and love climbing without competing. If the wish comes, they can start later."),
         ("Do young climbers need strength training?", "They can work on strength with bodyweight and exercises that suit their age, with guidance. Intense or weighted finger training waits until age 15–16, depending on growth and experience."),
         ("It only hurts when they climb. Should we wait?", "If it's a finger, don't wait: stop climbing and get it checked. Any other pain that returns every session is worth checking too."),
         ("Do you coach under-18s?", "Yes, with the consent of a parent or guardian, and in open contact with you along the way.")])

ORDER = [("youth-finger-pain"), ("finger-pain-climbing"), ("finger-strength-training"), ("train-dont-test-fingers"), ("mri-findings-without-pain"), ("finger-pain-not-pulley"), ("one-boulder-three-ways"), ("is-bouldering-dangerous"), ("climbers-elbow"), ("shoulder-pain-climbing"), ("feet-cutting-overhang")]

FOOT = """<footer>
  <p>© Roei Palgi · PalgiTraining · Tel Aviv, Israel</p>
  <nav aria-label="Information">
    <a href="/en/privacy/">Privacy policy</a>
    <a href="/accessibility.html" hreflang="he">Accessibility (Hebrew)</a>
    <a href="/terms.html" hreflang="he">Terms (Hebrew)</a>
  </nav>
</footer>
</body>
</html>
"""


def build(write, HEAD, ld, esc, alt, SITE, WA, business, person, he_articles, privacy, today):
    person = {**person, "name": "Roei Palgi", "alternateName": "רועי פלגי", "jobTitle": ["Competition climbing coach", "Physiotherapist"],
              "description": "Competition climbing coach, physiotherapist and head coach of the Wingate Climbing Academy.",
              "knowsAbout": ["Sport climbing", "Bouldering", "Competition climbing", "Climbing technique", "Strength training for climbers", "Physiotherapy for climbers"],
              "hasCredential": {**person["hasCredential"], "name": "Physiotherapist licence, Israeli Ministry of Health"}}
    biz = {**{k: v for k, v in business.items() if k != "hasOfferCatalog"}, "alternateName": ["Roei Palgi"],
           "description": "Online climbing coaching, competition coaching, talks, and physiotherapy for climbers in Israel.",
           "address": {"@type": "PostalAddress", "addressLocality": "Tel Aviv", "addressCountry": "IL"}, "areaServed": [{"@type": "Country", "name": "Israel"}]}
    msg = lambda t: esc(WA + "?text=" + urllib.parse.quote(t))

    def top(he, wa, cls=""):
        return f"""<a class="skip" href="#main">Skip to main content</a>
<header><div class="wrap">
  <a href="/en/"><img src="/assets/logo-palgitraining.svg" width="932" height="301" alt="PalgiTraining, home"></a>
  <div class="top"><a class="cta cta--sm" href="{wa}">WhatsApp</a>{menu.button_en(he)}</div>
</div></header>
{menu.dialog_en(he)}
<main id="main"{cls}><div class="wrap">
"""

    def head(path, he, title, desc, graph):
        return HEAD.format(menu=menu.HEAD + "\n", lang="en", dir="ltr", title=esc(title), desc=esc(desc), url=SITE + path, alt=alt(he, path) if he else "", ld=ld(graph) if graph else "")

    def ask(text, wa, more=""):
        return f"""<div class="box ask">
  <p><strong>{text}</strong></p>
  <p><a class="cta" href="{wa}">Message me on WhatsApp</a></p>
  {more or '<p><a href="mailto:palgitraining@gmail.com">palgitraining@gmail.com</a> · <a href="tel:+972507721477">+972-50-772-1477</a> · <a href="https://www.instagram.com/palgi.roei/">Instagram</a></p>'}
</div>
"""
    faqs = lambda qs: '<h2>Common questions</h2>\n<div class="faq">\n' + "\n".join(f"<div><h3>{q}</h3>\n<p>{t}</p></div>" for q, t in qs) + "\n</div>\n"
    faq_ld = lambda qs: {"@type": "FAQPage", "inLanguage": "en", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in qs]}

    wa = msg(HOME["wa"])
    write("en/index.html", head("/en/", "/", HOME["title"], HOME["desc"], [biz, person]) + top("/", wa) + f"""<div class="intro"><div>
<h1>{HOME["h1"]}</h1>
<p class="lead">{HOME["lead"]}</p>
<p><a class="cta" href="{wa}">Message me on WhatsApp</a></p>
</div>
<figure><img src="/assets/svc-comp.webp" width="1000" height="666" alt="Roei and a climber reviewing an attempt on a phone at an international competition"></figure></div>
{HOME["body"].strip()}
{ask("Tell me what you're working towards.", wa)}</div></main>
""" + FOOT)

    def parents_list(slug):   # same rule as the Hebrew page
        a = [(s, EN_ARTICLES[s]) for s in ORDER if s in he_articles and s in EN_ARTICLES and EN_ARTICLES[s].get("parents")] if slug == "climbing-for-kids" else []
        return "" if len(a) < 2 else '\n<h2>Articles for parents</h2>\n<ul class="rows">\n' + "\n".join(f'<li><a href="/en/articles/{s}/"><h3>{x["h1"]}</h3><span>{x["lead"]}</span></a></li>' for s, x in a) + "\n</ul>"

    for slug, p, he in (("online-coaching", ONLINE, "/online-coaching/"), ("talks", TALKS, None), ("climbing-for-kids", PARENTS, "/climbing-for-kids/")):
        path, wa = f"/en/{slug}/", msg(p["wa"])
        service = {"@type": "Service", "@id": SITE + path + "#service", "name": p["h1"], "description": p["desc"], "url": SITE + path, "provider": {"@id": SITE + "/#business"},
                   "availableLanguage": "en", "areaServed": ["Worldwide (online)", "Europe"] if slug == "talks" else "Worldwide"}
        if slug == "climbing-for-kids":   # a guide, not a service
            service = {"@type": "WebPage", "@id": SITE + path + "#page", "name": p["h1"], "description": p["desc"], "url": SITE + path, "inLanguage": "en", "author": {"@id": SITE + "/#roei"}}
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "PalgiTraining", "item": SITE + "/en/"}, {"@type": "ListItem", "position": 2, "name": p["h1"], "item": SITE + path}]}
        other = ('/en/talks/', 'Talks and lectures') if slug == "online-coaching" else ('/en/online-coaching/', 'Online climbing coaching')
        write(path[1:] + "index.html", head(path, he, p["title"], p["desc"], [service, crumbs, faq_ld(p["faq"]), biz, person]) + top(he or "/", wa) + f"""<div class="intro intro--solo"><div>
<h1>{p["h1"]}</h1>
<p class="lead">{p["lead"]}</p>
<p><a class="cta" href="{wa}">{p.get("cta") or ("Book an intro call" if slug == "online-coaching" else "Invite me to speak")}</a></p>
</div>
</div>
{p["body"].strip()}{parents_list(slug)}
{faqs(p["faq"])}{ask(p.get("ask") or ("What's your next goal?" if slug == "online-coaching" else "Planning an event?"), wa)}<nav aria-label="More">
  <h2>More</h2>
  <ul class="rows">
    <li><a href="{other[0]}">{other[1]}</a></li>
    <li><a href="/en/articles/">Articles</a></li>
  </ul>
</nav>
</div></main>
""" + FOOT)

    live = [s for s in ORDER if s in he_articles and s in EN_ARTICLES]
    for slug in live:
        a, path = EN_ARTICLES[slug], f"/en/articles/{slug}/"
        title_of = lambda u: next(t for k, t in SOURCE_TITLES.items() if k in u)
        graph = [{"@type": "Article", "@id": SITE + path + "#article", "headline": a["h1"], "description": a["desc"], "inLanguage": "en", "mainEntityOfPage": SITE + path, "image": SITE + "/assets/og.png",
                  "datePublished": a.get("published", "2026-12-27"), "author": {"@id": SITE + "/#roei"}, "publisher": {"@id": SITE + "/#business"}}, faq_ld(a["faq"]), biz, person]
        wa = msg(f'Hi Roei, I read your article "{a["h1"]}" and wanted to ask')
        src = "\n".join(f'  <li><a href="{esc(u)}" rel="noopener">{esc(title_of(u))}</a></li>' for u in a["sources"])
        write(path[1:] + "index.html", head(path, f"/articles/{slug}/", a["title"], a["desc"], graph) + top(f"/articles/{slug}/", wa, ' class="art"') + f"""<h1>{a["h1"]}</h1>
<p class="lead">{a["lead"]}</p>
<p class="note">By <a href="/en/">Roei Palgi</a>, competition climbing coach and physiotherapist</p>
{a["body"].strip()}
{faqs(a["faq"])}{ask(a["cta"], wa, '<p class="note">More about the service: <a href="/en/online-coaching/">Online climbing coaching</a></p>')}<h2>Sources</h2>
<ul class="note">
{src}
</ul>
<p class="note">This is general information. It is not medical advice and doesn't replace an individual examination.</p>
</div></main>
""" + FOOT)
    items = "\n".join(f'<li><a href="/en/articles/{s}/"><h2>{EN_ARTICLES[s]["h1"]}</h2><span>{EN_ARTICLES[s]["lead"]}</span></a></li>' for s in live)
    write("en/articles/index.html", head("/en/articles/", "/articles/", "Climbing Training and Injury Articles | Roei Palgi", "Research-based articles by a climbing coach and physiotherapist: finger training, pulley and growth plate injuries, shoulder pain, MRI findings and technique.", [biz, person])
          + top("/articles/", msg(HOME["wa"]), ' class="art"') + f"""<h1>Articles</h1>
<p class="lead">Training, injuries and technique in plain language, based on research.</p>
<ul class="rows">
{items}
</ul>
</div></main>
""" + FOOT)
    write("en/privacy/index.html", head("/en/privacy/", "/privacy.html", "Privacy policy · PalgiTraining", "What information palgitraining.com collects, why, and your rights.", None)
          + top("/privacy.html", msg(HOME["wa"])) + privacy.strip() + "\n</div></main>\n" + FOOT)
    return ["/en/", "/en/online-coaching/", "/en/talks/", "/en/climbing-for-kids/", "/en/articles/"] + [f"/en/articles/{s}/" for s in live] + ["/en/privacy/"]
