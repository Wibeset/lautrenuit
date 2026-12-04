"""Builds lautrenuit.app in English, French and Spanish: the three home pages, support, privacy, the guides,
404.html, sitemap.xml and llms.txt. Every word is in content.py; edit it there, then run:

    python3 scripts/site/build.py .

The pages and their layout come from Coutume's site (../coutume): the home page is split in two, the words on the
left and one big phone on the right whose screen follows the section you're reading (assets/main.js).
"""
import json, os, re, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import L10N, SCREENS, HOME, SUPPORT, PRIVACY, GUIDES, LLMS_INTRO

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://lautrenuit.app/"
NAME_APP = "L’autre nuit"
DATE = "2026-11-28"
LANGS = ("en", "fr", "es")
PREFIX = {"en": "", "fr": "fr/", "es": "es/"}
NAME = {"en": "English", "fr": "Français", "es": "Español"}
LOCALE = {"en": "en_CA", "fr": "fr_CA", "es": "es_MX"}
OG = {"en": "og-en.png", "fr": "og-fr.png", "es": "og-es.png"}
SUPPORT_PATH = {"en": "support/", "fr": "fr/assistance/", "es": "es/soporte/"}
PRIVACY_PATH = {"en": "privacy/", "fr": "fr/confidentialite/", "es": "es/privacidad/"}

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1ZM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.2 1.1.1 2.3-.6 3-1.5Z" fill="currentColor"/></svg>'
HEART = '<path d="M12 21.6 10.3 20C4.2 14.5 0 10.8 0 6.3 0 2.7 2.8 0 6.3 0c2 0 4 .9 5.7 2.5C13.7.9 15.7 0 17.7 0 21.2 0 24 2.7 24 6.3c0 4.5-4.2 8.2-10.3 13.7Z"/>'

# The feature icons, in the order of HOME[lang]["features"], two-tone in the app's colours.
ICONS = [
    ("#b9a6ff", '<path d="M15.5 3.5a8.5 8.5 0 1 0 5 15.3A9 9 0 0 1 15.5 3.5Z" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M17.5 7.5v4M15.5 9.5h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'),
    ("#ff6f7d", '<circle cx="12" cy="12" r="9" fill="currentColor" fill-opacity=".2"/><circle cx="12" cy="12" r="4" fill="currentColor"/>'),
    ("#9ad14b", '<rect x="8.5" y="2.5" width="7" height="12" rx="3.5" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.7"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'),
    ("#5ad4e6", '<circle cx="7" cy="8" r="3.5" fill="currentColor"/><circle cx="17" cy="8" r="3.5" fill="currentColor" fill-opacity=".2"/><circle cx="7" cy="17" r="3.5" fill="currentColor" fill-opacity=".2"/><circle cx="17" cy="17" r="3.5" fill="currentColor" fill-opacity=".2"/>'),
    ("#f5c96a", '<path d="M12 2.5c.8 4.8 4.7 8.7 9.5 9.5-4.8.8-8.7 4.7-9.5 9.5-.8-4.8-4.7-8.7-9.5-9.5 4.8-.8 8.7-4.7 9.5-9.5Z" fill="currentColor" fill-opacity=".25" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'),
    ("#f29a5c", '<path d="M6 10a6 6 0 0 1 12 0c0 4 1.5 5.5 2.5 6.5h-17C4.5 15.5 6 14 6 10Z" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M10 19.5a2 2 0 0 0 4 0" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'),
    ("#ffd23f", '<rect x="3" y="3" width="18" height="18" rx="4" fill="currentColor" fill-opacity=".2"/><path d="M7.5 17v-3M12 17v-6M16.5 17V7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    ("#9ad14b", '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2.5" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.7"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'),
    ("#a7b8ff", '<path d="M7 19h10.5a4.5 4.5 0 0 0 .6-8.96A6.5 6.5 0 0 0 5.6 8.6 5.2 5.2 0 0 0 7 19Z" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'),
    ("#ff7eb6", '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4H10l2 2.5h5.5A2.5 2.5 0 0 1 20 9v8.5a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17.5Z" fill="currentColor" fill-opacity=".2" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M12 10v6m-2.5-2.5L12 16l2.5-2.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'),
]


def esc(s):
    return escape(s, quote=True)


def plain(html):
    return re.sub(r"<[^>]+>", "", html)


def fr_text(html):
    """French typography in text only (never inside tags): no-break spaces before ? ! : ; » and after «."""
    parts = re.split(r"(<[^>]+>)", html)
    for i in range(0, len(parts), 2):
        t = parts[i]
        t = re.sub(r" ([?!:;»])", r"&nbsp;\1", t)
        t = t.replace("« ", "«&nbsp;")
        parts[i] = t
    return "".join(parts)


def depth_pre(path):
    """The relative prefix back to the site root from a page at <path> (e.g. 'fr/assistance/')."""
    return "../" * path.count("/")


def guide_path(g, lang):
    return PREFIX[lang] + g["slug"][lang] + "/"


GUIDE_BY_KEY = {g["key"]: g for g in GUIDES}


# ------------------------------------------------------------------ Shared pieces
def head(lang, path, alts, title, desc, ld):
    pre = depth_pre(path)
    links = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alts.items())
    others = "\n".join(f'  <meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in alts if l != lang)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title, quote=False)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{SITE}{path}">
{links}
  <link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0a0a0b">
  <link rel="icon" href="{pre}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="{pre}assets/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{pre}assets/apple-touch-icon.png">
  <link rel="manifest" href="{pre}site.webmanifest">
  <link rel="preload" href="{pre}assets/fonts/headland-one-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{pre}assets/style.min.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{NAME_APP}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:locale" content="{LOCALE[lang]}">
{others}
  <meta property="og:image" content="{SITE}assets/{OG[lang]}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(HOME[lang]["title"])}">
  <meta name="twitter:card" content="summary_large_image">
  <script>document.documentElement.classList.add("js")</script>
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip" href="#main">{L10N[lang]["skip"]}</a>
'''


def footer(lang, path, alts, current=None, indent="  "):
    pre = depth_pre(path)
    t = L10N[lang]
    home = pre + PREFIX[lang]
    items = [(pre + SUPPORT_PATH[lang], t["support"], current == "support", ""),
             (pre + PRIVACY_PATH[lang], t["privacy"], current == "privacy", ""),
             ("#guides" if current == "home" else (home or "./") + "#guides", t["guides"], False, "")]
    for l in LANGS:
        if l != lang:
            items.append((pre + alts[l] or "./", NAME[l], False, f' hreflang="{l}" lang="{l}"'))
    nav = "\n".join(f'{indent}    <a href="{h}"{" aria-current=\"page\"" if cur else ""}{a}>{label}</a>' for h, label, cur, a in items)
    heart = f'<svg class="heart" viewBox="0 0 24 22" role="img" aria-label="{t["love"]}">{HEART}</svg>'
    return f'''{indent}<footer>
{indent}  <nav aria-label="{t["footer"]}">
{nav}
{indent}  </nav>
{indent}  <p>{t["made"].format(heart=heart)}</p>
{indent}</footer>
'''


def breadcrumb(lang, path, label):
    pre = depth_pre(path)
    return f'''      <nav class="breadcrumb" aria-label="{L10N[lang]["crumbs"]}">
        <ol>
          <li><a href="{pre + PREFIX[lang] or "./"}"><img src="{pre}assets/icon.png" width="20" height="20" alt="">{NAME_APP}</a></li>
          <li aria-current="page">{label}</li>
        </ol>
      </nav>
'''


ORG = {"@type": "Organization", "@id": SITE + "#organization", "name": "Wibeset", "url": "https://wibeset.ca",
       "logo": SITE + "assets/icon.png"}


def site_nodes(lang):
    return [ORG,
            {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": NAME_APP, "publisher": {"@id": SITE + "#organization"}},
            {"@type": "MobileApplication", "@id": SITE + "#app", "name": NAME_APP, "operatingSystem": "iOS",
             "applicationCategory": "LifestyleApplication", "url": SITE + PREFIX[lang], "publisher": {"@id": SITE + "#organization"}}]


def crumbs_ld(lang, name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": NAME_APP, "item": SITE + PREFIX[lang]},
        {"@type": "ListItem", "position": 2, "name": plain(name), "item": SITE + path}]}


def finish(lang, html):
    if lang == "fr":
        i = html.index("<body>")
        html = html[:i] + fr_text(html[i:])
    return html


def write(path, html):
    full = os.path.join(ROOT, path, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(html)


def shot_fig(screen, lang, pre):
    alt = HOME[lang]["alts"][screen]
    return f'<figure class="device shot"><img src="{pre}assets/screens/{lang}/{screen}.webp" width="750" height="1630" alt="{esc(alt)}" loading="lazy" decoding="async"></figure>'


def preview(lang, pre):
    imgs = "\n".join(
        f'      <img src="{pre}assets/screens/{lang}/{s}.webp" width="750" height="1630" alt="{esc(HOME[lang]["alts"][s])}" data-screen="{s}" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} decoding="async">'
        for i, s in enumerate(SCREENS))
    return f'''  <!-- Captured from the simulator with the sample dreams (scripts/capture-screens.sh). main.js shows the screen of the section being read. -->
  <aside class="preview" aria-label="{L10N[lang]["aside"]}">
    <div class="device">
{imgs}
    </div>
  </aside>
'''


def ending(lang, path, related):
    t = L10N[lang]
    pre = depth_pre(path)
    rows = "\n".join(f'          <li><span class="name"><a href="{pre + p}">{label}</a></span><p>{text}</p></li>' for p, label, text in related)
    q = t["q"].format(home=pre + PREFIX[lang], support=pre + SUPPORT_PATH[lang])
    return f'''      <section>
        <p><strong>{t["cta"]}</strong></p>
      </section>
      <section>
        <h2>{t["related"]}</h2>
        <ul class="rows">
{rows}
        </ul>
      </section>
      <section>
        <h2>{t["questions"]}</h2>
        <p>{q}</p>
      </section>
'''


# ------------------------------------------------------------------ Home pages
def build_home(lang):
    d = HOME[lang]
    path = PREFIX[lang]
    pre = depth_pre(path)
    alts = dict(PREFIX)
    graph = [
        {"@type": "MobileApplication", "@id": SITE + "#app", "name": NAME_APP, "description": d["desc"], "operatingSystem": "iOS",
         "applicationCategory": "LifestyleApplication", "inLanguage": lang, "url": SITE + path, "image": SITE + "assets/" + OG[lang],
         "publisher": {"@id": SITE + "#organization"}, "isAccessibleForFree": True, "featureList": d["features"],
         "screenshot": [SITE + f"assets/screens/{lang}/{s}.webp" for s in SCREENS]},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in d["faq"]]},
        {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": NAME_APP, "inLanguage": list(LANGS),
         "publisher": {"@id": SITE + "#organization"}},
        dict(ORG, email="hello@wibeset.ca", address={"@type": "PostalAddress", "addressCountry": "CA"}),
    ]
    out = [head(lang, path, alts, d["title"], d["desc"], {"@context": "https://schema.org", "@graph": graph})]
    first = d["screens"][0][0]
    out.append(f'''
  <div class="split">
  <main id="main" class="content">
    <section class="screen hero" data-screen="{first}">
      <img class="logo" src="{pre}assets/icon.png" width="56" height="56" alt="">
      <p class="label">{d["label"]}</p>
      <h1>{d["h1"]}</h1>
      <div>
        <p>{d["intro"]}</p>
        <div class="get"><span class="store">{APPLE}{d["store"]}</span><span class="soon">{d["platform"]}</span></div>
      </div>
      {shot_fig(first, lang, pre)}
    </section>
''')
    for i, (name, h2, p) in enumerate(d["screens"]):
        fig = "" if i == 0 else f"\n      {shot_fig(name, lang, pre)}"
        out.append(f'''    <section class="screen" data-screen="{name}">
      <h2>{h2}</h2>
      <p>{p}</p>{fig}
    </section>
''')
    rows = "\n".join(
        f'        <li><h3 class="name"><svg class="icon" viewBox="0 0 24 24" style="color: {c}" aria-hidden="true">{svg}</svg>{f.split(": ", 1)[0]}</h3><p>{f.split(": ", 1)[1]}</p></li>'
        for (c, svg), f in zip(ICONS, d["features"]))
    qa = "\n".join(f'''        <details>
          <summary><h3>{q}</h3></summary>
          <p>{a}</p>
        </details>''' for q, a in d["faq"])
    guides = "\n".join(f'        <li><span class="name"><a href="{g["slug"][lang]}/">{g[lang]["crumb"]}</a></span><p>{g[lang]["guide"]}</p></li>' for g in GUIDES)
    apps = "\n".join(f'        <li><span class="name"><a href="{u}">{n}</a></span><p>{t}{" <span class=\"soon\">" + d["soon"] + "</span>" if s else ""}</p></li>' for u, n, t, s in d["apps"])
    web = "\n".join(f'        <li><span class="name"><a href="{u}">{n}</a></span><p>{t}</p></li>' for u, n, t in d["web"])
    out.append(f'''    <section>
      <h2>{d["features_h"]}</h2>
      <ul class="rows">
{rows}
      </ul>
    </section>
    <section aria-labelledby="faq-heading">
      <h2 id="faq-heading">{d["faq_h"]}</h2>
      <div class="faq-list">
{qa}
      </div>
      <p class="faq-more">{d["more"]}</p>
    </section>
    <section id="guides">
      <h2>{L10N[lang]["guides"]}.</h2>
      <ul class="rows">
{guides}
      </ul>
    </section>
    <!-- Friendly ads: the makers' other apps, then Wibeset's web products. -->
    <section>
      <h2>{d["like"]}</h2>
      <ul class="rows">
{apps}
      </ul>
    </section>
    <section>
      <h2>{d["makers"]}</h2>
      <ul class="rows">
{web}
      </ul>
    </section>
{footer(lang, path, alts, current="home", indent="    ")}  </main>

{preview(lang, pre)}  </div>

  <script src="{pre}assets/main.js" defer></script>
</body>
</html>
''')
    write(path, finish(lang, "".join(out)))


# ------------------------------------------------------------------ Support and privacy
def build_support(lang):
    d = SUPPORT[lang]
    path = SUPPORT_PATH[lang]
    pre = depth_pre(path)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "@id": SITE + path, "url": SITE + path, "name": d["title"], "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in d["faq"]]},
        crumbs_ld(lang, d["h1"], path)] + site_nodes(lang)}
    qa = "\n".join(f'''        <details>
          <summary>{q}</summary>
          <p>{a}</p>
        </details>''' for q, a in d["faq"])
    body = f'''  <main id="main">
    <article class="legal">
{breadcrumb(lang, path, d["h1"])}      <h1>{d["h1"]}</h1>

      <p class="lede">{d["lede"]}</p>

      {d["contact"]}

      <h2>{d["faq_h"]}</h2>
      <div class="faq-list">
{qa}
      </div>

      <p>{d["privacy"].format(privacy=pre + PRIVACY_PATH[lang])}</p>
    </article>
  </main>

{footer(lang, path, SUPPORT_PATH, current="support")}  <script src="{pre}assets/main.js" defer></script>
</body>
</html>
'''
    write(path, finish(lang, head(lang, path, SUPPORT_PATH, d["title"], d["desc"], ld) + body))


def build_privacy(lang):
    d = PRIVACY[lang]
    path = PRIVACY_PATH[lang]
    pre = depth_pre(path)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": d["title"], "description": d["desc"], "inLanguage": lang,
         "dateModified": DATE, "isPartOf": {"@id": SITE + "#website"}, "publisher": {"@id": SITE + "#organization"}},
        crumbs_ld(lang, d["h1"], path)] + site_nodes(lang)}
    body = f'''  <main id="main">
    <article class="legal">
{breadcrumb(lang, path, d["h1"])}      <h1>{d["h1"]}</h1>
      <p class="updated">{L10N[lang]["updated"]}</p>

      <p class="lede">{d["lede"]}</p>

      {d["body"]}
    </article>
  </main>

{footer(lang, path, PRIVACY_PATH, current="privacy")}  <script src="{pre}assets/main.js" defer></script>
</body>
</html>
'''
    write(path, finish(lang, head(lang, path, PRIVACY_PATH, d["title"], d["desc"], ld) + body))


# ------------------------------------------------------------------ Guides
def build_guide(g, lang):
    t = g[lang]
    path = guide_path(g, lang)
    pre = depth_pre(path)
    alts = {l: guide_path(g, l) for l in LANGS}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": SITE + path, "url": SITE + path, "headline": t["h1"], "description": t["desc"], "inLanguage": lang,
         "dateModified": DATE, "datePublished": DATE, "author": {"@id": SITE + "#organization"}, "publisher": {"@id": SITE + "#organization"},
         "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#app"}, "image": SITE + "assets/" + OG[lang]},
        crumbs_ld(lang, t["crumb"], path)] + site_nodes(lang)}
    body_html = re.sub(r"\{guide:(\w+)\}", lambda m: pre + guide_path(GUIDE_BY_KEY[m.group(1)], lang), t["body"])
    related = [(guide_path(GUIDE_BY_KEY[k], lang), GUIDE_BY_KEY[k][lang]["crumb"], GUIDE_BY_KEY[k][lang]["guide"]) for k in g["related"]]
    body = f'''  <main id="main">
    <article class="legal">
{breadcrumb(lang, path, t["crumb"])}      <h1>{t["h1"]}</h1>
      <p class="updated">{L10N[lang]["updated"]}</p>

      <p class="lede">{t["lede"]}</p>

      {body_html}
{ending(lang, path, related)}    </article>
  </main>

{footer(lang, path, alts)}  <script src="{pre}assets/main.js" defer></script>
</body>
</html>
'''
    write(path, finish(lang, head(lang, path, alts, t["title"], t["desc"], ld) + body))


# ------------------------------------------------------------------ 404, sitemap.xml and llms.txt
def build_404():
    open(os.path.join(ROOT, "404.html"), "w").write(f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page not found — {NAME_APP}</title>
  <meta name="robots" content="noindex">
  <meta name="color-scheme" content="dark">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preload" href="/assets/fonts/headland-one-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/style.min.css">
</head>
<body>
  <main id="main" class="legal not-found">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <ol>
        <li><a href="/"><img src="/assets/icon.png" width="20" height="20" alt="">{NAME_APP}</a></li>
        <li aria-current="page">404</li>
      </ol>
    </nav>
    <h1>A dream that faded.<br><span lang="fr">Un rêve qui s’est effacé.</span><br><span lang="es">Un sueño que se borró.</span></h1>
    <p class="lede">This page doesn’t exist, or it slipped away on waking. <span lang="fr">Cette page n’existe pas, ou elle s’est envolée au réveil.</span> <span lang="es">Esta página no existe, o se esfumó al despertar.</span></p>
    <p><a href="/">Back to {NAME_APP}</a> · <a href="/fr/" lang="fr">Retour à {NAME_APP}</a> · <a href="/es/" lang="es">Volver a {NAME_APP}</a></p>
  </main>
</body>
</html>
''')


def sitemap(groups):
    urls = []
    for alts in groups:
        for l in LANGS:
            links = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{alts[x]}"/>' for x in LANGS)
            urls.append(f'''  <url>
    <loc>{SITE}{alts[l]}</loc>
    <lastmod>{DATE}</lastmod>
{links}
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}"/>
  </url>''')
    open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    return len(urls)


def llms():
    lines = ["## Pages", "",
             f"- [Home]({SITE}): features and frequently asked questions",
             f"- [Support]({SITE}support/): contact, the capture control, dictation, audio, Face ID, iCloud, exports",
             f"- [Privacy policy]({SITE}privacy/): what information the app handles (none collected)"]
    for g in GUIDES:
        lines.append(f'- [{g["en"]["crumb"]}]({SITE}{guide_path(g, "en")}): {g["en"]["guide"][0].lower() + g["en"]["guide"][1:]}')
    for lang, title, home in (("fr", "Français", "Accueil"), ("es", "Español", "Inicio")):
        lines += ["", f"## {title}", "", f"- [{home}]({SITE}{PREFIX[lang]})",
                  f"- [{SUPPORT[lang]['h1']}]({SITE}{SUPPORT_PATH[lang]})", f"- [{PRIVACY[lang]['h1']}]({SITE}{PRIVACY_PATH[lang]})"]
        lines += [f'- [{g[lang]["crumb"]}]({SITE}{guide_path(g, lang)})' for g in GUIDES]
    open(os.path.join(ROOT, "llms.txt"), "w").write(LLMS_INTRO + "\n" + "\n".join(lines) + "\n")


def main():
    for l in LANGS:
        build_home(l)
        build_support(l)
        build_privacy(l)
        for g in GUIDES:
            build_guide(g, l)
    build_404()
    groups = [dict(PREFIX), SUPPORT_PATH, PRIVACY_PATH] + [{l: guide_path(g, l) for l in LANGS} for g in GUIDES]
    urls = sitemap(groups)
    llms()
    print(f"{len(LANGS)} languages, {len(GUIDES)} guides, sitemap: {urls} URLs")


main()
