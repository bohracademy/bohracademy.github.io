"""Builds the subject landing pages, 404 page, sitemap and robots.txt,
and refreshes the shared footer in index.html.

Run from the repo root:  python tools/build.py
"""
import datetime
import hashlib
import html
import json
import pathlib
import re
import sys
from urllib.parse import quote

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ap_courses import AP_COURSES
from pages import PAGES, GUIDE, ABOUT  # noqa: E402
from regions import REGIONS, CONTENT, blocks, swaps  # noqa: E402
from region_pages import REGION_PAGES, US_EQUIV  # noqa: E402

GLOBE = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3 12h18M12 3c2.6 2.8 2.6 15.2 0 18M12 3c-2.6 2.8-2.6 15.2 0 18" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
ORDER = ["us", "uk", "ca", "au"]


def path(code, slug):
    """Site path of a subject page: /slug/ for the US, /uk/slug/ etc. elsewhere."""
    return f"{REGIONS[code][0]}{slug}/"


def region_list(code):
    """Every subject page for one country, as (page, region)."""
    return [(p, "us") for p in PAGES + AP_COURSES] if code == "us" else [(p, code) for p in REGION_PAGES[code]]


# Pages that cover the same thing in different countries: equiv key -> {region: path}
EQUIV = {}
for _p in PAGES:
    if _p["slug"] in US_EQUIV:
        EQUIV.setdefault(US_EQUIV[_p["slug"]], {})["us"] = path("us", _p["slug"])
for _c, _ps in REGION_PAGES.items():
    for _p in _ps:
        if _p.get("equiv"):
            EQUIV.setdefault(_p["equiv"], {})[_c] = path(_c, _p["slug"])


def equiv_of(p, code):
    key = US_EQUIV.get(p["slug"]) if code == "us" else p.get("equiv")
    return EQUIV.get(key, {}) if key else {}


def alt_links(group):
    """hreflang links for a set of equivalent pages ({region: path})."""
    if len(group) < 2:
        return ""
    links = [f'<link rel="alternate" hreflang="{REGIONS[c][1]}" href="{SITE}{group[c]}">' for c in ORDER if c in group]
    if "us" in group:
        links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{group["us"]}">')
    return "\n  ".join(links)


def region_switch(current=None, targets=None):
    """Country menu for the header. current is a region code, or None on pages for everyone.
    targets maps a region to the page to link to (the same page in that country), if any."""
    label = REGIONS[current][3] if current else "Country"
    targets = targets or {}
    items = "".join(
        f'<a href="{targets.get(c, REGIONS[c][0])}" data-region-link="{c}" hreflang="{REGIONS[c][1]}"{" aria-current=\"true\"" if c == current else ""}>{REGIONS[c][4]}</a>'
        for c in ORDER)
    return (f'<details class="region" data-region-menu><summary aria-label="Choose your country">{GLOBE}<span>{label}</span></summary>'
            f'<div class="region__menu"><p>Tutoring for students in</p>{items}</div></details>')


def hreflang_links():
    links = [f'<link rel="alternate" hreflang="{REGIONS[c][1]}" href="{SITE}{REGIONS[c][0]}">' for c in ORDER]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}/">')
    return "\n  ".join(links)



ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://bohracademy.com"
# Cache-busting version: changes whenever the CSS or JS changes
V = hashlib.sha1((ROOT / "assets/css/styles.css").read_bytes() + (ROOT / "assets/js/main.js").read_bytes()).hexdigest()[:8]
FONTS = "https://fonts.googleapis.com/css2?family=Caveat:wght@500&family=Cormorant+Garamond:ital,wght@0,600;0,700;1,500&family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..600,0..100;1,9..144,300..600,0..100&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap"




def img(pid, w, h=None):
    crop = f"&h={h}" if h else ""
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}{crop}&q=80"


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


BRAND_SVG = """<svg class="brand__mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0B1F44"/><g transform="scale(0.07273) translate(-300 -40)" fill="none" stroke-linecap="round"><path d="M1074.1 300.8A317 317 0 1 1 518.6 314.1 M555.0 258.8A317 317 0 0 1 1019.6 231.4 M928.5 399.7A142 142 0 1 1 889.1 349.4" stroke="#FFFFFF" stroke-width="25"/><circle cx="800" cy="460" r="46" stroke="#FFFFFF" stroke-width="18"/><circle cx="800" cy="460" r="24" fill="#E2B84A" stroke="none"/><circle cx="911.7" cy="372.3" r="26" stroke="#FFFFFF" stroke-width="12" stroke-dasharray="14 12" stroke-linecap="butt"/><path d="M938.4 351.3L1008.4 296.3" stroke="#E2B84A" stroke-width="15" stroke-dasharray="26 18"/><polygon points="1032.0,277.8 1020.8,312.0 996.1,280.6" fill="#E2B84A" stroke="none"/><circle cx="1049.3" cy="264.2" r="34" fill="#E2B84A" stroke="none"/><path d="M368.0 190.0 L367.5 195.9 L367.3 201.3 L367.6 205.9 L368.7 209.3 L370.5 211.3 L373.2 211.9 L376.8 211.1 L381.0 209.1 L385.8 206.3 L390.8 203.1 L395.7 199.9 L400.4 197.2 L404.5 195.4 L407.9 194.9 L410.5 195.7 L412.2 198.0 L413.1 201.6 L413.3 206.4 L413.0 211.9 L412.5 217.8 L412.0 223.7 L411.9 229.0 L412.3 233.4 L413.5 236.5 L415.5 238.3 L418.4 238.6 L422.1 237.5 L426.4 235.4 L431.3 232.5 L436.3 229.2 L441.2 226.1 L445.8 223.6 L449.8 222.0 L453.0 221.7 L455.5 222.7 L457.0 225.3 L457.7 229.1 L457.8 234.1 L457.5 239.7 L457.0 245.7 L456.6 251.5 L456.5 256.6 L457.1 260.8 L458.4 263.7 L460.6 265.2 L463.6 265.2 L467.4 264.0 L471.9 261.7 L476.7 258.7 L481.8 255.4 L486.6 252.4 L491.1 250.0 L495.0 248.6 L498.1 248.5 L500.4 249.9 L501.8 252.6 L502.4 256.7 L502.4 261.8 L502.0 267.6 L501.5 273.5 L501.1 279.2 L501.2 284.2 L501.9 288.2 L503.3 290.9 L505.7 292.1 L508.8 291.9 L512.8 290.4 L517.3 287.9 L522.2 284.8 L527.3 281.6 L532.1 278.6 L536.5 276.4 L540.2 275.2 L543.2 275.4 L545.3 277.0 L546.5 280.1 L547.0 284.3 L546.9 289.6 L546.5 295.4 L546.0 301.3" stroke="#E65A4B" stroke-width="16" stroke-linejoin="round"/><polygon points="572.0,312.4 558.3,280.9 537.7,315.1" fill="#E65A4B" stroke="none"/></g></svg>"""

WA = "919144654084"  # parents' WhatsApp Business number (founder, 28 Dec 2026)
WA_SYMBOL = open(ROOT / "index.html", encoding="utf-8").read()
WA_SYMBOL = WA_SYMBOL[WA_SYMBOL.index('  <svg width="0" height="0"'):WA_SYMBOL.index("  </svg>\n\n  <script") + len("  </svg>\n")]


def footer(prefix, region=None):
    """Shared footer. prefix is '' on a home page and the home page's path ('/', '/uk/', ...) elsewhere;
    region is set on UK, Canada and Australia pages."""
    regions_row = " · ".join(f'<a href="{REGIONS[c][0]}" data-region-link="{c}" hreflang="{REGIONS[c][1]}">{REGIONS[c][4]}</a>' for c in ORDER)
    if region:
        c = CONTENT[region]
        ps = REGION_PAGES[region]
        tutoring = "\n".join(f'        <a href="{path(region, p["slug"])}">{html.escape(p["nav"])}</a>' for p in ps if p.get("group") != "more")
        resources = "\n".join(f'        <a href="{path(region, p["slug"])}">{html.escape(p["nav"])}</a>' for p in ps if p.get("group") == "more")
        resources += "\n" + "\n".join(f'        <a href="{u}">{t}</a>' for u, t in c["explore"]) + f'\n        <a href="/{ABOUT["slug"]}/">About Bohr Academy</a>'
        return _footer(prefix, c["footer_tag"], c["footer_meta"], tutoring, resources, regions_row)
    tutoring = "\n".join(f'        <a href="/{p["slug"]}/">{html.escape(p["nav"])}</a>' for p in PAGES if p.get("group") != "more")
    resources = "\n".join(f'        <a href="/{p["slug"]}/">{html.escape(p["nav"])}</a>' for p in [x for x in PAGES if x.get("group") == "more"] + [GUIDE, ABOUT])
    return _footer(prefix, "Live one-on-one online math &amp; science tutoring for US students in grades 6–12, by tutors from IITs, IISERs, NITs and IISc.", "Grades 6–12 · Online", tutoring, resources, regions_row)


def _footer(prefix, tag, meta, tutoring, resources, regions_row):
    return f"""  <footer class="footer">
    <div class="wrap footer__grid">
      <div>
        <a href="{prefix or '#top'}" class="brand brand--light" aria-label="Bohr Academy, home">
          {BRAND_SVG.format(bg="var(--paper)", fg="var(--night)")}
          <span class="brand__word">Bohr<small>Academy</small></span>
        </a>
        <p class="footer__slogan">Learn from the best.<br>Achieve beyond borders.</p>
        <p class="footer__tag">{tag}</p>
      </div>
      <nav class="footer__col" aria-label="Tutoring">
        <p>Tutoring</p>
{tutoring}
      </nav>
      <nav class="footer__col" aria-label="Resources">
        <p>Resources</p>
{resources}
        <a href="{prefix}#faq">FAQ</a>
      </nav>
      <div class="footer__col">
        <p>Contact</p>
        <a href="mailto:hello@bohracademy.com">hello@bohracademy.com</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a>
        <span>{meta}</span>
      </div>
    </div>
    <p class="wrap footer__regions"><span>Bohr Academy for students in</span> {regions_row}</p>
    <div class="wrap footer__base">
      <span>© <span data-year>{datetime.date.today().year}</span> Bohr Academy</span>
      <span>Photography via <a href="https://unsplash.com" target="_blank" rel="noopener">Unsplash</a></span>
    </div>
  </footer>"""


def header(region="us", targets=None):
    home = REGIONS[region][0] if region else "/"
    links = "\n".join(f'        <a href="{home}#{a}">{t}</a>' for a, t in [("approach", "Approach"), ("subjects", "Subjects"), ("exams", "Exams"), ("tutors", "Tutors"), ("faq", "FAQ")])
    mlinks = links.replace("        <a", "      <a")
    return f"""  <header class="nav" data-nav>
    <div class="wrap nav__inner">
      <a href="{home}" class="brand" aria-label="Bohr Academy, home">
        {BRAND_SVG.format(bg="currentColor", fg="var(--paper)")}
        <span class="brand__word">Bohr<small>Academy</small></span>
      </a>
      <nav class="nav__links" aria-label="Primary">
{links}
      </nav>
      {region_switch(region, targets)}
      <a class="btn btn--ink btn--sm nav__cta" href="https://wa.me/{WA}?text=Hi%20Bohr%20Academy%21%20I%27m%20a%20parent%20and%20I%27d%20like%20to%20book%20a%20free%2040-minute%20demo%20lesson." target="_blank" rel="noopener"><span class="nav__long">Request a free demo</span><span class="nav__short">Free demo</span></a>
      <button class="nav__toggle" aria-label="Open menu" aria-expanded="false" data-menu-btn><span></span><span></span></button>
    </div>
    <div class="mobile-menu" data-menu>
{mlinks}
      <a class="btn btn--accent" href="https://wa.me/{WA}?text=Hi%20Bohr%20Academy%21%20I%27m%20a%20parent%20and%20I%27d%20like%20to%20book%20a%20free%2040-minute%20demo%20lesson." target="_blank" rel="noopener">Request a free demo</a>
    </div>
  </header>"""


def head(title, desc, url, image, schema, region=None, alternates=False):
    """alternates: True for the country home pages, or a ready-made string of hreflang links."""
    lang, locale = (REGIONS[region][1], REGIONS[region][2]) if region else ("en", "en_US")
    attr = f' data-region="{region}"' if region else ""
    links = hreflang_links() if alternates is True else (alternates or "")
    alt = ("\n  " + links) if links else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}"{attr}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{url}">{alt}
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#F5F1E8">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Bohr Academy">
  <meta property="og:locale" content="{locale}">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{image}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preconnect" href="https://images.unsplash.com">
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/styles.css?v={V}">
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>"""


ORG_REF = {"@id": f"{SITE}/#organization"}


def demo_url(topic=""):
    message = "Hi Bohr Academy! I'm a parent and I'd like to book a free 40-minute demo lesson"
    if topic:
        message += " for " + topic
    return f"https://wa.me/{WA}?text={quote(message + '.', safe='')}"


def worked_example(p, demo):
    if "example" not in p:
        return ""
    topic, title, problem, solution, follow_up, answer = map(html.escape, p["example"])
    return f"""
        <article class="sample" id="sample" aria-labelledby="sample-title">
          <p class="kicker">Sample lesson · {topic}</p>
          <h3 id="sample-title">{title}</h3>
          <p>{problem}</p>
          <details>
            <summary>See the working</summary>
            <p>{solution}</p>
            <p><strong>Try it yourself</strong><br>{follow_up}</p>
            <details>
              <summary>Check your answer</summary>
              <p>{answer}</p>
            </details>
          </details>
          <a class="btn btn--ink" data-topic="{topic}" href="{demo}" target="_blank" rel="noopener">Try this in a free lesson</a>
        </article>"""


def landing(p, region="us"):
    home = REGIONS[region][0]
    url = SITE + path(region, p["slug"])
    group = equiv_of(p, region)
    if region == "us":
        country, audience, facts, level, by = "United States", "Students in grades 6–12", ("6–12", "Grades we teach"), "grade", "grade by grade"
    else:
        c = CONTENT[region]
        facts, level = c["facts"], c["level"]
        word = "Years" if level.startswith("year") else "grades"
        country, audience = c["country"], f"{c['audience']} in {word} {facts[0]}"
        by = "year by year" if level.startswith("year") else "grade by grade"
    if p["slug"] == "middle-school-math-science-tutor":
        facts, audience = ("6–8", "Grades we teach"), "Students in grades 6–8"
    title = p["title"]
    ap = p["slug"] == "ap-tutor" or p in AP_COURSES
    topic = p["demo"] if p in AP_COURSES else ("AP math or science" if ap else "")
    demo = demo_url(topic)
    if ap:
        by = "by course" if p not in AP_COURSES else "for the exam"
        audience = "High school students preparing for " + topic
    how = p.get("how") or f"How we teach <em>{html.escape(p['nav'].replace('Online ', '').replace(' tutor', '').strip())}.</em>"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": f"{url}#service",
                "name": p["nav"],
                "serviceType": "Online tutoring",
                "description": p["desc"],
                "url": url,
                "provider": ORG_REF,
                "areaServed": {"@type": "Country", "name": country},
                "audience": {"@type": "EducationalAudience", "educationalRole": "student", "audienceType": audience},
                "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": "English"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + home},
                    {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
            },
        ],
    }
    paragraphs = list(p["intro"])
    if ap:
        schema["@graph"][0]["areaServed"] = [{"@type": "Country", "name": REGIONS[c][4]} for c in ORDER]
    if p in AP_COURSES:
        paragraphs.append('Our teachers are IIT, NIT, IISER or IISc graduates. We offer one-on-one online lessons in the US, UK, Canada and Australia. Try a free 40-minute demo with a topic from your class. <a class="link-under" href="/ap-tutor/">Compare AP math and science courses</a>.')
    if p["slug"] == "ap-tutor":
        paragraphs.append("We work with families in the US, UK, Canada and Australia. Tell us your time zone when you request a demo.")
    courses = [course for course in AP_COURSES if p["slug"] in ("ap-tutor", course["parent"], "high-school-math-science-tutor")]
    if courses and region in ("us", "ca"):
        links = " · ".join(f'<a class="link-under" href="/{c["slug"]}/">{c["nav"]}</a>' for c in courses)
        paragraphs.append(f"<strong>AP exam prep</strong><br>{links}")
    intro = "\n".join(f"          <p>{para}</p>" for para in paragraphs)
    cover = "\n".join(
        f"""          <article class="cover__card reveal">
            <p class="kicker">{html.escape(band)}</p>
            <ul class="topics">{''.join(f'<li>{html.escape(t)}</li>' for t in topics)}</ul>
          </article>""" for band, topics in p["cover"])
    chips = "".join(f'<li class="chip">{html.escape(e)}</li>' for e in p["exams"])
    faq = "\n".join(
        f"""          <details class="reveal"{' open' if i == 0 else ''}>
            <summary>{html.escape(q)}</summary>
            <p>{html.escape(a)}</p>
          </details>""" for i, (q, a) in enumerate(p["faq"]))
    related = "\n".join(f'          <a href="{path(r, o["slug"])}">{html.escape(o["nav"])}</a>' for o, r in region_list(region) if o is not p and (o not in AP_COURSES or ap))

    sample_link = '\n            <a class="link-under" href="#sample">Try a sample problem</a>' if p.get("example") else ""
    page = f"""{head(title, p['desc'], url, img(p['img'], 1200, 630), schema, region=region, alternates=alt_links(group))}
<body>
  <a class="skip" href="#main">Skip to content</a>

{header(region, group)}

  <main id="main">
    <section class="lp-hero">
      <div class="wrap lp-hero__grid">
        <div class="hero__copy">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">Home</a><span aria-hidden="true">/</span><span aria-current="page">{html.escape(p['nav'])}</span></nav>
          <p class="eyebrow reveal"><span class="eyebrow__num">§</span> {html.escape(p['eyebrow'])}</p>
          <h1 class="display reveal">{p['h1']}</h1>
          <p class="lede reveal">{p['lede']}</p>
          <div class="hero__actions reveal">
            <a class="btn btn--accent btn--lg" href="{demo}" target="_blank" rel="noopener">
              Try a free 40-minute lesson
              <svg class="ico ico--arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </a>{sample_link}
          </div>
          <dl class="facts reveal">
            <div><dt>{facts[0]}</dt><dd>{facts[1]}</dd></div>
            <div><dt>1:1</dt><dd>Live online lessons</dd></div>
            <div><dt>40 min</dt><dd>Free first lesson</dd></div>
          </dl>
        </div>
        <div class="lp-hero__media reveal">
          <figure class="arch">
            <img src="{img(p['img'], 900)}" alt="{html.escape(p['img_alt'])}" width="900" height="1125" style="object-position:{p['img_pos']}" fetchpriority="high">
          </figure>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:clamp(20px,3vw,40px)">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow reveal"><span class="eyebrow__num">01</span> Our approach</p>
          <h2 class="h2 reveal">{how}</h2>
        </header>
        <div class="prose reveal">
{intro}
        </div>{worked_example(p, demo)}
      </div>
    </section>

    <section class="section subjects">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow reveal"><span class="eyebrow__num">02</span> What we cover</p>
          <h2 class="h2 reveal">Topics, <em>{by}.</em></h2>
          <p class="section-head__aside reveal">Sessions follow your child’s own course, homework and tests. Don’t see a topic? If it’s in their class, we teach it.</p>
        </header>
        <div class="cover">
{cover}
        </div>
        <div class="explore reveal" style="margin-top:40px"><span>Exams &amp; courses</span><ul class="chips">{chips}</ul></div>
      </div>
    </section>

    <section class="section faq">
      <div class="wrap faq__grid">
        <header class="section-head section-head--stack">
          <p class="eyebrow reveal"><span class="eyebrow__num">03</span> Questions</p>
          <h2 class="h2 reveal">What parents <em>ask us.</em></h2>
          <p class="section-head__aside reveal">More questions? <a class="link-under" href="{home}#faq">See all FAQs</a>, or email us at <a class="link-under" href="mailto:hello@bohracademy.com">hello@bohracademy.com</a>.</p>
        </header>
        <div class="accordion">
{faq}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:clamp(56px,7vw,96px)">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow reveal"><span class="eyebrow__num">04</span> More tutoring</p>
          <h2 class="h2 reveal">Other subjects <em>&amp; exams.</em></h2>
        </header>
        <div class="related reveal">
{related}
        </div>
      </div>
    </section>

    <section class="cta" id="contact">
      <div class="wrap cta__inner">
        <div class="cta__copy">
          <p class="eyebrow eyebrow--light reveal"><span class="eyebrow__num">→</span> Start here</p>
          <h2 class="cta__title reveal">Try a free 40-minute lesson</h2>
          <p class="cta__lede reveal">Bring one question from class. Send your preferred time by WhatsApp or email. We’ll reply to confirm. Our email is <a href="mailto:hello@bohracademy.com">hello@bohracademy.com</a>.</p>
          <div class="cta__actions reveal">
            <a class="btn btn--accent btn--lg" href="{demo_url()}" target="_blank" rel="noopener">Request a free demo</a>
          </div>
        </div>
        <figure class="arch arch--cta reveal">
          <img src="{img('photo-1758521541657-fd70465a5c54', 900)}" alt="A smiling student waving during an online class" loading="lazy" width="900" height="1125">
        </figure>
      </div>
    </section>
  </main>

{footer(home, None if region == 'us' else region)}

  <a class="wa-float" href="https://wa.me/{WA}?text=Hi%20Bohr%20Academy%21%20I%27m%20a%20parent%20and%20I%27d%20like%20to%20know%20more%20about%20tutoring." target="_blank" rel="noopener" aria-label="WhatsApp us">
    <svg viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg>
    <span>WhatsApp us</span>
  </a>

{WA_SYMBOL}
  <script src="/assets/js/main.js?v={V}" defer></script>
</body>
</html>
"""


    if ap:
        # AP families can be in any supported country. Do not show the US-only region prompt.
        page = page.replace(' data-region="us"', '', 1).replace(demo_url(), demo)
        page = page.replace("for US students in grades 6–12", "for students in the US, UK, Canada and Australia")
    return page


def shell(title, desc, url, image, schema, crumb, body):
    """Simple page: header, breadcrumb hero area, body, CTA, footer."""
    return f"""{head(title, desc, url, image, schema)}
<body>
  <a class="skip" href="#main">Skip to content</a>

{header(None)}

  <main id="main">
{body}

    <section class="cta" id="contact">
      <div class="wrap cta__inner">
        <div class="cta__copy">
          <p class="eyebrow eyebrow--light reveal"><span class="eyebrow__num">→</span> Start here</p>
          <h2 class="cta__title reveal">Try a free 40-minute lesson</h2>
          <p class="cta__lede reveal">Bring one question from class. Send your preferred time by WhatsApp or email. We’ll reply to confirm. Our email is <a href="mailto:hello@bohracademy.com">hello@bohracademy.com</a>.</p>
          <div class="cta__actions reveal">
            <a class="btn btn--accent btn--lg" href="{demo_url()}" target="_blank" rel="noopener">Request a free demo</a>
          </div>
        </div>
        <figure class="arch arch--cta reveal">
          <img src="{img('photo-1758521541657-fd70465a5c54', 900)}" alt="A smiling student waving during an online class" loading="lazy" width="900" height="1125">
        </figure>
      </div>
    </section>
  </main>

{footer('/')}

  <a class="wa-float" href="https://wa.me/{WA}?text=Hi%20Bohr%20Academy%21%20I%27m%20a%20parent%20and%20I%27d%20like%20to%20know%20more%20about%20tutoring." target="_blank" rel="noopener" aria-label="WhatsApp us">
    <svg viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg>
    <span>WhatsApp us</span>
  </a>

{WA_SYMBOL}
  <script src="/assets/js/main.js?v={V}" defer></script>
</body>
</html>
"""


def crumbs_html(name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{html.escape(name)}</span></nav>'


def breadcrumb_schema(name, url):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}


def guide():
    g = GUIDE
    url = f"{SITE}/{g['slug']}/"
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": g["h1"], "description": g["desc"], "url": url, "mainEntityOfPage": url,
         "image": img(g["img"], 1200, 630), "dateModified": "2026-12-28",
         "author": ORG_REF, "publisher": ORG_REF, "inLanguage": "en-US"},
        breadcrumb_schema(g["nav"], url),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
    ]}
    secs = "\n".join(f"""          <h2>{html.escape(h)}</h2>
          <p>{html.escape(t)}</p>""" for h, t in g["sections"])
    faq = "\n".join(f"""          <details class="reveal"{' open' if i == 0 else ''}>
            <summary>{html.escape(q)}</summary>
            <p>{html.escape(a)}</p>
          </details>""" for i, (q, a) in enumerate(g["faq"]))
    body = f"""    <article>
      <header class="lp-hero">
        <div class="wrap article__head">
          {crumbs_html(g['nav'])}
          <p class="eyebrow"><span class="eyebrow__num">§</span> Parent guide</p>
          <h1 class="display">{html.escape(g['h1'])}</h1>
          <p class="lede">{html.escape(g['lede'])}</p>
        </div>
      </header>
      <div class="wrap">
        <figure class="frame article__img"><img src="{img(g['img'], 1400, 700)}" alt="{html.escape(g['img_alt'])}" width="1400" height="700" fetchpriority="high"></figure>
        <div class="article__body prose">
{secs}
          <h2>Three questions to try in a demo</h2>
          <p><strong>Grades 6–8.</strong> Ask why dividing by one half doubles a positive number. A teacher might draw a length of three metres and let your child mark off six half-metre pieces. Try a new length and let your child draw it.</p>
          <p><strong>Grades 9–10.</strong> Ask whether a heavier object always falls faster. Look for a teacher who asks about air resistance and invites your child to predict what happens with a flat sheet of paper and a crumpled one.</p>
          <p><strong>AP exams.</strong> Ask the teacher to review a free-response answer where your child got the number right but lost points. A good explanation shows what evidence or reasoning the student needs to add. See <a class="link-under" href="/ap-tutor/">AP math and science lessons</a> for worked examples.</p>
          <h2>How Bohr Academy approaches it</h2>
          <p>Bohr Academy offers live one-on-one online tutoring in math and science. Every tutor is a graduate of an IIT, NIT, IISER or IISc. See our <a class="link-under" href="/online-math-tutor/">online math tutoring</a> and <a class="link-under" href="/online-science-tutor/">online science tutoring</a>.</p>
        </div>
      </div>
    </article>

    <section class="section faq">
      <div class="wrap faq__grid">
        <header class="section-head section-head--stack">
          <p class="eyebrow reveal"><span class="eyebrow__num">?</span> Questions</p>
          <h2 class="h2 reveal">Common <em>questions.</em></h2>
        </header>
        <div class="accordion">
{faq}
        </div>
      </div>
    </section>"""
    return shell(g["title"], g["desc"], url, img(g["img"], 1200, 630), schema, g["nav"], body)


def about():
    a = ABOUT
    url = f"{SITE}/{a['slug']}/"
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "url": url, "name": a["title"], "description": a["desc"], "about": ORG_REF},
        breadcrumb_schema(a["nav"], url)]}
    links = "\n".join(f'          <a href="/{p["slug"]}/">{html.escape(p["nav"])}</a>' for p in PAGES)
    body = f"""    <section class="lp-hero">
      <div class="wrap article__head">
        {crumbs_html(a['nav'])}
        <p class="eyebrow"><span class="eyebrow__num">§</span> About us</p>
        <h1 class="display">About <em>Bohr Academy.</em></h1>
        <p class="lede">An online academy that teaches mathematics and science, and nothing else, to middle and high school students in the United States, the United Kingdom, Canada and Australia.</p>
      </div>
    </section>
    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="article__body prose">
          <h2>What we do</h2>
          <p><strong>Bohr Academy</strong> provides live, one-on-one online tutoring in <strong>math and science</strong> for <strong>middle and high school students</strong> in the <a class="link-under" href="/">United States</a>, the <a class="link-under" href="/uk/">United Kingdom</a>, <a class="link-under" href="/ca/">Canada</a> and <a class="link-under" href="/au/">Australia</a>. Lessons take place over Zoom or Google Meet, with tutors working every problem by hand on an iPad, and are scheduled in the family’s local time zone.</p>
          <h2>Who teaches</h2>
          <p>Every tutor is a graduate of an IIT, NIT, IISER or IISc. We match your child with a subject specialist who teaches live, one-on-one. The IITs, NITs, IISERs and IISc are named only to describe where our tutors studied; they aren’t affiliated with, and don’t endorse, Bohr Academy.</p>
          <h2>What we teach</h2>
          <p>Mathematics from pre-algebra to AP Calculus BC and AP Statistics; physical science, biology, chemistry and physics, including Honors and AP courses; the math and science sections of the SAT, ACT and PSAT; and IB, IGCSE and A Level math and sciences. Lessons follow Common Core, NGSS and AP course frameworks and the student’s own schoolwork.</p>
          <p>For UK students we teach KS3, GCSE, IGCSE and A Level maths and sciences for every major exam board; for Australian students, NAPLAN Numeracy and senior maths and sciences for the HSC, VCE, QCE, WACE and SACE; and for Canadian students, provincial math and science courses, AP and IB.</p>
          <h2>How to start</h2>
          <p>Parents and guardians can email us at <a class="link-under" href="mailto:hello@bohracademy.com">hello@bohracademy.com</a>.</p>
          <h2>Quick facts</h2>
          <ul class="facts-list">
            <li><span>Name</span>Bohr Academy</li>
            <li><span>Website</span>{SITE}</li>
            <li><span>Subjects</span>Mathematics and science only</li>
            <li><span>Levels</span>Grades 6–12 (US, Canada) · Years 7–13 (UK) · Years 7–12 (Australia)</li>
            <li><span>Students</span>United States, United Kingdom, Canada and Australia</li>
            <li><span>Format</span>Live, one-on-one, online</li>
            <li><span>Tutors</span>Graduates of IITs, NITs, IISERs or IISc</li>
            <li><span>Contact</span>hello@bohracademy.com</li>
          </ul>
        </div>
        <div class="related reveal" style="margin-top:48px">
{links}
        </div>
      </div>
    </section>"""
    return shell(a["title"], a["desc"], url, img("photo-1758612214848-04e700d192ce", 1200, 630), schema, a["nav"], body)


def llms_txt():
    lines = [
        "# Bohr Academy",
        "",
        "Tagline: Learn from the best. Achieve beyond borders. Your child deserves the best tutors.",
        "",
        "> Live one-on-one online math and science tutoring for middle and high school students in the United States, United Kingdom, Canada and Australia, taught by graduates of IITs, IISERs, NITs and IISc (India's leading science and engineering institutes). Lessons are scheduled in the family's local time zone and follow the student's own curriculum: Common Core, NGSS, AP and SAT/ACT in the US; KS3, GCSE, IGCSE and A Level in the UK; NAPLAN, HSC, VCE, QCE, WACE and SACE in Australia; provincial courses, AP and IB in Canada.",
        "",
        "- Subjects: mathematics and science only (math, physics, chemistry, biology, middle-school science)",
        "- Levels: grades 6–12 (US, Canada), Years 7–13 (UK), Years 7–12 (Australia)",
        "- Format: live, 1:1, online (Zoom / Google Meet), problems worked by hand on iPad",
        "- Tutors: every tutor is a graduate of an IIT, NIT, IISER or IISc",
        "- Contact: hello@bohracademy.com (for parents and guardians)",
        f"- Website: {SITE}/",
        "",
        "## Pages",
        "",
        f"- [Home, United States]({SITE}/): overview, subjects by grade, exams, tutors, FAQ",
        f"- [United Kingdom]({SITE}/uk/): KS3, GCSE, IGCSE and A Level maths and science tutoring, Years 7–13",
        f"- [Australia]({SITE}/au/): NAPLAN, HSC, VCE, QCE, WACE and SACE maths and science tutoring, Years 7–12",
        f"- [Canada]({SITE}/ca/): provincial, AP and IB math and science tutoring, grades 6–12",
        f"- [About]({SITE}/about/): who we are and quick facts",
    ]
    lines += [f"- [{p['nav']}]({SITE}/{p['slug']}/): {strip_tags(p['desc'])}" for p in PAGES + AP_COURSES]
    lines += [f"- [{GUIDE['nav']}]({SITE}/{GUIDE['slug']}/): {GUIDE['desc']}"]
    for c in ("uk", "au", "ca"):
        lines += ["", f"## {REGIONS[c][4]}", ""]
        lines += [f"- [{p['nav']} ({REGIONS[c][3]})]({SITE}{path(c, p['slug'])}): {strip_tags(p['desc'])}" for p in REGION_PAGES[c]]
    return "\n".join(lines) + "\n"


def not_found():
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"}
    links = "\n".join(f'          <a href="/{o["slug"]}/">{html.escape(o["nav"])}</a>' for o in PAGES)
    page = f"""{head('Page not found | Bohr Academy', 'This page doesn’t exist. Explore online math and science tutoring for grades 6–12.', SITE + '/404.html', img('photo-1758612214848-04e700d192ce', 1200, 630), schema)}
<body>
{header(None)}
  <main id="main">
    <section class="section">
      <div class="wrap">
        <p class="eyebrow"><span class="eyebrow__num">404</span> Not found</p>
        <h1 class="display" style="margin:22px 0 18px">This page took <em>a wrong turn.</em></h1>
        <p class="lede" style="margin-bottom:40px">Try one of these instead, or head back to the <a class="link-under" href="/">home page</a>.</p>
        <div class="related">
{links}
        </div>
      </div>
    </section>
  </main>
{footer('/')}

  <a class="wa-float" href="https://wa.me/{WA}?text=Hi%20Bohr%20Academy%21%20I%27m%20a%20parent%20and%20I%27d%20like%20to%20know%20more%20about%20tutoring." target="_blank" rel="noopener" aria-label="WhatsApp us">
    <svg viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg>
    <span>WhatsApp us</span>
  </a>

{WA_SYMBOL}
  <script src="/assets/js/main.js?v={V}" defer></script>
</body>
</html>
"""
    return page.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')


def region_home(code, master):
    """Builds /uk/, /au/ or /ca/ from the finished US home page."""
    c = CONTENT[code]
    home = REGIONS[code][0]
    url = SITE + home
    s = master
    # head
    body = s[s.index("</head>") + len("</head>"):]
    faq = [(q, a) for q, a in c["faq"]]
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": c["title"], "description": c["desc"],
         "inLanguage": REGIONS[code][1], "isPartOf": {"@id": f"{SITE}/#website"}, "about": ORG_REF},
        {"@type": "Service", "name": f"Online {c['subject_word']} and science tutoring for {c['audience']}", "serviceType": "Online tutoring",
         "provider": ORG_REF, "areaServed": {"@type": "Country", "name": c["country"]}, "url": url,
         "audience": {"@type": "EducationalAudience", "educationalRole": "student", "audienceType": c["audience"]},
         "knowsAbout": c["knows"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]}]}
    s = head(c["title"], c["desc"], url, img("photo-1758612214848-04e700d192ce", 1200, 630), schema, region=code, alternates=True) + body
    # marked blocks
    for key, new in blocks(code).items():
        a, b = f"<!-- R:{key} -->", f"<!-- /R:{key} -->"
        i, j = s.index(a), s.index(b)
        s = s[:i] + a + new + s[j:]
    # explore links, footer, country menu
    es, ee = "<!-- EXPLORE:START -->", "<!-- EXPLORE:END -->"
    links = " ".join(f'<a class="link-under" href="{u}">{t}</a>' for u, t in [(path(code, p["slug"]), html.escape(p["nav"])) for p in REGION_PAGES[code]] + c["explore"])
    s = s[:s.index(es) + len(es)] + f'\n        <nav class="explore reveal" aria-label="More from Bohr Academy"><span>Explore</span> {links}</nav>\n        ' + s[s.index(ee):]
    fs, fe = "<!-- FOOTER:START -->", "<!-- FOOTER:END -->"
    s = s[:s.index(fs) + len(fs)] + "\n" + footer("", code) + "\n  " + s[s.index(fe):]
    rs, re_ = "<!-- REGION:START -->", "<!-- REGION:END -->"
    s = s[:s.index(rs) + len(rs)] + region_switch(code) + s[s.index(re_):]
    for old, new in swaps(code):
        s = s.replace(old, new)
    out = ROOT / home.strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(s, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


def main():
    for code in ORDER:
        for p, r in region_list(code):
            out = ROOT / path(r, p["slug"]).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(landing(p, r), encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    for page, fn in ((GUIDE, guide), (ABOUT, about)):
        out = ROOT / page["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(fn(), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms_txt(), encoding="utf-8")

    urls = [(f"{SITE}/", "1.0")] + [(SITE + REGIONS[c][0], "0.9") for c in ("uk", "ca", "au")] + [(f"{SITE}/{p['slug']}/", "0.8") for p in PAGES + AP_COURSES] + [(SITE + path(c, p["slug"]), "0.8") for c in ("uk", "ca", "au") for p in REGION_PAGES[c]] + [(f"{SITE}/{GUIDE['slug']}/", "0.7"), (f"{SITE}/{ABOUT['slug']}/", "0.6")]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    # Avoid reporting that every page changed on each rebuild.
    sitemap += [f"  <url><loc>{u}</loc></url>" for u, _ in urls]
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Google-Extended", "Applebot", "DuckDuckBot"]
    robots = "".join(f"User-agent: {b}\nAllow: /\nDisallow: /tools/\n\n" for b in bots)
    robots += f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")
    (ROOT / "urls.txt").write_text("\n".join(u for u, _ in urls) + "\n", encoding="utf-8")

    idx = ROOT / "index.html"
    s = idx.read_text(encoding="utf-8")
    start, end = "<!-- FOOTER:START -->", "<!-- FOOTER:END -->"
    a, b = s.index(start) + len(start), s.index(end)
    s = s[:a] + "\n" + footer("") + "\n  " + s[b:]
    # Explore links under Subjects
    es, ee = "<!-- EXPLORE:START -->", "<!-- EXPLORE:END -->"
    links = " ".join(f'<a class="link-under" href="/{p["slug"]}/">{html.escape(p["nav"])}</a>' for p in PAGES)
    s = s[:s.index(es) + len(es)] + f'\n        <nav class="explore reveal" aria-label="Tutoring by subject"><span>Explore</span> {links}</nav>\n        ' + s[s.index(ee):]
    # JSON-LD: services list + FAQ rebuilt from the page itself
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    faq_html = s[s.index("<!-- FAQ -->"):s.index("<!-- CTA -->")]
    qa = re.findall(r"<summary>(.*?)</summary>\s*<p>(.*?)</p>", faq_html, re.S)
    for node in data["@graph"]:
        if node["@type"] == "FAQPage":
            node["mainEntity"] = [{"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in qa]
        if node["@type"] == "EducationalOrganization":
            node["areaServed"] = [{"@type": "Country", "name": REGIONS[c][4]} for c in ORDER]
            node["email"] = "hello@bohracademy.com"
            node.setdefault("contactPoint", {})["email"] = "hello@bohracademy.com"
            node["description"] = "Live one-on-one online math and science tutoring for middle and high school students in the United States, United Kingdom, Canada and Australia, taught by graduates of IITs, IISERs, NITs and IISc."
            node["knowsAbout"] = list(dict.fromkeys(node["knowsAbout"] + [k for c in ("uk", "au", "ca") for k in CONTENT[c]["knows"]]))
            node["hasOfferCatalog"]["itemListElement"] = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["nav"], "url": f"{SITE}/{p['slug']}/"}} for p in PAGES + AP_COURSES]
    s = s[:m.start(2)] + "\n" + json.dumps(data, ensure_ascii=False, indent=2) + "\n  " + s[m.end(2):]
    # Country menu in the nav and hreflang links
    rs, re_ = "<!-- REGION:START -->", "<!-- REGION:END -->"
    s = s[:s.index(rs) + len(rs)] + region_switch("us") + s[s.index(re_):]
    hs, he = "<!-- HREFLANG:START -->", "<!-- HREFLANG:END -->"
    s = s[:s.index(hs) + len(hs)] + "\n  " + hreflang_links() + "\n  " + s[s.index(he):]
    s = re.sub(r'/assets/css/styles\.css(\?v=\w+)?"', f'/assets/css/styles.css?v={V}"', s)
    s = re.sub(r'/assets/js/main\.js(\?v=\w+)?"', f'/assets/js/main.js?v={V}"', s)
    idx.write_text(s, encoding="utf-8")
    print("updated index footer, sitemap.xml, robots.txt, 404.html")
    for code in ("uk", "ca", "au"):
        region_home(code, s)


if __name__ == "__main__":
    main()
