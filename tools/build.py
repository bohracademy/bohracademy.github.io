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
from pages import PAGES  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://scholarbridgetutors.github.io"
WA = "917363025254"
TODAY = datetime.date.today().isoformat()
# Cache-busting version: changes whenever the CSS or JS changes
V = hashlib.sha1((ROOT / "assets/css/styles.css").read_bytes() + (ROOT / "assets/js/main.js").read_bytes()).hexdigest()[:8]
FONTS = "https://fonts.googleapis.com/css2?family=Caveat:wght@500&family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..600,0..100;1,9..144,300..600,0..100&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap"


def wa(text):
    return f"https://wa.me/{WA}?text={quote(text)}"


def img(pid, w, h=None):
    crop = f"&h={h}" if h else ""
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}{crop}&q=80"


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


BRAND_SVG = """<svg class="brand__mark" viewBox="0 0 64 64" aria-hidden="true">
          <rect width="64" height="64" rx="14" fill="{bg}"/>
          <path d="M12 44 Q32 8 52 44" fill="none" stroke="{fg}" stroke-width="4" stroke-linecap="round"/>
          <path d="M8 44 H56" stroke="var(--accent)" stroke-width="4" stroke-linecap="round"/>
          <path d="M22 30 V44 M32 26 V44 M42 30 V44" stroke="{fg}" stroke-width="2.5" stroke-linecap="round" opacity=".55"/>
        </svg>"""

WA_SYMBOL = open(ROOT / "index.html", encoding="utf-8").read()
WA_SYMBOL = WA_SYMBOL[WA_SYMBOL.index('  <svg width="0" height="0"'):WA_SYMBOL.index("  </svg>\n\n  <script") + len("  </svg>\n")]


def footer(prefix):
    """Shared footer. prefix is '' on the home page and '/' elsewhere."""
    tutoring = "\n".join(f'        <a href="/{p["slug"]}/">{html.escape(p["nav"])}</a>' for p in PAGES)
    return f"""  <footer class="footer">
    <div class="wrap footer__grid">
      <div>
        <a href="{prefix or '#top'}" class="brand brand--light" aria-label="Scholar Bridge Tutor, home">
          {BRAND_SVG.format(bg="var(--paper)", fg="var(--night)")}
          <span class="brand__word">Scholar Bridge<small>Tutor</small></span>
        </a>
        <p class="footer__tag">Live one-on-one online math &amp; science tutoring for US students in grades 6–12, by tutors from IIT, IISc, IISER and NIT.</p>
      </div>
      <nav class="footer__col" aria-label="Tutoring">
        <p>Tutoring</p>
{tutoring}
      </nav>
      <nav class="footer__col" aria-label="Explore">
        <p>Explore</p>
        <a href="{prefix}#approach">Approach</a>
        <a href="{prefix}#subjects">Subjects</a>
        <a href="{prefix}#exams">Exams</a>
        <a href="{prefix}#tutors">Tutors</a>
        <a href="{prefix}#faq">FAQ</a>
      </nav>
      <div class="footer__col">
        <p>Contact</p>
        <a href="{wa('Hi Scholar Bridge Tutor! I’d like to book a demo lecture.')}" data-demo target="_blank" rel="noopener">Book a demo lecture</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp · +91 73630 25254</a>
        <span>Grades 6–12 · Online</span>
      </div>
    </div>
    <div class="wrap footer__base">
      <span>© <span data-year>{datetime.date.today().year}</span> Scholar Bridge Tutor</span>
      <span>Photography via <a href="https://unsplash.com" target="_blank" rel="noopener">Unsplash</a></span>
    </div>
  </footer>"""


def header():
    links = "\n".join(f'        <a href="/#{a}">{t}</a>' for a, t in [("approach", "Approach"), ("subjects", "Subjects"), ("exams", "Exams"), ("tutors", "Tutors"), ("how", "How it works"), ("faq", "FAQ")])
    mlinks = links.replace("        <a", "      <a")
    demo = wa("Hi Scholar Bridge Tutor! I’d like to book a demo lecture.")
    return f"""  <header class="nav" data-nav>
    <div class="wrap nav__inner">
      <a href="/" class="brand" aria-label="Scholar Bridge Tutor, home">
        {BRAND_SVG.format(bg="currentColor", fg="var(--paper)")}
        <span class="brand__word">Scholar Bridge<small>Tutor</small></span>
      </a>
      <nav class="nav__links" aria-label="Primary">
{links}
      </nav>
      <a class="btn btn--ink btn--sm nav__cta" href="{demo}" data-demo target="_blank" rel="noopener">Book a demo lecture</a>
      <button class="nav__toggle" aria-label="Open menu" aria-expanded="false" data-menu-btn><span></span><span></span></button>
    </div>
    <div class="mobile-menu" data-menu>
{mlinks}
      <a class="btn btn--accent" href="{demo}" data-demo target="_blank" rel="noopener">Book a demo lecture</a>
      <a class="btn btn--line" href="https://wa.me/{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a>
    </div>
  </header>"""


def head(title, desc, url, image, schema):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#F5F1E8">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Scholar Bridge Tutor">
  <meta property="og:locale" content="en_US">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{image}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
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


def landing(p):
    url = f"{SITE}/{p['slug']}/"
    title = p["title"]
    h1_text = strip_tags(p["h1"])
    demo_link = wa(f"Hi Scholar Bridge Tutor! I’d like to book a demo lecture ({p['demo']}).")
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
                "areaServed": {"@type": "Country", "name": "United States"},
                "audience": {"@type": "EducationalAudience", "educationalRole": "student", "audienceType": "Students in grades 6–12"},
                "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": "English"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
            },
        ],
    }
    intro = "\n".join(f"          <p>{para}</p>" for para in p["intro"])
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
    related = "\n".join(f'          <a href="/{o["slug"]}/">{html.escape(o["nav"])}</a>' for o in PAGES if o is not p)

    return f"""{head(title, p['desc'], url, img(p['img'], 1200, 630), schema)}
<body>
  <a class="skip" href="#main">Skip to content</a>

{header()}

  <main id="main">
    <section class="lp-hero">
      <div class="wrap lp-hero__grid">
        <div class="hero__copy">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{html.escape(p['nav'])}</span></nav>
          <p class="eyebrow reveal"><span class="eyebrow__num">§</span> {html.escape(p['eyebrow'])}</p>
          <h1 class="display reveal">{p['h1']}</h1>
          <p class="lede reveal">{p['lede']}</p>
          <div class="hero__actions reveal">
            <a class="btn btn--accent btn--lg" href="{demo_link}" data-demo="{html.escape(p['demo'])}" target="_blank" rel="noopener">
              Book a demo lecture
              <svg class="ico ico--arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </a>
            <a class="link-under" href="https://wa.me/{WA}" target="_blank" rel="noopener">or chat on WhatsApp</a>
          </div>
          <dl class="facts reveal">
            <div><dt>6–12</dt><dd>Grades we teach</dd></div>
            <div><dt>1:1</dt><dd>Live online lessons</dd></div>
            <div><dt>Top</dt><dd>IIT · IISc · IISER · NIT tutors</dd></div>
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
          <h2 class="h2 reveal">How we teach <em>{html.escape(p['nav'].replace('Online ', '').replace(' tutor', '').strip())}.</em></h2>
        </header>
        <div class="prose reveal">
{intro}
        </div>
      </div>
    </section>

    <section class="section subjects">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow reveal"><span class="eyebrow__num">02</span> What we cover</p>
          <h2 class="h2 reveal">Topics, <em>grade by grade.</em></h2>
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
          <p class="section-head__aside reveal">More questions? <a class="link-under" href="/#faq">See all FAQs</a> or <a class="link-under" href="https://wa.me/{WA}" target="_blank" rel="noopener">ask on WhatsApp</a>.</p>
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
          <h2 class="cta__title reveal">See it for yourself in <em>a demo lecture.</em></h2>
          <p class="cta__lede reveal">Tell us your child’s grade and course. We’ll match a specialist tutor and set up a demo lecture at a time that suits you.</p>
          <div class="cta__actions reveal">
            <a class="btn btn--accent btn--lg" href="{demo_link}" data-demo="{html.escape(p['demo'])}" target="_blank" rel="noopener">Book a demo lecture</a>
            <a class="btn btn--line-light btn--lg" href="https://wa.me/{WA}" target="_blank" rel="noopener"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg> WhatsApp us</a>
          </div>
        </div>
        <figure class="arch arch--cta reveal">
          <img src="{img('photo-1758521541657-fd70465a5c54', 900)}" alt="A smiling student waving during an online class" loading="lazy" width="900" height="1125">
        </figure>
      </div>
    </section>
  </main>

{footer('/')}

  <a class="wa-float" href="https://wa.me/{WA}?text={quote('Hi Scholar Bridge Tutor! I’d like to know more about tutoring.')}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">
    <svg viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"/></svg>
    <span>Chat with us</span>
  </a>

{WA_SYMBOL}
  <script src="/assets/js/main.js?v={V}" defer></script>
</body>
</html>
"""


def not_found():
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"}
    links = "\n".join(f'          <a href="/{o["slug"]}/">{html.escape(o["nav"])}</a>' for o in PAGES)
    page = f"""{head('Page not found | Scholar Bridge Tutor', 'This page doesn’t exist. Explore online math and science tutoring for grades 6–12.', SITE + '/404.html', img('photo-1758612214848-04e700d192ce', 1200, 630), schema)}
<body>
{header()}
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
{WA_SYMBOL}
  <script src="/assets/js/main.js?v={V}" defer></script>
</body>
</html>
"""
    return page.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')


def main():
    for p in PAGES:
        out = ROOT / p["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(landing(p), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))

    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")

    urls = [(f"{SITE}/", "1.0")] + [(f"{SITE}/{p['slug']}/", "0.8") for p in PAGES]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u, pr in urls]
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

    idx = ROOT / "index.html"
    s = idx.read_text(encoding="utf-8")
    start, end = "<!-- FOOTER:START -->", "<!-- FOOTER:END -->"
    a, b = s.index(start) + len(start), s.index(end)
    s = s[:a] + "\n" + footer("") + "\n  " + s[b:]
    s = re.sub(r'/assets/css/styles\.css(\?v=\w+)?"', f'/assets/css/styles.css?v={V}"', s)
    s = re.sub(r'/assets/js/main\.js(\?v=\w+)?"', f'/assets/js/main.js?v={V}"', s)
    idx.write_text(s, encoding="utf-8")
    print("updated index footer, sitemap.xml, robots.txt, 404.html")


if __name__ == "__main__":
    main()
