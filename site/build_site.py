"""Render the Tiny Depth Studio home page in every studio language, and 404.html.

  site/games.py                 the games, in card order: slug, name, Steam app id, game site
  site/data/games.json          store state, release date and header image per game (written by site/steam.py)
  site/data/store_text.json     each game's Steam short description per language
                                (written by site/store_text.py from the marketing repository)
  site/data/i18n/common.json    page text every studio site shares, in every language (genre lines included)
  site/data/i18n/site.json      the studio page's own text, in every language

English is index.html; every other language is <code>/index.html, with a language menu in the top bar and hreflang
links between them. The flags in that menu (assets/flags/, drawn by site/flags.py) serve all four studio sites.
404.html stays English and links absolutely, since GitHub Pages serves it at any depth.

The pages ship no JavaScript and no inline style. assets/site.css is written here too, from the shared base
stylesheet (site/base_style.py, the same file on every Tiny Depth Studio site) and the studio theme
(site/landing_style.py). The Content-Security-Policy allows the stylesheet and images from this origin only.

Run:  python site/steam.py && python site/build_site.py
"""

import datetime
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from games import GAMES
import i18n
import landing_style
from i18n import esc

STUDIO = "Tiny Depth Studio"
SITE_URL = "https://tiny-depth-studio.github.io/"
EMAIL = "tinydepthstudio@gmail.com"
MONTH_NAMES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
               "november", "december"]
BRAND = '<span lang="en" translate="no">{0}</span>'

CSP = "; ".join([
    "default-src 'none'",
    "img-src 'self'",
    "style-src 'self'",
    "base-uri 'none'",
    "form-action 'none'",
    "upgrade-insecure-requests",
])


def load(name):
    return json.load(io.open(os.path.join(HERE, "data", name), encoding="utf-8"))


def parse_release(raw):
    """Steam's release text as ("day", date), ("month", year, month), ("year", year) or None."""
    raw = (raw or "").strip()
    for pattern in ("%d %b, %Y", "%d %b %Y", "%b %d, %Y", "%d %B %Y", "%B %d, %Y", "%Y-%m-%d"):
        try:
            return ("day", datetime.datetime.strptime(raw, pattern).date())
        except ValueError:
            pass
    match = re.match(r"^([A-Za-z]+)\.? (\d{4})$", raw)
    if match:
        name = match.group(1).lower()
        for index, month in enumerate(MONTH_NAMES, 1):
            if month.startswith(name[:3]) and month.startswith(name):
                return ("month", int(match.group(2)), index)
    match = re.match(r"^(\d{4})$", raw)
    return ("year", int(match.group(1))) if match else None


def release_text(text, store):
    release = parse_release(store.get("release_date"))
    if not store.get("store_live") or release is None:
        return text("cta.soon_short")
    if release[0] == "day":
        shown = text.date(release[1])
    elif release[0] == "month":
        shown = text.month_year(release[1], release[2])
    else:
        shown = str(release[1])
    return text("chip.release_date" if store.get("coming_soon") else "chip.released", date=shown)


def store_button(text, store):
    if not store["store_live"]:
        return '<span class="btn soon" aria-disabled="true">{0}</span>'.format(text.html("cta.soon"))
    label = "cta.wishlist" if store.get("coming_soon") else "studio.steam_page"
    return '<a class="btn ghost" href="{0}">{1}</a>'.format(esc(store["store_url"]), text.html(label))


def cover(game, store):
    """Steam's header once the store page is public; until then the game's own cover, when one is committed."""
    image = store.get("header_image") or ""
    fallback = "assets/games/{0}/cover.jpg".format(game["slug"])
    if not image and os.path.exists(os.path.join(ROOT, fallback)):
        image = fallback
    if image and not os.path.exists(os.path.join(ROOT, image)):
        raise FileNotFoundError("missing card image {0}".format(image))
    return image


def card(game, store, blurb, text, prefix):
    site = game["site"]
    if not site.startswith("https://") or not site.endswith("/"):
        raise ValueError("game site must be an https URL ending in '/': {0}".format(site))
    name = BRAND.format(esc(game["name"]))
    image = cover(game, store)
    if image:
        art = '<a href="{0}"><img src="{1}{2}" alt="{3}" width="460" height="215" loading="lazy"></a>'.format(
            esc(site), prefix, esc(image), esc(game["name"]))
    else:
        art = '<a class="cover" href="{0}">{1}</a>'.format(esc(site), name)
    code = text.language.code
    short = blurb.get(code)
    description = '<p>{0}</p>'.format(esc(short["short"])) if short else \
        '<p lang="en">{0}</p>'.format(esc(blurb["en"]["short"]))
    meta = " · ".join(esc(part) for part in (text("game." + game["slug"]), "Steam", release_text(text, store)))
    return """        <article class="card lift game {slug}">
          {art}
          <div class="body">
            <h3>{name}</h3>
            <span class="card-meta">{meta}</span>
            {description}
            <div class="actions">
              <a class="btn" href="{site}{folder}">{website}</a>
              {store}
            </div>
            <div class="legal">
              <a href="{site}privacy-policy.html" hreflang="en">{privacy}</a>
              <a href="{site}terms-of-service.html" hreflang="en">{terms}</a>
            </div>
          </div>
        </article>""".format(
        slug=esc(game["slug"]), art=art, name=name, meta=meta, description=description, site=esc(site),
        folder=text.language.folder if code in game.get("languages", [code]) else "",
        website=text.html("studio.website"),
        store=store_button(text, store), privacy=text.html("legal.privacy"), terms=text.html("legal.terms"))


def head(language, title, description, prefix, canonical, alternates, robots=False):
    return """<!DOCTYPE html>
<html lang="{lang}"{dir}>
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{studio}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{site_url}assets/logo.png">
<meta property="og:type" content="website">
{robots}{canonical}{alternates}<link rel="icon" type="image/png" href="{prefix}assets/favicon.png">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
""".format(lang=language.html, dir=language.dir_attr, csp=CSP, title=esc(title), description=esc(description),
           studio=STUDIO, site_url=SITE_URL,
           robots='<meta name="robots" content="noindex">\n' if robots else "",
           canonical='<link rel="canonical" href="{0}">\n'.format(esc(canonical)) if canonical else "",
           alternates=alternates, prefix=prefix)


def topbar(text, home, logo, cta, menu=""):
    nav = "".join('<a href="{0}#{1}">{2}</a>'.format(home, anchor, text.html("nav." + anchor))
                  for anchor in ("games", "about", "contact"))
    return """<div class="topbar">
  <div class="topbar-inner">
    <a class="topbar-brand" href="{home}"><img src="{logo}" alt="" width="28" height="28">{brand}</a>
    <nav class="topbar-nav" aria-label="{studio}">{nav}</nav>
    <div class="topbar-end">{cta}{menu}</div>
  </div>
</div>
""".format(home=home or "./", logo=logo,
           brand=BRAND.format(STUDIO), studio=STUDIO, nav=nav, cta=cta, menu=menu)


def footer(home):
    links = " · ".join('<a href="{0}" lang="en" translate="no">{1}</a>'.format(esc(game["site"]), esc(game["name"]))
                       for game in GAMES)
    return """
<div class="wrap">
  <footer class="site">
    <span>© {year} <a href="{home}">{brand}</a> · <a href="mailto:{email}">{email}</a></span>
    <span class="footer-games">{links}</span>
  </footer>
</div>
</body>
</html>
""".format(year=datetime.date.today().year, home=home, brand=BRAND.format(STUDIO), email=EMAIL, links=links)


def home_page(site, code, data, blurbs):
    text = site.text(code)
    language = site.language(code)
    prefix = language.prefix
    names = ", ".join(game["name"] for game in GAMES)
    description = text("studio.description", studio=STUDIO, games=names)
    menu = i18n.language_menu(site, code, lambda other: prefix + other.folder, text("lang.label"))
    cta = '<a class="btn sm topbar-cta" href="mailto:{0}">{1}</a>'.format(EMAIL, text.html("studio.contact"))
    cards = "\n".join(card(game, data[game["slug"]], blurbs[game["slug"]], text, prefix) for game in GAMES)
    body = """
<header class="hero" id="top">
  <div class="wrap">
    <img class="hero-logo" src="{prefix}assets/logo.png" alt="{logo_alt}" width="512" height="512">
    <span class="kicker">{kicker}</span>
    <h1>{brand}</h1>
    <p class="lede">{lede}</p>
    <div class="hero-actions">
      <a class="btn" href="#games">{games_title}</a>
      <a class="btn ghost" href="mailto:{email}">{contact}</a>
    </div>
  </div>
</header>

<main>
  <section class="block" id="games">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">{nav_games}</span>
        <h2>{games_title}</h2>
        <p class="block-dek">{games_dek}</p>
      </div>
      <div class="card-grid games">
{cards}
        <div class="card game soon">{more}</div>
      </div>
    </div>
  </section>

  <section class="block" id="about">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">{nav_about}</span>
        <h2>{about_title}</h2>
        <p class="block-dek">{about_dek}</p>
      </div>
    </div>
  </section>

  <section class="block" id="contact">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">{nav_contact}</span>
        <h2>{contact}</h2>
        <p class="block-dek">{contact_dek}</p>
      </div>
      <div class="legal-row">
        <a class="btn" href="mailto:{email}">{email}</a>
      </div>
    </div>
  </section>
</main>
""".format(prefix=prefix, logo_alt=text.html("studio.logo_alt", studio=STUDIO), kicker=text.html("studio.kicker"),
           brand=BRAND.format(STUDIO), lede=text.html("studio.lede"), games_title=text.html("studio.games_title"),
           contact=text.html("studio.contact"), email=EMAIL, nav_games=text.html("nav.games"),
           games_dek=text.html("studio.games_dek"), cards=cards, more=text.html("studio.more"),
           nav_about=text.html("nav.about"), about_title=text.html("studio.about_title"),
           about_dek=esc(text("studio.about_dek", studio=STUDIO)).replace(STUDIO, BRAND.format(STUDIO)),
           nav_contact=text.html("nav.contact"), contact_dek=text.html("studio.contact_dek"))
    alternates = i18n.alternates(site, lambda other: SITE_URL + other.folder)
    return (head(language, STUDIO, description, prefix, SITE_URL + language.folder, alternates)
            + topbar(text, "", prefix + "assets/logo.png", cta, menu) + body + footer("./" if code == "en" else "../"))


NOT_FOUND = """
<header class="hero">
  <div class="wrap">
    <span class="kicker">404</span>
    <h1>Nothing down here</h1>
    <p class="lede">This page does not exist. It may have moved, or the link was mistyped.</p>
    <div class="hero-actions">
      <a class="btn" href="/">Back to the studio</a>
      <a class="btn ghost" href="/#games">Our games</a>
    </div>
  </div>
</header>
"""


def not_found(site):
    text = site.text("en")
    cta = '<a class="btn sm topbar-cta" href="mailto:{0}">{1}</a>'.format(EMAIL, text.html("studio.contact"))
    return (head(site.language("en"), "Page not found - " + STUDIO, text("studio.description", studio=STUDIO,
                 games=", ".join(game["name"] for game in GAMES)), "/", "", "", robots=True)
            + topbar(text, "/", "/assets/logo.png", cta) + NOT_FOUND + footer("/"))


def main():
    data = load("games.json")
    blurbs = load("store_text.json")
    common = load(os.path.join("i18n", "common.json"))
    codes = [language["code"] for language in common["languages"]]
    site = i18n.Site(HERE, codes)
    for code in codes:
        i18n.write(ROOT, site.language(code).folder + "index.html", home_page(site, code, data, blurbs))
    i18n.write(ROOT, "404.html", not_found(site))
    i18n.write(ROOT, os.path.join("assets", "site.css"), landing_style.CSS.lstrip("\n"))
    print("Studio home page: {0} languages, {1} games, 404".format(len(codes), len(GAMES)))


if __name__ == "__main__":
    main()
