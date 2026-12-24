#!/usr/bin/env python3
"""Write the real HTML pages of the website into web/ from data.json.

Usage:  python3 scripts/build-site.py
Run it on our own computer after changing data.json or this file. The finished site
needs no build and no server: every page is plain HTML that works from file:// and on
any web host. JavaScript only improves the pages (filters, search, My Programme, checkout).
Photos come from web/images/photos (made by scripts/optimize-images.py). A page that has no photo
yet falls back to the illustrations, so the site works at every stage.
Plain Python 3 (3.9 or newer), standard library only.
"""
import html
import json
import math
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
BASE_URL = "https://faiazyen.github.io/web-design-project/web/"   # used for canonical addresses
SITE = "Atardecer Bachata Festival"
TODAY = "2026-12-01"

D = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
F = D["festival"]
CAT = D["categories"]
VEN = {v["id"]: v for v in D["venues"]}
PER = {p["id"]: p for p in D["performers"]}
DAY = {d["id"]: d for d in D["days"]}
ITEMS = sorted(D["programmeItems"], key=lambda i: (i["start"], i["venueId"]))
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

COUNTRIES = {"AR": "Argentina", "BR": "Brazil", "CL": "Chile", "CO": "Colombia", "CR": "Costa Rica", "CU": "Cuba", "CZ": "Czechia", "DE": "Germany",
             "DO": "Dominican Republic", "ES": "Spain", "FR": "France", "GB": "United Kingdom", "IT": "Italy", "MA": "Morocco", "MX": "Mexico",
             "NL": "Netherlands", "PE": "Peru", "PL": "Poland", "PT": "Portugal", "SE": "Sweden", "UA": "Ukraine", "VE": "Venezuela"}

MANIFEST = {}
_mp = WEB / "images" / "photos" / "manifest.json"
if _mp.exists():
    MANIFEST = json.loads(_mp.read_text(encoding="utf-8"))

pages_written = []   # relative paths, for the sitemap


def country(code):
    return COUNTRIES.get(code, code)


def norm(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()


def esc(s):
    return html.escape(str(s), quote=True)


def label(group, id_):
    for x in CAT[group]:
        if x["id"] == id_:
            return x["label"]
    return id_


def date_long(day_id):
    d = DAY[day_id]
    y, m, dd = d["date"].split("-")
    return "%s %d %s" % (d["label"], int(dd), MONTHS[int(m) - 1])


def jsonld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def abs_url(rel):
    return BASE_URL + rel


def clip(s, n=155):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


# ---------------------------------------------------------------- photos
def photo(slug):
    return MANIFEST.get(slug)


def photo_srcset(slug, pfx):
    return ", ".join("%simages/photos/%s-%d.webp %dw" % (pfx, slug, w, w) for w in MANIFEST[slug]["widths"])


def photo_img(slug, pfx, sizes, cls="", alt="", eager=False, prio=False, dims=None):
    """A responsive photo with width, height, srcset and a dominant-colour placeholder."""
    m = MANIFEST[slug]
    rw, rh = m["ratio"]
    wmax = m["widths"][-1]
    w, h = dims if dims else (wmax, round(wmax * rh / rw))
    load = ' loading="eager" fetchpriority="high"' if prio else (' loading="eager"' if eager else ' loading="lazy"')
    c = ' class="%s"' % cls if cls else ""
    return ('<img%s src="%simages/photos/%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s decoding="async" style="background-color:%s">'
            % (c, pfx, slug, m["mid"], photo_srcset(slug, pfx), sizes, w, h, esc(alt), load, m["color"]))


def stem_of(src):
    return re.sub(r"-\d+\.webp$", "", Path(src).name) if src.startswith("images/photos/") else None


def entity_img(image, pfx, cls, sizes, w, h, eager=False, alt=None):
    """The image of a performer or venue: the photo when it exists, otherwise the illustration."""
    src = image["src"]
    a = image["alt"] if alt is None else alt
    stem = stem_of(src)
    if stem and stem in MANIFEST:
        return photo_img(stem, pfx, sizes, cls, a, eager, dims=(w, h))
    c = ' class="%s"' % cls if cls else ""
    return '<img%s src="%s%s" alt="%s" width="%d" height="%d"%s decoding="async">' % (c, pfx, esc(src), esc(a), w, h, "" if eager else ' loading="lazy"')


# ---------------------------------------------------------------- icons
ICONS = {
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
    "pin": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "ticket": '<path d="M3 7h18v3a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4z"/><path d="M14 7v10" stroke-dasharray="2 2"/>',
    "access": '<circle cx="12" cy="4.5" r="1.8"/><path d="M5 8.5l7 1.5 7-1.5M12 10v5l-3 6M12 15l3 6"/>',
    "plane": '<path d="M21 3L3 10l7 3 3 7z"/><path d="M10 13l11-10"/>',
    "bed": '<path d="M3 18v-8M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.5"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "share": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/>',
    "download": '<path d="M12 3v12M7 11l5 5 5-5M4 20h16"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.2 8-8 9-4.8-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "wave": '<path d="M3 9q3-3 6 0t6 0 6 0M3 15q3-3 6 0t6 0 6 0"/>',
}
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>%s</defs></svg>'
          % "".join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v) for k, v in ICONS.items()))


def icon(name, cls=""):
    return '<svg class="icon%s" aria-hidden="true" focusable="false"><use href="#i-%s"/></svg>' % (" " + cls if cls else "", name)


# ---------------------------------------------------------------- shared pieces
NAV = [("programme", "Programme", "programme.html"), ("performers", "Performers", "performers.html"),
       ("venues", "Venues", "venues.html"), ("roots", "Roots", "roots.html"),
       ("practical", "Practical info", "practical.html"), ("my", "My Programme", "my-programme.html")]


def header(pfx, current):
    items = "".join('<li><a href="%s%s"%s>%s</a></li>' % (pfx, href, ' aria-current="page"' if current == key else "", name) for key, name, href in NAV)
    tickets = '<li><a class="btn" href="%stickets.html"%s>Tickets</a></li>' % (pfx, ' aria-current="page"' if current == "tickets" else "")
    return ('<a class="skip-link" href="#main">Skip to main content</a>'
            '<header class="site-header"><div class="wrap header-row">'
            '<div class="bar"><a class="brand" href="%sindex.html"><img src="%simages/logo.svg" alt="" width="40" height="40"><span class="brand-name">Atardecer</span></a>'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="tools main-nav" hidden>Menu</button></div>'
            '<div class="tools" id="tools"><form class="search-form" role="search" action="%ssearch.html" method="get">'
            '<label for="site-search">Search the festival</label><input id="site-search" name="q" type="search" placeholder="Artist, session or venue" autocomplete="off">'
            '<button class="btn btn-2" type="submit">Search</button></form>'
            '<div class="auth"><span id="auth"><a href="%slogin.html">Log in / Sign up</a></span>'
            '<button class="btn btn-2 theme-btn" type="button" id="theme-btn" aria-label="Switch to night mode" hidden>Night</button></div></div></div>'
            '<nav id="main-nav" class="main-nav" aria-label="Main"><ul class="wrap">%s%s</ul></nav></header>') % (pfx, pfx, pfx, pfx, items, tickets)


def footer(pfx):
    e = esc(F["contact"]["email"])
    return ('<footer class="site-footer"><div class="wrap footer-grid">'
            '<div class="footer-brand"><a class="brand" href="%(p)sindex.html"><img src="%(p)simages/logo.svg" alt="" width="40" height="40"><span class="brand-name">Atardecer</span></a>'
            '<p>%(site)s · <time datetime="2027-06-25">25</time>–<time datetime="2027-06-27">27 June 2027</time><br>%(city)s</p>'
            '<address>Contact: <a href="mailto:%(e)s">%(e)s</a></address></div>'
            '<nav aria-label="Explore"><h2 class="footer-h">Explore</h2><ul><li><a href="%(p)sprogramme.html">Programme</a></li><li><a href="%(p)sperformers.html">Performers</a></li>'
            '<li><a href="%(p)svenues.html">Venues</a></li><li><a href="%(p)sroots.html">Roots</a></li><li><a href="%(p)smy-programme.html">My Programme</a></li></ul></nav>'
            '<nav aria-label="Plan your visit"><h2 class="footer-h">Plan your visit</h2><ul><li><a href="%(p)stickets.html">Tickets</a></li><li><a href="%(p)spractical.html#travel">Travel</a></li>'
            '<li><a href="%(p)spractical.html#accommodation">Accommodation</a></li><li><a href="%(p)spractical.html#accessibility">Accessibility</a></li>'
            '<li><a href="%(p)spractical.html#faq">FAQ</a></li><li><a href="%(p)spractical.html#code-of-conduct">Code of conduct</a></li><li><a href="%(p)spractical.html#privacy">Privacy and cookies</a></li></ul></nav>'
            '<section class="newsletter-box" aria-labelledby="nl-h"><h2 class="footer-h" id="nl-h">Stay in the loop</h2>'
            '<p>One note when the programme changes. Your address stays in this browser: this is a demonstration, nothing is sent.</p>'
            '<form class="newsletter" id="newsletter" novalidate><label for="nl-email">Email address</label><input id="nl-email" name="email" type="email" autocomplete="email" aria-describedby="nl-msg">'
            '<button class="btn" type="submit">Keep me posted</button><p class="newsletter-msg" id="nl-msg" role="status"></p></form></section></div>'
            '<div class="wrap footer-base"><p class="small">A fictional festival, made for a university web design course. All people, venues and organisations are invented. '
            'Photographs and illustrations are AI-generated. Accounts, saved sessions and orders stay in your browser.</p></div></footer>'
            '<div id="toast" class="toast" role="status" aria-live="polite"></div>') % {"p": pfx, "site": esc(SITE), "city": esc(F["city"] + ", " + F["country"]), "e": e}


def crumbs_html(crumbs, pfx):
    if not crumbs:
        return ""
    li = []
    for i, (name, href) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            li.append('<li><span aria-current="page">%s</span></li>' % esc(name))
        else:
            li.append('<li><a href="%s%s">%s</a></li>' % (pfx, href, esc(name)))
    return '<nav class="breadcrumb" aria-label="Breadcrumb"><ol>%s</ol></nav>' % "".join(li)


def breadcrumb_ld(crumbs, rel):
    out = []
    for i, (name, href) in enumerate(crumbs):
        out.append({"@type": "ListItem", "position": i + 1, "name": name, "item": abs_url(href if i < len(crumbs) - 1 else rel)})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}


def page(rel, title, description, body, current="", crumbs=None, ld=None, scripts=(), data_js=False, og_type="website", dynamic=False, head_extra="", sticky=True, base=None, out=None, canon=True):
    """Write one page. rel is the path inside web/, for example sessions/x.html."""
    depth = rel.count("/")
    pfx = base if base else "../" * depth
    full_title = title if title.endswith(SITE) else "%s | %s" % (title, SITE)
    ld_all = list(ld or [])
    if crumbs and len(crumbs) > 1:
        ld_all.append(breadcrumb_ld(crumbs, rel))
    times_js = (not data_js) and ("data-save=" in body)   # pages with Save buttons but without data.js get the small times.js (the clash check)
    scripts_html = ('<script src="%sjs/data.js"></script>' % pfx if data_js else "") + ('<script src="%sjs/times.js"></script>' % pfx if times_js else "") + '<script src="%sjs/site.js"></script>' % pfx + "".join('<script src="%sjs/%s"></script>' % (pfx, s) for s in scripts)
    cta = ('<aside class="sticky-wrap" aria-label="Tickets shortcut"><a class="sticky-cta btn" href="%stickets.html">%s Tickets</a></aside>' % (pfx, icon("ticket"))) if sticky else ""
    doc = ('<!doctype html>\n<html lang="en" class="no-js" data-theme="day" data-root="%s">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           '<title>%s</title>\n<meta name="description" content="%s">\n%s\n'
           '<meta property="og:site_name" content="%s"><meta property="og:type" content="%s"><meta property="og:title" content="%s">'
           '<meta property="og:description" content="%s">%s<meta property="og:image" content="%s">'
           '<meta property="og:image:alt" content="Dancers on the sand at sunset with the festival name"><meta property="og:locale" content="en_GB">\n'
           '<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#FFF7EC">\n'
           '<link rel="icon" href="%simages/logo.svg" type="image/svg+xml"><link rel="icon" href="%simages/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="%simages/apple-touch-icon.png">\n<link rel="stylesheet" href="%scss/style.css">\n%s\n'
           '<script>(function(){var d=document.documentElement;d.className="js";try{var t=localStorage.getItem("atardecer.theme");if(!t&&window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches){t="night"}if(t==="night"||t==="day"){d.setAttribute("data-theme",t)}}catch(e){}})();</script>\n'
           '%s\n</head>\n<body>\n%s\n%s\n%s<main id="main" tabindex="-1"%s>\n%s\n</main>\n%s\n%s\n%s\n</body>\n</html>\n') % (
        pfx, esc(full_title), esc(clip(description)), ('<link rel="canonical" href="%s">' % esc(abs_url(rel if rel != "index.html" else ""))) if canon else "", esc(SITE), og_type, esc(full_title), esc(clip(description)),
        ('<meta property="og:url" content="%s">' % esc(abs_url(rel if rel != "index.html" else ""))) if canon else "", esc(abs_url("images/social-card.png")), pfx, pfx, pfx, pfx, head_extra,
        "\n".join(jsonld(x) for x in ld_all), SPRITE, header(pfx, current), crumbs_html(crumbs, pfx), " data-dynamic" if dynamic else "", body, footer(pfx), cta, scripts_html)
    path = Path(out) if out else WEB / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(doc, encoding="utf-8")
    if not out:
        pages_written.append(rel)


def band(inner, cls="", label_id=None):
    """A full-width section with the content kept inside the page width."""
    a = ' aria-labelledby="%s"' % label_id if label_id else ""
    tag = "section" if label_id else "div"   # a section needs a heading; a band without one is a plain div
    return '<%s class="band%s"%s><div class="wrap">%s</div></%s>' % (tag, " " + cls if cls else "", a, inner, tag)


def page_hero(title, lede="", img=None, pfx="", kicker="", extra="", compact=False):
    """The header of an inner page: a photo with a scrim when the photo exists, otherwise a warm gradient."""
    has = bool(img and photo(img))
    media = photo_img(img, pfx, "100vw", "page-hero-img", "", prio=True) if has else ""
    k = '<p class="eyebrow">%s</p>' % esc(kicker) if kicker else ""
    ld = '<p class="lede">%s</p>' % lede if lede else ""
    cls = "page-hero" + (" has-photo" if has else "") + (" compact" if compact else "")
    return '<header class="%s">%s<div class="wrap page-hero-copy">%s<h1>%s</h1>%s%s</div></header>' % (cls, media, k, esc(title), ld, extra)


def tags_html(it):
    return ('<ul class="tags" aria-label="Session details"><li class="tag">%s</li><li class="tag">%s</li><li class="tag">%s</li><li class="tag tag-%s">%s</li></ul>'
            % (esc(label("types", it["type"])), esc(label("levels", it["level"])), esc(label("roleFocus", it["roleFocus"])), it["dayPart"], "Night" if it["dayPart"] == "night" else "Day"))


def time_html(it):
    d = DAY[it["dayId"]]
    late = it["start"][:10] != d["date"]
    lead = "%s night" % d["label"][:3] if late else d["label"][:3]
    return ('<p class="when"><span class="day">%s</span> <time datetime="%s">%s</time>–<time datetime="%s">%s</time>%s</p>'
            % (lead, esc(it["start"]), it["start"][11:16], esc(it["end"]), it["end"][11:16], ' <span class="late">(after midnight)</span>' if late else ""))


def time_attrs(it):
    """data attributes the clash check reads (ISO start and end, venue)."""
    return 'data-start="%s" data-end="%s" data-venue="%s"' % (esc(it["start"]), esc(it["end"]), it["venueId"])


def session_card(it, pfx, level="h3"):
    v = VEN[it["venueId"]]
    pl = ", ".join('<a href="%sperformers/%s.html">%s</a>' % (pfx, PER[p]["slug"], esc(PER[p]["name"])) for p in it["performerIds"])
    return ('<article class="session" data-id="%s" data-day="%s" data-venue="%s" data-type="%s" data-level="%s" data-role="%s" data-daypart="%s" data-start="%s" data-end="%s">'
            '%s<div class="session-main"><%s class="session-title"><a href="%ssessions/%s.html">%s</a></%s>%s'
            '<p class="meta"><a href="%svenues/%s.html">%s</a> · With %s</p></div>'
            '<div class="session-actions"><button class="btn btn-2 btn-small" type="button" data-save="%s" data-title="%s" %s aria-pressed="false" hidden>Save</button></div></article>') % (
        it["id"], it["dayId"], it["venueId"], it["type"], it["level"], it["roleFocus"], it["dayPart"], esc(it["start"]), esc(it["end"]), time_html(it), level, pfx, it["slug"], esc(it["title"]), level,
        tags_html(it), pfx, v["slug"], esc(v["name"]), pl, it["id"], esc(it["title"]), time_attrs(it))


def sessions_of(pid):
    return [i for i in ITEMS if pid in i["performerIds"]]


def avatar_img(p, pfx, size=72, lazy=True, alt=None):
    a = "" if alt is None else alt
    return entity_img(p["image"], pfx, "avatar", "%dpx" % size, size, size, eager=not lazy, alt=a)


def performer_ld(p, rel_url, full=True):
    members = [{"@type": "Person", "name": m} for m in p["members"]]
    t = "Person" if (p["type"] in ("dj", "singer") or (p["type"] == "instructor" and not members)) else "PerformingGroup"
    o = {"@context": "https://schema.org", "@type": t, "name": p["name"], "url": abs_url(rel_url)}
    if full:
        o["description"] = p["bio"]
    if members:
        o["member"] = members
    return o


def place_ld(v):
    a = v["address"]
    return {"@type": "Place", "name": v["name"], "address": {"@type": "PostalAddress", "streetAddress": a["streetAddress"], "postalCode": a["postalCode"],
            "addressLocality": a["addressLocality"], "addressRegion": a["addressRegion"], "addressCountry": a["addressCountry"]}}


def address_html(v):
    a = v["address"]
    return "<address>%s<br>%s %s<br>%s</address>" % (esc(a["streetAddress"]), esc(a["postalCode"]), esc(a["addressLocality"]), esc(a["addressRegion"]))


def hero_svg():
    return ('<svg class="hero-art" viewBox="0 0 1200 520" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky-1)"/><stop offset="0.6" style="stop-color:var(--sky-2)"/>'
            '<stop offset="1" style="stop-color:var(--sky-3)"/></linearGradient><radialGradient id="sun" cx="0.4" cy="0.4" r="0.7"><stop offset="0" style="stop-color:var(--sun-core)"/>'
            '<stop offset="1" style="stop-color:var(--sun)"/></radialGradient></defs>'
            '<rect width="1200" height="520" fill="url(#sky)"/><circle class="sun" cx="900" cy="350" r="105" fill="url(#sun)"/>'
            '<path d="M-20 400 Q300 340 600 395 T1220 385 V520 H-20 Z" style="fill:var(--wave-1)"/><path d="M-20 450 Q320 400 640 452 T1220 440 V520 H-20 Z" style="fill:var(--wave-2)"/>'
            '<g style="fill:var(--bg)" opacity="0.92"><rect x="1010" y="352" width="16" height="64" rx="8"/><rect x="1032" y="338" width="16" height="78" rx="8"/>'
            '<rect x="1054" y="356" width="16" height="60" rx="8"/><rect x="1076" y="344" width="16" height="72" rx="8"/></g></svg>')


# ---------------------------------------------------------------- quiz and map
QUIZ = [
    ("How long have you danced bachata?", ["Never, or under 3 months", "Between 3 months and 2 years", "More than 2 years"]),
    ("How does the basic step feel?", ["I am still learning it", "I can do it on the beat without thinking", "I add footwork and body movement and stay on the beat"]),
    ("What about turns?", ["I have not learned turns yet", "I can do simple turns", "I lead or follow chains of turns and changes of direction"]),
    ("How do you hear the music?", ["I count to stay on the beat", "I feel the main beat", "I follow the guitar and bass and play with the pauses"]),
    ("How about social dancing?", ["I have never danced at a social", "I dance a few songs a night", "I dance most of the night with different partners"]),
]
MAP_SCALE = 1.2   # map units per metre: the map is 600 x 400 units, north is up, so 100 m are 120 units
_lat0 = sum(v["geo"]["latitude"] for v in D["venues"]) / len(D["venues"])
_west, _north = min(v["geo"]["longitude"] for v in D["venues"]), max(v["geo"]["latitude"] for v in D["venues"])
# pin positions come from the venue coordinates, so distances between the pins are to scale (the shore and the streets are drawn by hand)
PINS = {v["id"]: (round(90 + (v["geo"]["longitude"] - _west) * 111320 * math.cos(math.radians(_lat0)) * MAP_SCALE),
                  round(80 + (_north - v["geo"]["latitude"]) * 111000 * MAP_SCALE)) for v in D["venues"]}
PIN_TONE = {"ven-001": "sand", "ven-002": "sea", "ven-003": "night"}   # pin colour: beach by day, pavilion, club at night


def metres(a, b):
    la1, lo1, la2, lo2 = [math.radians(x) for x in (a["latitude"], a["longitude"], b["latitude"], b["longitude"])]
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def quiz_html():
    levels = "".join("<dt>%s</dt><dd>%s</dd>" % (esc(l["label"]), esc(l["description"])) for l in CAT["levels"])
    qs = ""
    for i, (q, opts) in enumerate(QUIZ, 1):
        qs += '<fieldset class="q"><legend>%d. %s</legend><div class="choices">%s</div></fieldset>' % (
            i, esc(q), "".join('<label class="choice"><input type="radio" name="q%d" value="%d"><span>%s</span></label>' % (i, v, esc(o)) for v, o in enumerate(opts)))
    return ('<div class="quiz-section"><h2 id="quiz-h">Which level am I?</h2><p>Pick the level that fits you today. If you are between two levels, choose the lower one.</p>'
            '<dl class="facts wide level-guide">%s</dl>'
            '<details class="quiz" id="quiz"><summary>Not sure? Take the 5-question quiz</summary>'
            '<form id="quiz-form" novalidate><p class="hint">Answer all five questions. Nothing is saved.</p>%s<p class="error" id="quiz-err" role="alert" hidden></p>'
            '<p class="btn-row"><button class="btn" type="submit">Show my level</button></p></form>'
            '<div id="quiz-result" class="card" tabindex="-1" aria-live="polite" hidden></div></details></div>') % (levels, qs)


def map_html():
    vs = D["venues"]
    ids = [v["id"] for v in vs]
    names = {v["id"]: v["name"] for v in vs}
    pins = "".join('<button class="pin tone-%s" type="button" data-venue="%s" aria-pressed="false" aria-controls="panel-%s" style="left:%.1f%%;top:%.1f%%"><b aria-hidden="true">%d</b><span class="pin-name">%s</span></button>' % (
        PIN_TONE.get(v["id"], "sea"), v["id"], v["id"], PINS[v["id"]][0] / 6, PINS[v["id"]][1] / 4, i, esc(v["name"])) for i, v in enumerate(vs, 1))
    a, b, c = (PINS[i] for i in ids[:3])
    # walking minutes on each route segment (same rule as the list below: 80 m a minute, at least one)
    segs = [(0, 1), (1, 2), (2, 0)]
    mins = ""
    for i, j in segs:
        m = metres(VEN[ids[i]]["geo"], VEN[ids[j]]["geo"])
        x, y = (PINS[ids[i]][0] + PINS[ids[j]][0]) / 2, (PINS[ids[i]][1] + PINS[ids[j]][1]) / 2
        mins += '<span class="m-min" aria-hidden="true" style="left:%.1f%%;top:%.1f%%">%d min</span>' % (x / 6, y / 4, max(1, round(m / 80)))
    bar = 100 * MAP_SCALE
    art = ('<svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false"><rect class="m-land" width="600" height="400"/>'
           '<path class="m-street" d="M0 340 H460 M255 0 V340 M0 255 H255 M255 150 H460"/>'
           '<rect class="m-prom" x="458" y="0" width="26" height="400"/><line class="m-road" x1="471" y1="0" x2="471" y2="400"/>'
           '<path class="m-sand" d="M484 0 H548 Q562 200 544 400 H484Z"/><path class="m-sea" d="M548 0 H600 V400 H544 Q562 200 548 0Z"/>'
           '<path class="m-wave" d="M566 70 q12 -7 24 0 M562 160 q12 -7 24 0 M570 250 q12 -7 24 0 M562 340 q12 -7 24 0"/>'
           '<path class="m-walk" d="M%d %d L%d %d L%d %d L%d %d"/>'
           '<g class="m-compass"><circle cx="34" cy="38" r="22"/><path class="m-north" d="M34 20 L41 46 L34 41 L27 46Z"/></g>'
           '<path class="m-bar" d="M20 372 V382 M20 377 H%d M%d 372 V382"/></svg>') % (a[0], a[1], b[0], b[1], c[0], c[1], a[0], a[1], 20 + bar, 20 + bar)
    bar_left = (20 + bar) / 6 + 1.5
    labels = ('<span class="m-lbl m-n" aria-hidden="true" style="left:5.7%;top:17%">N</span>'
              '<span class="m-lbl m-lbl-v m-lbl-prom" aria-hidden="true" style="left:73.5%;top:30%">Promenade</span>'
              '<span class="m-lbl m-lbl-v m-lbl-beach" aria-hidden="true" style="left:86%;top:50%">Beach</span>'
              '<span class="m-lbl m-lbl-v m-lbl-sea" aria-hidden="true" style="left:95.5%;top:50%">Sea</span>'
              '<span class="m-lbl m-lbl-bar" aria-hidden="true" style="left:' + ("%.1f" % bar_left) + '%;top:93%">about 100 m</span>')
    legend = "".join('<li><span class="legend-pin tone-%s" aria-hidden="true">%d</span> %s <span class="meta">(%s)</span></li>' % (
        PIN_TONE.get(v["id"], "sea"), i, esc(v["name"]), esc(v["setting"])) for i, v in enumerate(vs, 1))
    legend = ('<ul class="map-legend plain" aria-label="Map key">%s<li><span class="legend-route" aria-hidden="true"></span> Dashed line: walking route, with the minutes on it</li></ul>') % legend
    walks = ""
    for i in range(3):
        for j in range(i + 1, 3):
            m = metres(VEN[ids[i]]["geo"], VEN[ids[j]]["geo"])
            walks += "<li>%s to %s: about %d m, a %d minute walk</li>" % (esc(names[ids[i]]), esc(names[ids[j]]), round(m, -1), max(1, round(m / 80)))
    panels = ""
    for v in vs:
        ac = v["accessibility"]
        lists = ""
        for d in D["days"]:
            its = [x for x in ITEMS if x["venueId"] == v["id"] and x["dayId"] == d["id"]]
            lists += '<div class="map-day" data-day="%s"><h4>%s (%d sessions)</h4><ul class="plain compact">%s</ul></div>' % (
                d["id"], esc(date_long(d["id"])), len(its), "".join('<li><time datetime="%s">%s</time> <a href="sessions/%s.html">%s</a></li>' % (esc(x["start"]), x["start"][11:16], x["slug"], esc(x["title"])) for x in its))
        opts = "".join('<option value="%s">%s</option>' % (d["id"], esc(date_long(d["id"]))) for d in D["days"])
        lat, lon = v["geo"]["latitude"], v["geo"]["longitude"]
        osm = 'https://www.openstreetmap.org/?mlat=%s&amp;mlon=%s#map=17/%s/%s' % (lat, lon, lat, lon)
        panels += ('<article class="map-panel card" id="panel-%s" data-venue="%s" aria-labelledby="mp-%s"><h3 id="mp-%s">%s</h3><p class="meta">%s · capacity %s</p>%s'
                   '<ul><li>Step-free: %s</li><li>Accessible toilets: %s</li><li>Quiet space: %s</li></ul><p>%s</p>'
                   '<div class="field day-pick" hidden><label for="day-%s">Show sessions on</label><select id="day-%s">%s</select></div>%s'
                   '<p><a href="venues/%s.html">Full page for %s</a> · <a href="%s" target="_blank" rel="noopener">Open in OpenStreetMap (opens in a new tab)</a></p></article>') % (
            v["id"], v["id"], v["id"], v["id"], esc(v["name"]), esc(v["setting"].capitalize()), v["capacity"], address_html(v), "Yes" if ac["stepFree"] else "No",
            "Yes" if ac["accessibleToilets"] else "No", "Yes" if ac["quietSpace"] else "No", esc(ac["notes"]), v["id"], v["id"], opts, lists, v["slug"], esc(v["name"]), osm)
    return ('<div class="map-section"><h2 id="map-h">Venue map</h2><p>A simplified map with north at the top. The distances between the pins are to scale (see the bar). The shore and the streets are drawn by hand. '
            'Select a venue to see its access facts and its sessions for each day.</p>'
            '<div class="map-layout"><div class="map-col"><div class="venue-map" id="venue-map" role="group" aria-label="Map of the three venues">%s%s%s%s</div>%s<p class="meta map-hint" id="map-hint">No venue selected yet.</p></div>'
            '<div id="map-detail" class="map-detail" aria-live="polite">%s</div></div><h3>Walking between venues</h3><ul>%s</ul></div>') % (art, labels, mins, pins, legend, panels, walks)


# ---------------------------------------------------------------- home
def hero_media():
    day, night = photo("hero-day"), photo("hero-night")
    if not (day or night):
        return '<div class="hero-media" aria-hidden="true">%s</div>' % hero_svg()
    if day and night:
        return ('<div class="hero-media" aria-hidden="true">%s%s</div>'
                % (photo_img("hero-day", "", "100vw", "hero-img hero-day", prio=True), photo_img("hero-night", "", "100vw", "hero-img hero-night")))
    only = "hero-day" if day else "hero-night"
    return '<div class="hero-media" aria-hidden="true">%s</div>' % photo_img(only, "", "100vw", "hero-img hero-single", prio=True)


def tile_media(slug, sizes):
    return photo_img(slug, "", sizes, "tile-img") if photo(slug) else ""


def highlights(day_id):
    shows = [i for i in ITEMS if i["dayId"] == day_id and i["type"] == "show"]
    club = [i for i in ITEMS if i["dayId"] == day_id and i["type"] == "social" and i["venueId"] == "ven-003" and i["start"][11:16] >= "21:30" and i["start"][:10] == DAY[day_id]["date"]]
    return sorted(shows + club[:1], key=lambda i: i["start"])


def build_home():
    feat = [p for p in D["performers"] if p["featured"]]
    tier = {"show-team": 0, "band": 0, "dj": 1, "singer": 1, "instructor": 2}
    feat_sorted = sorted(feat, key=lambda p: (tier[p["type"]], p["name"]))
    poster = "".join('<li class="p%d"><a href="performers/%s.html">%s</a></li>' % (tier[p["type"]] + 1, p["slug"], esc(p["name"])) for p in feat_sorted)
    portraits = "".join(
        '<li class="portrait-card"><a class="portrait-link" href="performers/%s.html">%s<span class="portrait-copy"><strong class="portrait-name">%s</strong><span class="meta2">%s · %s</span></span></a></li>' % (
            p["slug"], entity_img(p["image"], "", "portrait-img", "(min-width: 900px) 22vw, 46vw", 600, 800, alt=""), esc(p["name"]), esc(label("performerTypes", p["type"])), esc(country(p["country"]))) for p in feat_sorted)
    n_countries = len({p["country"] for p in D["performers"]})
    days = ""
    for d in D["days"]:
        li = "".join('<li><span class="hl-time"><time datetime="%s">%s</time></span> <a href="sessions/%s.html">%s</a></li>' % (esc(i["start"]), i["start"][11:16], i["slug"], esc(i["title"])) for i in highlights(d["id"]))
        days += ('<article class="day-col"><p class="eyebrow">%s</p><h3>%s</h3><ul class="plain hl-list">%s</ul><p><a class="more" href="programme.html?day=%s">All %s sessions %s</a></p></article>'
                 % (esc(d["theme"]), esc(date_long(d["id"])), li, d["id"], esc(d["label"]), icon("arrow")))
    venues = ""
    for v in D["venues"]:
        media = entity_img(v["image"], "", "tile-img", "(min-width: 900px) 30vw, 92vw", 800, 600)
        venues += ('<article class="venue-tile">%s<div class="venue-tile-copy"><p class="eyebrow">%s · capacity %s</p><h3><a href="venues/%s.html">%s</a></h3>%s</div></article>'
                   % (media, esc(v["setting"].capitalize()), v["capacity"], v["slug"], esc(v["name"]), address_html(v)))
    passes = ""
    for t in F["tickets"]:
        passes += ('<article class="pass"><h3>%s</h3><p class="price">€%s</p><ul class="check">%s</ul><p><a class="btn" href="tickets.html?ticket=%s#checkout">Choose</a></p></article>'
                   % (esc(t["name"]), esc(t["price"]), "".join("<li>%s</li>" % esc(x) for x in t["includes"][:3]), esc(t["id"])))
    story = F["story"]
    gal = [s for s in ("g-sunset-social", "g-footwork-detail", "g-promenade") if photo(s)]
    mosaic = ""
    if gal:
        mosaic = '<div class="mosaic m%d">%s</div>' % (len(gal), "".join('<figure class="mosaic-item">%s</figure>' % photo_img(s, "", "(min-width: 900px) 30vw, 46vw", "", "") for s in gal))
    points = "".join('<li><strong>%s</strong> %s</li>' % (esc(x["title"]), esc(x["text"])) for x in story["points"])
    roots_media = photo_img("roots-barrio-dusk", "", "(min-width: 900px) 45vw, 92vw", "split-img", "") if photo("roots-barrio-dusk") else ""
    body = ""
    body += ('<section class="hero" aria-labelledby="hero-title">%s<div class="hero-scrim"></div><div class="wrap hero-copy">'
             '<p class="eyebrow">%s</p><h1 id="hero-title">%s</h1><p class="hero-tag">Sea by day, <em>club by night</em></p>'
             '<p class="hero-meta"><strong><time datetime="2027-06-25">25</time>–<time datetime="2027-06-27">27 June 2027</time></strong> · Valencia, Spain</p>'
             '<p class="countdown" data-countdown="2027-06-25T00:00:00+02:00" hidden></p>'
             '<p class="btn-row"><a class="btn btn-lg" href="tickets.html">Get tickets</a><a class="btn btn-ghost btn-lg" href="programme.html">See the programme</a></p></div></section>'
             % (hero_media(), esc(F["editionLabel"]), esc(SITE)))
    body += band('<p class="lede intro">%s</p><ul class="stats" aria-label="The festival in numbers"><li><strong>3</strong> days</li><li><strong>%d</strong> venues</li><li><strong>%d</strong> performers</li><li><strong>%d</strong> sessions</li></ul>'
                 % (esc(F["description"]), len(D["venues"]), len(D["performers"]), len(D["programmeItems"])), "band-glance")
    day_media = tile_media("g-workshop-circle", "(min-width: 900px) 45vw, 92vw")
    night_media = tile_media("g-club-crowd", "(min-width: 900px) 45vw, 92vw")
    body += band('<h2 id="moods">Pick your mood</h2><div class="mood-grid">'
                 '<article class="mood mood-day">%s<div class="tile-scrim"></div><div class="mood-copy"><h3>%s Sea by day</h3><p>Workshops by level on the sand and in the pavilion, and the sunset socials on Saturday and Sunday. Sessions that start before 20:00.</p>'
                 '<p><a class="btn btn-ghost" href="programme.html?daypart=day">Show day sessions</a></p></div></article>'
                 '<article class="mood mood-night">%s<div class="tile-scrim"></div><div class="mood-copy"><h3>%s Club by night</h3><p>Shows, DJs and live bands, late into the morning. Sessions that start at 20:00 or later.</p>'
                 '<p><a class="btn btn-ghost" href="programme.html?daypart=night">Show night sessions</a></p></div></article></div>' % (day_media, icon("sun"), night_media, icon("moon")), "", "moods")
    body += band('<h2 id="lineup">The lineup</h2><p class="lede on-dark">Eight headliners and %d more artists from %d countries.</p><ul class="poster">%s</ul><ul class="portraits plain">%s</ul>'
                 '<p><a class="btn btn-ghost" href="performers.html">See all %d performers</a></p>' % (len(D["performers"]) - len(feat), n_countries, poster, portraits, len(D["performers"])), "band-dark", "lineup")
    body += band('<h2 id="days">Three days at a glance</h2><div class="day-cols">%s</div>' % days, "", "days")
    body += band('<h2 id="venues">Where it happens</h2><p class="lede">Three venues within a short walk along the beachfront.</p><div class="venue-tiles">%s</div>'
                 '<p><a class="more" href="venues.html">Venue map and access facts %s</a></p>' % (venues, icon("arrow")), "band-alt", "venues")
    body += band('<div class="split"><div class="split-copy"><h2 id="story">%s</h2>%s<ul class="points plain">%s</ul></div>%s</div>'
                 % (esc(story["title"]), "".join("<p>%s</p>" % esc(t) for t in story["text"]), points, mosaic), "", "story")
    body += band('<h2 id="passes">Passes</h2><p class="lede">Four ways in. Every pass covers the shows at the venues it names.</p><div class="pass-grid">%s</div>'
                 '<p><a class="more" href="tickets.html">Compare passes and order %s</a></p>' % (passes, icon("arrow")), "band-alt", "passes")
    body += band('<h2 id="plan">Plan your visit</h2><div class="plan-grid">'
                 '<a class="plan-card" href="practical.html#travel">%s<h3>Getting here</h3><p>Plane, train, bike and the walking route between the three venues.</p></a>'
                 '<a class="plan-card" href="practical.html#accommodation">%s<h3>Where to stay</h3><p>Five places from 0.4 to 1.5 km away, from a bed in a hostel to an apartment for four.</p></a>'
                 '<a class="plan-card" href="practical.html#accessibility">%s<h3>Access for everyone</h3><p>Step-free venues, accessible toilets, quiet rooms and free ear protection.</p></a></div>'
                 % (icon("plane"), icon("bed"), icon("access")), "", "plan")
    body += band('<div class="split reverse"><div class="split-copy"><h2 id="roots">The roots of bachata</h2><p>%s</p><p><a class="btn" href="roots.html">Read the Roots story</a></p></div>%s</div>'
                 % (esc(F["roots"]["story"][0]), roots_media), "band-alt", "roots")
    hero_day = photo("hero-day")
    fest_ld = {"@context": "https://schema.org", "@type": "Festival", "name": SITE, "description": F["description"], "startDate": F["startDate"], "endDate": F["endDate"],
               "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
               "location": [place_ld(v) for v in D["venues"]], "image": abs_url("images/social-card.png"), "url": abs_url(""),
               "organizer": {"@type": "Organization", "name": SITE, "email": F["contact"]["email"]}}
    ld = [fest_ld,
          {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": abs_url(""),
           "potentialAction": {"@type": "SearchAction", "target": abs_url("search.html?q={search_term_string}"), "query-input": "required name=search_term_string"}}]
    extra = ""
    if hero_day:
        extra = '<link rel="preload" as="image" imagesrcset="%s" imagesizes="100vw" fetchpriority="high">' % photo_srcset("hero-day", "")
    page("index.html", "Bachata festival in Valencia, 25–27 June 2027",
         "Atardecer Bachata Festival: three days of bachata in Valencia, 25–27 June 2027. Workshops by level, sand socials, club nights and shows. Plan your own programme.",
         body, current="", ld=ld, head_extra=extra)


# ---------------------------------------------------------------- programme
def minutes(iso, day_date):
    """Minutes since midnight of the programme day: a set after midnight counts as 24:xx."""
    m = int(iso[11:13]) * 60 + int(iso[14:16])
    return m + (1440 if iso[:10] != day_date else 0)


def hhmm(m):
    m %= 1440
    return "%02d:%02d" % (m // 60, m % 60)


def timetable_html():
    """One real table per day. Rows are 5-minute slots (10 px each), columns are the venues, a session is a cell that spans its slots.
    The time axis is drawn by CSS (it is decoration: every cell carries its own start and end time as text)."""
    venues = D["venues"]
    out = ""
    for d in D["days"]:
        its = [i for i in ITEMS if i["dayId"] == d["id"]]
        spans = {i["id"]: (minutes(i["start"], d["date"]), minutes(i["end"], d["date"])) for i in its}
        t0 = min(a for a, b in spans.values()) // 30 * 30
        t1 = -(-max(b for a, b in spans.values()) // 30) * 30
        total = (t1 - t0) // 5
        seg = {}
        for v in venues:
            cur, col = 0, {}
            for i in sorted([x for x in its if x["venueId"] == v["id"]], key=lambda x: spans[x["id"]][0]):
                a, b = spans[i["id"]]
                assert (a - t0) % 5 == 0 and (b - a) % 5 == 0, "times must be multiples of 5 minutes: " + i["id"]
                r0, n = (a - t0) // 5, (b - a) // 5
                assert r0 >= cur, "overlap in venue " + v["id"]
                if r0 > cur:
                    col[cur] = ("e", r0 - cur)
                col[r0] = ("s", i, n)
                cur = r0 + n
            if cur < total:
                col[cur] = ("e", total - cur)
            seg[v["id"]] = col
        rows = ""
        for r in range(total):
            m = t0 + r * 5
            axis = ' class="tt-axis%s" data-t="%s"' % (" hour" if m % 60 == 0 else "", hhmm(m)) if m % 30 == 0 else ' class="tt-axis"'
            cells = "<td%s aria-hidden=\"true\"></td>" % axis
            for v in venues:
                sg = seg[v["id"]].get(r)
                if not sg:
                    continue
                if sg[0] == "e":
                    cells += '<td class="tt-empty" rowspan="%d"></td>' % sg[1]
                    continue
                i, n = sg[1], sg[2]
                cells += ('<td rowspan="%d" class="tt-cell type-%s%s" data-id="%s" data-day="%s" data-venue="%s" data-type="%s" data-level="%s" data-role="%s" data-daypart="%s"><div class="tt-in">'
                          '<span class="tt-type">%s</span><a class="tt-title" href="sessions/%s.html">%s</a><span class="tt-when"><time datetime="%s">%s</time>–<time datetime="%s">%s</time></span>'
                          '<span class="tt-meta">%s · %s</span><button class="btn btn-2 tt-save" type="button" data-compact data-save="%s" data-title="%s" %s aria-pressed="false" aria-label="Save %s to My Programme" hidden>+</button></div></td>') % (
                    n, i["type"], " tall" if n >= 12 else "", i["id"], i["dayId"], i["venueId"], i["type"], i["level"], i["roleFocus"], i["dayPart"], esc(label("types", i["type"])), i["slug"], esc(i["title"]),
                    esc(i["start"]), i["start"][11:16], esc(i["end"]), i["end"][11:16], esc(label("levels", i["level"])), esc(label("roleFocus", i["roleFocus"])), i["id"], esc(i["title"]), time_attrs(i), esc(i["title"]))
            rows += "<tr>%s</tr>" % cells
        head = '<th scope="col"><span class="vh">Time</span></th>' + "".join('<th scope="col">%s</th>' % esc(v["name"]) for v in venues)
        out += ('<section class="tt-day" data-day="%s" aria-labelledby="tt-%s"><h2 id="tt-%s">%s</h2><div class="tt-wrap" role="region" aria-label="%s timetable, scrolls sideways on a small screen" tabindex="0"><table class="timetable"><caption class="vh">%s: sessions by venue and time</caption>'
                '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></section>') % (d["id"], d["id"], d["id"], esc(date_long(d["id"])), esc(date_long(d["id"])), esc(date_long(d["id"])), head, rows)
    return out


def build_programme():
    groups = ""
    for d in D["days"]:
        its = [i for i in ITEMS if i["dayId"] == d["id"]]
        groups += '<section class="day-group" data-day="%s" aria-labelledby="g-%s"><h2 id="g-%s">%s <span class="meta">(<span class="day-count">%d</span>)</span></h2><div class="session-list">%s</div></section>' % (
            d["id"], d["id"], d["id"], esc(date_long(d["id"])), len(its), "".join(session_card(i, "") for i in its))

    def sel(id_, name, lab, first, opts):
        return '<div class="field"><label for="%s">%s</label><select id="%s" name="%s"><option value="">%s</option>%s</select></div>' % (
            id_, lab, id_, name, first, "".join('<option value="%s">%s</option>' % (esc(v), esc(t)) for v, t in opts))
    form = ('<details class="filters" id="filters" open><summary>Filters <span id="filter-badge"></span></summary>'
            '<form id="filter-form" action="programme.html" method="get"><fieldset><legend class="vh">Filter the sessions</legend>%s%s%s%s%s%s'
            '<button type="button" class="btn btn-2" id="clear">Clear all filters</button></fieldset></form>'
            '<p class="hint level-link"><a href="#quiz-h">Not sure which level fits? Level guide and 5-question quiz</a></p></details>'
            '<script>if(window.matchMedia&&!matchMedia("(min-width: 900px)").matches)document.getElementById("filters").open=false</script>'
            '<div class="active-filters" id="active-filters" hidden><span class="af-label" id="af-label">Active filters:</span><ul class="chips plain" aria-labelledby="af-label"></ul></div>') % (
        sel("f-day", "day", "Day", "All days", [(d["id"], date_long(d["id"])) for d in D["days"]]),
        sel("f-venue", "venue", "Venue", "All venues", [(v["id"], v["name"]) for v in D["venues"]]),
        sel("f-type", "type", "Type", "All types", [(t["id"], t["label"]) for t in CAT["types"]]),
        sel("f-level", "level", "Level", "All levels", [(t["id"], t["label"]) for t in CAT["levels"]]),
        sel("f-role", "role", "Role focus", "Any role", [(t["id"], t["label"]) for t in CAT["roleFocus"]]),
        sel("f-daypart", "daypart", "Day or night", "Day and night", [(t["id"], t["label"]) for t in CAT["dayParts"]]))
    toggle = ('<div class="view-toggle" role="group" aria-label="Choose a view"><button type="button" class="btn btn-2" id="view-list" aria-pressed="true">List</button>'
              '<button type="button" class="btn btn-2" id="view-tt" aria-pressed="false">Timetable</button></div>')
    results = ('<div class="layout-programme" id="layout"><aside aria-label="Filters">%s</aside><section aria-labelledby="results-title"><h2 id="results-title" class="vh">Sessions</h2>%s'
               '<p class="count" id="count" role="status" aria-live="polite">Showing all %d sessions</p>'
               '<div id="none" class="empty" hidden><p><strong>No sessions match these filters.</strong></p><p>Try a different level or role, or clear all filters.</p></div>'
               '<div id="list-view">%s</div><div id="tt-view" hidden>%s</div></section></div>') % (form, toggle, len(ITEMS), groups, timetable_html())
    body = page_hero("Programme", "Friday 25 to Sunday 27 June 2027. All %d sessions are listed below. Filter the list, open a session, or save it to My Programme." % len(ITEMS),
                     img="g-workshop-circle", kicker="Workshops, socials and shows")
    body += band(results, "band-programme")
    body += band(quiz_html(), "band-alt band-quiz", "quiz-h")     # below the results, so the first session is near the top on a phone
    page("programme.html", "Programme: workshops, socials and shows",
         "The full programme of the Atardecer Bachata Festival, 25–27 June 2027 in Valencia: %d workshops, socials and shows. Filter by day, venue, type, level and role." % len(ITEMS),
         body, current="programme", crumbs=[("Home", "index.html"), ("Programme", "programme.html")], scripts=("programme.js", "quiz.js"))


def ics_attrs(it, v):
    loc = "%s, %s, %s" % (v["name"], v["address"]["streetAddress"], v["address"]["addressLocality"])
    return 'data-ics-title="%s" data-ics-start="%s" data-ics-end="%s" data-ics-location="%s" data-ics-text="%s" data-ics-id="%s"' % (
        esc(it["title"]), esc(it["start"]), esc(it["end"]), esc(loc), esc(it["description"]), esc(it["id"]))


def build_sessions():
    for it in ITEMS:
        v = VEN[it["venueId"]]
        lvl = [l for l in CAT["levels"] if l["id"] == it["level"]][0]
        perf = "".join('<li class="card artist-row">%s<div><h3><a href="../performers/%s.html">%s</a></h3><p class="meta">%s · %s</p></div></li>' % (
            avatar_img(PER[p], "../", 56), PER[p]["slug"], esc(PER[p]["name"]), esc(label("performerTypes", PER[p]["type"])), esc(country(PER[p]["country"]))) for p in it["performerIds"])
        others = [o for o in ITEMS if o["venueId"] == it["venueId"] and o["dayId"] == it["dayId"] and o["id"] != it["id"]][:4]
        more = ("<h2>Also at %s that day</h2><ul>%s</ul>" % (esc(v["name"]), "".join('<li><a href="%s.html">%s %s</a></li>' % (o["slug"], o["start"][11:16], esc(o["title"])) for o in others))) if others else ""
        crumbs = [("Home", "index.html"), ("Programme", "programme.html"), (it["title"], "sessions/%s.html" % it["slug"])]
        vphoto = stem_of(v["image"]["src"])
        has = bool(vphoto and vphoto in MANIFEST)
        media = photo_img(vphoto, "../", "100vw", "page-hero-img", "", prio=True) if has else ""
        hero = ('<header class="page-hero page-hero-session%s">%s<div class="wrap page-hero-copy"><p class="eyebrow">%s · %s</p><h1>%s</h1>%s%s</div></header>'
                % (" has-photo" if has else "", media, esc(label("types", it["type"])), esc(v["name"]), esc(it["title"]), time_html(it), tags_html(it)))
        main = ('<article><div class="layout-detail"><div><p class="lede">%s</p><p class="btn-row"><button class="btn" type="button" data-save="%s" data-title="%s" %s aria-pressed="false" hidden>Save</button>'
                '<button class="btn btn-2" type="button" %s hidden>%s Add to calendar</button><button class="btn btn-2" type="button" data-share="%s" hidden>%s Share</button>'
                '<a class="btn btn-2" href="../my-programme.html">Open My Programme</a></p><h2>Who is on</h2><ul class="plain">%s</ul></div>'
                '<aside aria-labelledby="facts"><h2 id="facts">Facts</h2><dl class="facts"><dt>Day</dt><dd>%s</dd><dt>Where</dt><dd><a href="../venues/%s.html">%s</a>%s</dd><dt>Type</dt><dd>%s</dd>'
                '<dt>Level</dt><dd>%s<br><small>%s</small></dd><dt>Role focus</dt><dd>%s</dd><dt>Style</dt><dd>%s</dd><dt>Places</dt><dd>%s</dd></dl>%s</aside></div></article>') % (
            esc(it["description"]), it["id"], esc(it["title"]), time_attrs(it), ics_attrs(it, v), icon("calendar"), esc(it["title"]), icon("share"), perf, esc(date_long(it["dayId"])), v["slug"], esc(v["name"]), address_html(v),
            esc(label("types", it["type"])), esc(lvl["label"]), esc(lvl["description"]), esc(label("roleFocus", it["roleFocus"])), esc(label("styles", it["style"])),
            esc(it["capacity"]) if it["capacity"] else "Open, no booking needed", more)
        body = hero + band(main)
        ld = [{"@context": "https://schema.org", "@type": "Event", "name": it["title"], "description": it["description"], "startDate": it["start"], "endDate": it["end"],
               "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "location": place_ld(v),
               "performer": [performer_ld(PER[p], "performers/%s.html" % PER[p]["slug"], full=False) for p in it["performerIds"]],
               "superEvent": {"@type": "Festival", "name": SITE, "url": abs_url("")}, "url": abs_url("sessions/%s.html" % it["slug"])}]
        for x in ld[0]["performer"]:
            x.pop("@context", None)
        page("sessions/%s.html" % it["slug"], "%s, %s" % (it["title"], DAY[it["dayId"]]["label"]),
             "%s, %s %s–%s at %s, Valencia. %s" % (it["title"], DAY[it["dayId"]]["label"], it["start"][11:16], it["end"][11:16], v["name"], it["description"]),
             body, current="programme", crumbs=crumbs, ld=ld, og_type="article")


# ---------------------------------------------------------------- performers
def perf_item(p, big=False):
    n = len(sessions_of(p["id"]))
    meta = "%s · %s · %d %s" % (esc(label("performerTypes", p["type"])), esc(country(p["country"])), n, "session" if n == 1 else "sessions")
    data = 'data-name="%s" data-type="%s"' % (esc(norm(p["name"] + " " + " ".join(p["members"]))), p["type"])
    if big:
        return ('<li class="portrait-card perf-item" %s><a class="portrait-link" href="performers/%s.html">%s<span class="portrait-copy"><strong class="portrait-name">%s</strong><span class="meta2">%s</span></span></a></li>'
                % (data, p["slug"], entity_img(p["image"], "", "portrait-img", "(min-width: 900px) 22vw, 46vw", 600, 800, alt=""), esc(p["name"]), meta))
    return ('<li class="card artist perf-item" %s>%s<h3><a href="performers/%s.html">%s</a></h3><p class="meta">%s</p></li>'
            % (data, avatar_img(p, "", 72), p["slug"], esc(p["name"]), meta))


def build_performers():
    feat = [p for p in D["performers"] if p["featured"]]
    rest = [p for p in D["performers"] if not p["featured"]]
    types = "".join('<option value="%s">%s</option>' % (t["id"], esc(t["label"])) for t in CAT["performerTypes"])
    n_countries = len({p["country"] for p in D["performers"]})
    hero = page_hero("Performers", "%d instructors, DJs, bands, singers and show teams from %d countries. Open an artist to see every session they play or teach." % (len(D["performers"]), n_countries),
                     img="g-stage-show", kicker="The lineup")
    controls = ('<form id="pf" class="filter-row" role="search" aria-label="Filter performers" action="performers.html" method="get"><div class="field"><label for="p-name">Find an artist by name</label>'
                '<input id="p-name" name="name" type="search" autocomplete="off"></div><div class="field"><label for="p-type">Type</label><select id="p-type" name="type"><option value="">All types</option>%s</select></div></form>'
                '<div class="active-filters" id="active-filters" hidden><span class="af-label" id="af-label">Active filters:</span><ul class="chips plain" aria-labelledby="af-label"></ul></div>'
                '<p class="count" id="count" role="status" aria-live="polite">Showing all %d performers</p><div id="none" class="empty" hidden><p><strong>No performer matches.</strong></p><p>Try fewer letters or choose All types.</p></div>') % (types, len(D["performers"]))
    groups = ('<section class="perf-group" aria-labelledby="g-head"><h2 id="g-head">Headliners</h2><ul class="portraits plain">%s</ul></section>'
              '<section class="perf-group" aria-labelledby="g-all"><h2 id="g-all">All other artists</h2><ul class="grid grid-3 plain">%s</ul></section>'
              % ("".join(perf_item(p, True) for p in feat), "".join(perf_item(p) for p in rest)))
    page("performers.html", "Performers: instructors, DJs, bands and show teams",
         "Meet the %d performers of the Atardecer Bachata Festival: instructors, DJs, bands, singers and show teams. Find an artist and see all their sessions." % len(D["performers"]),
         hero + band(controls + groups), current="performers", crumbs=[("Home", "index.html"), ("Performers", "performers.html")], scripts=("performers.js",))
    for p in D["performers"]:
        its = sessions_of(p["id"])
        styles = ", ".join(label("styles", s) for s in p["styles"])
        sess = "".join(session_card(i, "../") for i in its)
        stem = stem_of(p["image"]["src"])
        has_photo = bool(stem and stem in MANIFEST)
        big = entity_img(p["image"], "../", "person-img", "(min-width: 900px) 30vw, 70vw", 720 if has_photo else 200, 960 if has_photo else 200, eager=True,
                         alt=p["image"]["alt"])
        rel = "performers/%s.html" % p["slug"]
        info = ('<p class="eyebrow">%s · %s</p><h1>%s</h1><ul class="tags" aria-label="About this performer"><li class="tag">%s</li><li class="tag">%s</li></ul><p class="lede">%s</p>%s<p><strong>Styles:</strong> %s</p>'
                % (esc(label("performerTypes", p["type"])), esc(country(p["country"])), esc(p["name"]), esc(label("performerTypes", p["type"])), esc(country(p["country"])), esc(p["bio"]),
                   ("<p><strong>Dancers:</strong> %s</p>" % " and ".join(esc(m) for m in p["members"])) if p["members"] else "", esc(styles)))
        top = '<header class="band person-hero"><div class="wrap person-grid"><figure class="person-photo%s">%s</figure><div class="person-info">%s</div></div></header>' % ("" if has_photo else " is-avatar", big, info)
        low = band('<section aria-labelledby="s"><h2 id="s">%s</h2><div class="session-list">%s</div></section>' % ("Session" if len(its) == 1 else "All %d sessions" % len(its), sess))
        page(rel, p["name"], "%s, %s from %s at the Atardecer Bachata Festival. %s %d %s on the programme." % (
            p["name"], label("performerTypes", p["type"]).lower(), country(p["country"]), p["bio"], len(its), "session" if len(its) == 1 else "sessions"),
             top + low, current="performers", crumbs=[("Home", "index.html"), ("Performers", "performers.html"), (p["name"], rel)], ld=[performer_ld(p, rel)], og_type="profile")


# ---------------------------------------------------------------- venues
def build_venues():
    cards = ""
    for v in D["venues"]:
        a = v["accessibility"]
        n = len([i for i in ITEMS if i["venueId"] == v["id"]])
        yn = lambda b: "Yes" if b else "No"
        cards += ('<article class="card venue-card">%s<h3><a href="venues/%s.html">%s</a></h3>'
                  '<p class="meta">%s · capacity %s · %d sessions</p><p>%s</p>%s<dl class="facts"><dt>Step-free</dt><dd>%s</dd><dt>Accessible toilets</dt><dd>%s</dd><dt>Quiet space</dt><dd>%s</dd></dl>'
                  '<p><a class="btn btn-2 btn-small" href="venues/%s.html">Venue details</a> <a class="btn btn-2 btn-small" href="programme.html?venue=%s">See sessions here</a></p></article>') % (
            entity_img(v["image"], "", "venue-img", "(min-width: 900px) 30vw, 92vw", 800, 600), v["slug"], esc(v["name"]), esc(v["setting"].capitalize()), v["capacity"], n, esc(v["description"]),
            address_html(v), yn(a["stepFree"]), yn(a["accessibleToilets"]), yn(a["quietSpace"]), v["slug"], v["id"])
    hero = page_hero("Venues", "Three venues within a short walk of each other along the beachfront: sand and sea by day, club floor by night.", img="g-sunset-social", kicker="Where it happens")
    page("venues.html", "Venues: beach stage, pavilion and club in Valencia",
         "The three venues of the Atardecer Bachata Festival in Valencia: Arena Stage on the beach, Pabellón Brisa and Marea Club, with addresses and access facts.",
         hero + band(map_html()) + band('<h2>The three venues</h2><div class="grid grid-3">%s</div>' % cards, "band-alt"), current="venues",
         crumbs=[("Home", "index.html"), ("Venues", "venues.html")], scripts=("venues.js",))
    for v in D["venues"]:
        a = v["accessibility"]
        its = [i for i in ITEMS if i["venueId"] == v["id"]]
        rows = "".join('<li><span class="day">%s</span> <time datetime="%s">%s</time> <a href="../sessions/%s.html">%s</a></li>' % (DAY[i["dayId"]]["label"][:3], esc(i["start"]), i["start"][11:16], i["slug"], esc(i["title"])) for i in its)
        stem = stem_of(v["image"]["src"])
        has = bool(stem and stem in MANIFEST)
        media = photo_img(stem, "../", "100vw", "page-hero-img", "", prio=True) if has else ""
        side_img = entity_img(v["image"], "../", "venue-img", "(min-width: 900px) 30vw, 92vw", 800, 600, alt=v["image"]["alt"]) if not has else ""
        hero = ('<header class="page-hero%s">%s<div class="wrap page-hero-copy"><p class="eyebrow">%s · capacity %s</p><h1>%s</h1><p class="lede">%s</p></div></header>'
                % (" has-photo" if has else "", media, esc(v["setting"].capitalize()), v["capacity"], esc(v["name"]), esc(v["description"])))
        main = ('<article><div class="layout-detail"><div><h2>Access</h2><ul><li>Step-free: %s</li><li>Accessible toilets: %s</li><li>Quiet space: %s</li></ul><p>%s</p>'
                '<section aria-labelledby="s"><h2 id="s">Sessions here (%d)</h2><ul class="plain compact">%s</ul><p><a href="../programme.html?venue=%s">Filter the programme to this venue</a></p></section></div>'
                '<aside aria-labelledby="f">%s<h2 id="f">Find it</h2>%s<dl class="facts"><dt>Setting</dt><dd>%s</dd><dt>Capacity</dt><dd>%s</dd><dt>Coordinates</dt><dd>%s, %s</dd></dl></aside></div></article>') % (
            "Yes" if a["stepFree"] else "No", "Yes" if a["accessibleToilets"] else "No", "Yes" if a["quietSpace"] else "No", esc(a["notes"]), len(its), rows, v["id"],
            side_img, address_html(v), esc(v["setting"].capitalize()), v["capacity"], v["geo"]["latitude"], v["geo"]["longitude"])
        rel = "venues/%s.html" % v["slug"]
        pl = place_ld(v)
        pl.update({"@context": "https://schema.org", "description": v["description"], "maximumAttendeeCapacity": v["capacity"],
                   "geo": {"@type": "GeoCoordinates", "latitude": v["geo"]["latitude"], "longitude": v["geo"]["longitude"]},
                   "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Step-free access", "value": a["stepFree"]},
                                      {"@type": "LocationFeatureSpecification", "name": "Accessible toilets", "value": a["accessibleToilets"]},
                                      {"@type": "LocationFeatureSpecification", "name": "Quiet space", "value": a["quietSpace"]}]})
        page(rel, v["name"], "%s in Valencia: %s Access facts and %d sessions at the Atardecer Bachata Festival." % (v["name"], v["description"], len(its)), hero + band(main), current="venues",
             crumbs=[("Home", "index.html"), ("Venues", "venues.html"), (v["name"], rel)], ld=[pl])


# ---------------------------------------------------------------- practical, tickets, roots
def build_practical():
    icons = {"plane": "plane", "train": "arrow", "local": "pin", "bike": "wave"}
    tr = "".join('<li class="card info-card">%s<h3>%s</h3><p>%s</p></li>' % (icon(icons.get(t["mode"], "pin")), esc(t["title"]), esc(t["text"])) for t in F["travel"])
    acc = "".join("<tr><th scope=\"row\">%s</th><td data-label=\"Type\">%s</td><td data-label=\"Distance to venues\">%s km</td><td data-label=\"Price\">from €%s</td><td data-label=\"Notes\">%s</td></tr>" % (
        esc(x["name"]), esc(x["type"].capitalize()), esc(x["distanceToVenuesKm"]), esc(x["priceFromPerNight"]), esc(x["notes"])) for x in F["accommodation"])
    faq = "".join('<details class="faq"><summary>%s</summary><p>%s</p></details>' % (esc(q["question"]), esc(q["answer"])) for q in F["faq"])
    coc = F["codeOfConduct"]
    feats = "".join("<li>%s</li>" % esc(x) for x in F["accessibility"]["features"])
    sus = "".join("<li>%s</li>" % esc(x) for x in F["sustainability"]["commitments"])
    princ = "".join("<li>%s</li>" % esc(x) for x in coc["principles"])
    priv = F["privacy"]
    pts = "".join("<li>%s</li>" % esc(x) for x in priv["points"])
    nav = ('<nav class="onpage" aria-label="On this page"><ul><li><a href="#travel">Travel</a></li><li><a href="#accommodation">Accommodation</a></li><li><a href="#accessibility">Accessibility</a></li>'
           '<li><a href="#faq">FAQ</a></li><li><a href="#code-of-conduct">Code of conduct</a></li><li><a href="#privacy">Privacy and cookies</a></li><li><a href="tickets.html">Tickets</a></li></ul></nav>')
    body = page_hero("Practical info", "Everything you need before you land in Valencia: how to get here, where to stay, access, answers and the code of conduct.", img="g-promenade", kicker="Plan your visit")
    body += band(nav + '<section id="travel" aria-labelledby="h-travel"><h2 id="h-travel">Travel</h2><ul class="grid grid-2 plain">%s</ul><h3>The weather in June</h3><p>%s</p>'
                 '<h3>Getting here lightly</h3><p>%s</p><ul>%s</ul></section>' % (tr, esc(F["weather"]["summary"]), esc(F["sustainability"]["summary"]), sus))
    body += band('<section id="accommodation" aria-labelledby="h-acc"><h2 id="h-acc">Accommodation</h2><p>Places to stay near the venues. Prices are examples, per night.</p>'
                 '<div class="table-wrap"><table><caption>Where to stay</caption><thead><tr><th scope="col">Place</th><th scope="col">Type</th><th scope="col">Distance to venues</th><th scope="col">Price</th><th scope="col">Notes</th></tr></thead><tbody>%s</tbody></table></div></section>' % acc, "band-alt")
    body += band('<section id="accessibility" aria-labelledby="h-a11y"><h2 id="h-a11y">Accessibility</h2><p>%s</p><ul>%s</ul><p>See the access facts for each venue on the <a href="venues.html">Venues</a> page.</p></section>'
                 % (esc(F["accessibility"]["summary"]), feats))
    body += band('<section id="faq" aria-labelledby="h-faq"><h2 id="h-faq">Frequently asked questions</h2>%s</section>' % faq, "band-alt")
    body += band('<section id="code-of-conduct" aria-labelledby="h-coc"><h2 id="h-coc">Code of conduct</h2><p>%s</p><ol>%s</ol><p>To report a problem, tell any staff member or write to <a href="mailto:%s">%s</a>.</p></section>'
                 % (esc(coc["summary"]), princ, esc(coc["reportContact"]), esc(coc["reportContact"])))
    body += band('<section id="privacy" aria-labelledby="h-priv"><h2 id="h-priv">Privacy and cookies</h2><p>%s</p><ul>%s</ul></section>' % (esc(priv["summary"]), pts), "band-alt")
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q["question"], "acceptedAnswer": {"@type": "Answer", "text": q["answer"]}} for q in F["faq"]]}]
    page("practical.html", "Practical info: travel, accommodation, access, FAQ and code of conduct",
         "Plan your trip to the Atardecer Bachata Festival in Valencia: travel options, places to stay, accessibility, answers to common questions, the code of conduct and privacy.",
         body, current="practical", crumbs=[("Home", "index.html"), ("Practical info", "practical.html")], ld=ld)


def checkout_html():
    radios = ""
    for i, t in enumerate(F["tickets"]):
        mn = 4 if "4 or more" in t["name"] else 1
        radios += ('<label class="choice choice-pass"><input type="radio" name="pass" value="%s" data-price="%s" data-min="%d" data-name="%s"%s><span><strong>%s</strong><b class="choice-price">€%s</b>'
                   '<small>%s</small></span></label>') % (esc(t["id"]), esc(t["price"]), mn, esc(t["name"]), " checked" if i == 0 else "", esc(t["name"]), esc(t["price"]), esc(t["notes"]))
    return ('<section class="checkout" id="checkout" aria-labelledby="co-h"><h2 id="co-h">Order your pass</h2>'
            '<p class="lede">This is a demonstration: no payment is taken and no real ticket is issued. Your order and a demo ticket are kept in this browser only.</p>'
            '<div class="checkout-grid" id="checkout-grid"><form id="order-form" novalidate>'
            '<fieldset class="co-step"><legend>1. Choose your pass</legend><div class="choices pass-choices">%s</div>'
            '<div class="field"><label for="co-qty">Number of passes</label><input id="co-qty" name="qty" type="text" inputmode="numeric" pattern="[0-9]*" autocomplete="off" value="1" aria-describedby="co-qty-hint co-qty-err">'
            '<p class="hint" id="co-qty-hint">Whole numbers from 1 to 10. The Group Full Pass needs 4 or more.</p><p class="error" role="alert" id="co-qty-err" hidden></p></div></fieldset>'
            '<fieldset class="co-step"><legend>2. Your details</legend>'
            '<div class="field"><label for="co-name">Name</label><input id="co-name" name="name" type="text" autocomplete="name" required aria-describedby="co-name-err"><p class="error" role="alert" id="co-name-err" hidden></p></div>'
            '<div class="field"><label for="co-email">Email</label><input id="co-email" name="email" type="email" autocomplete="email" required aria-describedby="co-email-err"><p class="error" role="alert" id="co-email-err" hidden></p></div>'
            '<div class="field"><label class="check-label" for="co-ok"><input id="co-ok" name="ok" type="checkbox" required aria-describedby="co-ok-err"><span>I understand this is a demonstration. No payment is taken and no real ticket is issued.</span></label>'
            '<p class="error" role="alert" id="co-ok-err" hidden></p></div></fieldset>'
            '<p><button class="btn btn-lg" type="submit">Place demo order</button></p></form>'
            '<aside class="order-summary" aria-labelledby="os-h"><h3 id="os-h">Your order</h3><div id="os-body" aria-live="polite"></div><p class="meta">No payment is taken. No card details are asked for.</p></aside></div>'
            '<div class="order-confirmation" id="order-confirmation" hidden></div></section>') % radios


def build_tickets():
    rows = "".join('<tr><th scope="row">%s</th><td data-label="Price">€%s</td><td data-label="Includes"><ul>%s</ul></td><td data-label="Notes">%s</td></tr>' % (
        esc(t["name"]), esc(t["price"]), "".join("<li>%s</li>" % esc(x) for x in t["includes"]), esc(t["notes"])) for t in F["tickets"])
    cards = "".join('<article class="pass" id="pass-%s"><h3>%s</h3><p class="price">€%s</p><ul class="check">%s</ul><p class="meta">%s</p>'
                    '<p><button class="btn" type="button" data-choose="%s" hidden>Choose this pass</button></p></article>' % (
        esc(t["id"]), esc(t["name"]), esc(t["price"]), "".join("<li>%s</li>" % esc(x) for x in t["includes"]), esc(t["notes"]), esc(t["id"])) for t in F["tickets"])
    body = page_hero("Tickets", "Four passes for the Atardecer Bachata Festival, 25–27 June 2027. The Full Pass costs €%s and includes every workshop, social and show." % esc(F["tickets"][0]["price"]),
                     img="g-club-crowd", kicker="Passes and prices")
    body += band('<h2>Choose a pass</h2><div class="pass-grid">%s</div><noscript><p class="banner">Ordering needs JavaScript. Without it you can still compare the passes here. To book, write to <a href="mailto:%s">%s</a>.</p></noscript>'
                 % (cards, esc(F["contact"]["email"]), esc(F["contact"]["email"])))
    body += band(checkout_html(), "band-alt band-checkout")
    body += band('<h2>Compare the passes</h2><div class="table-wrap"><table><caption>Passes and prices</caption><thead><tr><th scope="col">Pass</th><th scope="col">Price</th><th scope="col">Includes</th><th scope="col">Notes</th></tr></thead><tbody>%s</tbody></table></div>'
                 '<p>Questions about groups: <a href="mailto:%s">%s</a>. <a href="programme.html">Choose your sessions first</a> and see what each pass covers.</p>' % (rows, esc(F["contact"]["email"]), esc(F["contact"]["email"])))
    offers = [{"@type": "Offer", "name": t["name"], "price": t["price"], "priceCurrency": t["currency"], "url": abs_url("tickets.html")} for t in F["tickets"]]
    ld = [{"@context": "https://schema.org", "@type": "Festival", "name": SITE, "startDate": F["startDate"], "endDate": F["endDate"], "offers": offers}]
    page("tickets.html", "Tickets and prices", "Compare the four passes for the Atardecer Bachata Festival, Valencia, 25–27 June 2027: Full Pass €%s, Party Pass, Saturday Day Pass and Group Pass, and place a demo order." % F["tickets"][0]["price"],
         body, current="tickets", crumbs=[("Home", "index.html"), ("Practical info", "practical.html"), ("Tickets", "tickets.html")], ld=ld, sticky=False, scripts=("tickets.js",))


def build_roots():
    R = F["roots"]
    tl = "".join('<li><strong class="year">%s</strong><span>%s</span></li>' % (esc(t["year"]), esc(t["text"])) for t in R["timeline"])
    ins = ""
    for i in R["instruments"]:
        media = ""
        if i.get("image"):
            media = entity_img(i["image"], "", "instrument-img", "(min-width: 900px) 18vw, 46vw", 400, 400)
        ins += '<li class="card instrument">%s<h3>%s</h3><p>%s</p></li>' % (media, esc(i["name"]), esc(i["text"]))
    listen = R["listening"]
    body = page_hero("Roots: the story of bachata dominicana", esc(R["intro"]), img="roots-barrio-dusk", kicker="Where the dance comes from")
    body += band('<div class="prose">%s</div>' % "".join("<p>%s</p>" % esc(t) for t in R["story"]))
    body += band('<section aria-labelledby="t"><h2 id="t">A short timeline</h2><ol class="timeline">%s</ol></section>' % tl, "band-alt")
    body += band('<section aria-labelledby="i"><h2 id="i">The sound</h2><ul class="grid instruments plain">%s</ul></section>' % ins)
    body += band('<section aria-labelledby="l"><h2 id="l">%s</h2><ol class="listen">%s</ol><p class="btn-row"><a class="btn" href="programme.html?daypart=day">Find a roots session in the programme</a>'
                 '<a class="btn btn-2" href="search.html?q=dominicana">Search "dominicana"</a></p></section>' % (esc(listen["title"]), "".join("<li>%s</li>" % esc(x) for x in listen["points"])), "band-alt")
    page("roots.html", "Roots: the story of bachata dominicana", "The story of bachata dominicana from the first recordings in the Dominican Republic to the festivals of today, with a timeline, the instruments that make the sound and a short listening guide.",
         body, current="roots", crumbs=[("Home", "index.html"), ("Roots", "roots.html")])


def build_dynamic():
    body = page_hero("Search results", "", compact=True)
    body += band('<div id="results" aria-live="polite"><p>Type a name, a session or a venue in the search box at the top of the page.</p>'
                 '<noscript><p>Search needs JavaScript. You can browse instead: <a href="programme.html">programme</a>, <a href="performers.html">performers</a>, <a href="venues.html">venues</a>.</p></noscript>'
                 '<h2 id="pop">Popular searches</h2><ul><li><a href="search.html?q=beginner">beginner</a></li><li><a href="search.html?q=guitar">guitar</a></li>'
                 '<li><a href="search.html?q=marisol">marisol</a></li><li><a href="search.html?q=sunset">sunset</a></li></ul></div>')
    page("search.html", "Search", "Search the Atardecer Bachata Festival for sessions, performers, venues, Roots and the FAQ.", body,
         current="", crumbs=[("Home", "index.html"), ("Search results", "search.html")], data_js=True, scripts=("search.js",), dynamic=True)
    body = page_hero("My Programme", "", compact=True)
    body += band('<div id="content"><p>This page shows the sessions you saved. It needs JavaScript and a browser that allows storage.</p></div>')
    page("my-programme.html", "My Programme", "Your personal programme for the Atardecer Bachata Festival: saved sessions, clash warnings and a calendar download.", body,
         current="my", crumbs=[("Home", "index.html"), ("My Programme", "my-programme.html")], data_js=True, scripts=("my-programme.js",), dynamic=True)
    form = ('<noscript><p class="banner">Sign-up and log-in need JavaScript. Without it you can still browse the whole programme.</p></noscript>'
            '<p class="banner" id="reason" hidden></p><p class="banner"><strong>Demo only.</strong> Nothing leaves your browser. Do not use a real password. The password is accepted but never stored.</p>'
            '<div class="layout-two"><form id="signup" novalidate aria-labelledby="su-title"><fieldset><legend id="su-title">New here? Sign up</legend><p class="hint">All fields are required.</p>'
            '<div class="field"><label for="su-name">Name</label><input id="su-name" name="name" type="text" required autocomplete="given-name" aria-describedby="su-name-err"><p class="error" role="alert" id="su-name-err" hidden></p></div>'
            '<div class="field"><label for="su-email">Email</label><input id="su-email" name="email" type="email" required autocomplete="email" aria-describedby="su-email-err"><p class="error" role="alert" id="su-email-err" hidden></p></div>'
            '<div class="field"><label for="su-pass">Demo password</label><input id="su-pass" name="password" type="password" required autocomplete="new-password" aria-describedby="su-pass-hint su-pass-err"><p class="hint" id="su-pass-hint">Any text. It is not stored.</p><p class="error" role="alert" id="su-pass-err" hidden></p></div>'
            '<button class="btn" type="submit">Create demo account</button></fieldset></form>'
            '<form id="login" novalidate aria-labelledby="li-title"><fieldset><legend id="li-title">Already have an account? Log in</legend>'
            '<div class="field"><label for="li-email">Email</label><input id="li-email" name="email" type="email" required autocomplete="email" aria-describedby="li-email-err"><p class="error" role="alert" id="li-email-err" hidden></p></div>'
            '<div class="field"><label for="li-pass">Demo password</label><input id="li-pass" name="password" type="password" required autocomplete="current-password" aria-describedby="li-pass-err"><p class="error" role="alert" id="li-pass-err" hidden></p></div>'
            '<button class="btn" type="submit">Log in</button></fieldset></form></div>')
    page("login.html", "Log in / Sign up", "Demo sign-up and login for My Programme at the Atardecer Bachata Festival. Nothing leaves your browser.",
         page_hero("Log in / Sign up", "", compact=True) + band(form), current="", crumbs=[("Home", "index.html"), ("Log in / Sign up", "login.html")], scripts=("login.js",), sticky=False)


def build_404():
    """404.html at the repo root: GitHub Pages shows it for every unknown address of the project site, so all links are absolute."""
    links = "".join('<li><a class="btn btn-2" href="%s%s">%s</a></li>' % (BASE_URL, h, n) for n, h in (("Home", "index.html"), ("Programme", "programme.html"), ("Performers", "performers.html"), ("Tickets", "tickets.html")))
    body = page_hero("Page not found", "We could not find that page. It may have moved, or the address has a typo.", compact=True)
    body += band('<p>Try the search box at the top of the page, or go to one of these:</p><ul class="plain btn-row">%s</ul>' % links)
    page("404.html", "Page not found", "This page does not exist. Go back to the Atardecer Bachata Festival home page.", body, base=BASE_URL, out=ROOT / "404.html",
         head_extra='<meta name="robots" content="noindex">', sticky=False, canon=False)


def build_files():
    urls = [("" if r == "index.html" else r) for r in pages_written]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        "  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (esc(abs_url(u)), TODAY) for u in urls if u not in ("my-programme.html", "login.html")) + "</urlset>\n"
    (WEB / "sitemap.xml").write_text(sm, encoding="utf-8")
    (WEB / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /web-design-project/web/my-programme.html\nDisallow: /web-design-project/web/login.html\nSitemap: %s\n" % abs_url("sitemap.xml"), encoding="utf-8")
    llms = ["# %s" % SITE, "", "> %s" % F["description"], "", "Fictional festival for a course project. 3 days (25-27 June 2027), %d venues in Valencia, %d performers, %d sessions." % (len(D["venues"]), len(D["performers"]), len(D["programmeItems"])),
            "", "## Key pages", "- [Programme](%s): all sessions, filterable by day, venue, type, level, role" % abs_url("programme.html"), "- [Performers](%s): instructors, DJs, bands, singers, show teams" % abs_url("performers.html"),
            "- [Venues](%s): Arena Stage, Pabellón Brisa, Marea Club, with access facts" % abs_url("venues.html"), "- [Tickets](%s): four passes, Full Pass EUR %s" % (abs_url("tickets.html"), F["tickets"][0]["price"]),
            "- [Practical info](%s): travel, accommodation, accessibility, FAQ, code of conduct, privacy" % abs_url("practical.html"), "- [Roots](%s): story of bachata dominicana" % abs_url("roots.html"),
            "", "## Facts", "- Name: %s, %s" % (SITE, F["editionLabel"]), "- Dates: %s to %s" % (F["startDate"], F["endDate"]), "- Location: %s, %s" % (F["city"], F["country"]),
            "- Styles: " + ", ".join(F["genres"]), "- Contact: %s" % F["contact"]["email"], "", "## Notes", "- Every session, performer and venue has its own page with structured data (JSON-LD).", "- Accounts, saved sessions and ticket orders are a browser-only demo, not real accounts or payments.", ""]
    (WEB / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    # id -> [start, end, title] for the clash check on pages that do not load data.js (generated, never edited by hand)
    times = {i["id"]: [i["start"], i["end"], i["title"]] for i in ITEMS}
    (WEB / "js" / "times.js").write_text("/* Generated by scripts/build-site.py from data.json. Do not edit. */\nwindow.SESSION_TIMES=%s;\n" % json.dumps(times, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    for old in list((WEB / "sessions").glob("*.html")) + list((WEB / "performers").glob("*.html")) + list((WEB / "venues").glob("*.html")):
        old.unlink()
    build_home(); build_programme(); build_sessions(); build_performers(); build_venues(); build_practical(); build_tickets(); build_roots(); build_dynamic(); build_404(); build_files()
    print("wrote %d pages into web/ (+ sitemap.xml, robots.txt, llms.txt)%s" % (len(pages_written), "" if MANIFEST else " [no photos yet: illustrations used]"))


if __name__ == "__main__":
    main()
