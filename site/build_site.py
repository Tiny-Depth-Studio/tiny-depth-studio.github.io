"""Render index.html and 404.html: the Tiny Depth Studio home page.

Cards come from site/games.py (name, genre, description, site) plus
site/data/games.json (Steam button, release date, header image), which
site/steam.py writes.

The pages ship no JavaScript and no inline style. assets/site.css is written here too, from the studio's shared
base stylesheet (site/base_style.py, the same file on every Tiny Depth Studio site) and the studio theme
(site/landing_style.py). The Content-Security-Policy
allows the stylesheet and images from this origin only, so nothing on the page
can load or run anything from anywhere else.

Links to game sites are absolute, so the page also works when opened from disk.

Run:  python site/steam.py && python site/build_site.py
"""

import html
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from games import GAMES
import landing_style

DATA = os.path.join(HERE, "data", "games.json")

STUDIO = "Tiny Depth Studio"
SITE_URL = "https://tiny-depth-studio.github.io/"
EMAIL = "tinydepthstudio@gmail.com"
YEAR = 2026

CSP = "; ".join([
    "default-src 'none'",
    "img-src 'self'",
    "style-src 'self'",
    "base-uri 'none'",
    "form-action 'none'",
    "upgrade-insecure-requests",
])

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{description}">
<meta property="og:title" content="{studio}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{site_url}assets/logo.png">
<meta property="og:type" content="website">
<link rel="canonical" href="{site_url}">
<link rel="icon" type="image/png" href="{root}assets/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
<div class="topbar">
  <div class="topbar-inner">
    <a class="topbar-brand" href="{root}"><img src="{root}assets/logo.png" alt="" width="28" height="28"><span>{studio}</span></a>
    <nav class="topbar-nav" aria-label="Sections">
      <a href="{root}#games">Games</a>
      <a href="{root}#about">About</a>
      <a href="{root}#contact">Contact</a>
    </nav>
    <a class="btn sm topbar-cta" href="mailto:{email}">Get in touch</a>
  </div>
</div>
"""

FOOT = """
<div class="wrap">
  <footer class="site">
    <span>© {year} <a href="{root}">{studio}</a> · <a href="mailto:{email}">{email}</a></span>
    <span class="footer-games">{game_links}</span>
  </footer>
</div>
</body>
</html>
"""

INDEX = """
<header class="hero" id="top">
  <div class="wrap">
    <img class="hero-logo" src="assets/logo.png" alt="{studio} logo" width="512" height="512">
    <span class="kicker">Independent game studio</span>
    <h1>{studio}</h1>
    <p class="lede">An independent game studio making games that are easy to start and hard to put down.</p>
    <div class="hero-actions">
      <a class="btn" href="#games">Our games</a>
      <a class="btn ghost" href="mailto:{email}">Get in touch</a>
    </div>
  </div>
</header>

<main>
  <section class="block" id="games">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">Games</span>
        <h2>Our games</h2>
        <p class="block-dek">Every game has its own site with a player guide, update notes and its legal pages.</p>
      </div>
      <div class="card-grid games">
{cards}
        <div class="card game soon">More games are on the way.</div>
      </div>
    </div>
  </section>

  <section class="block" id="about">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">About</span>
        <h2>The studio</h2>
        <p class="block-dek">{studio} builds and runs its games end to end: design, code, art direction, live updates and player support. Every game gets its own site with guides, update notes and its legal pages.</p>
      </div>
    </div>
  </section>

  <section class="block" id="contact">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">Contact</span>
        <h2>Get in touch</h2>
        <p class="block-dek">Questions, press, creators and player support: one address, read by the people who make the games.</p>
      </div>
      <div class="legal-row">
        <a class="btn" href="mailto:{email}">{email}</a>
      </div>
    </div>
  </section>
</main>
"""

CARD = """        <article class="card lift game {slug}">
          {cover}
          <div class="body">
            <h3>{name}</h3>
            <span class="card-meta">{meta}</span>
            <p>{description}</p>
            <div class="actions">
              <a class="btn" href="{site}">Game website</a>
              {store}
            </div>
            <div class="legal">
              <a href="{site}privacy-policy.html">Privacy Policy</a>
              <a href="{site}terms-of-service.html">Terms of Service</a>
            </div>
          </div>
        </article>"""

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


def esc(text):
    return html.escape(text or "", quote=True)


def meta_line(game, store):
    parts = [game["genre"], "Steam"]
    if not store["store_live"] or store.get("coming_soon"):
        parts.append("Coming soon")
    elif store.get("release_date"):
        parts.append("Released " + store["release_date"])
    return " · ".join(esc(part) for part in parts)


def store_button(store):
    if not store["store_live"]:
        return '<span class="btn soon" aria-disabled="true">Coming soon to Steam</span>'
    label = "Wishlist on Steam" if store.get("coming_soon") else "Steam page"
    return '<a class="btn ghost" href="{0}">{1}</a>'.format(esc(store["store_url"]), label)


def card(game, store):
    site = game["site"]
    if not site.startswith("https://") or not site.endswith("/"):
        raise ValueError("game site must be an https URL ending in '/': {0}".format(site))
    image = store.get("header_image") or ""
    if image and not os.path.exists(os.path.join(ROOT, image)):
        raise FileNotFoundError("missing card image {0}".format(image))
    if image:
        cover = '<a href="{0}"><img src="{1}" alt="{2}" width="460" height="215" loading="lazy"></a>'.format(
            esc(site), esc(image), esc(game["name"]))
    else:
        cover = '<a class="cover" href="{0}"><span>{1}</span></a>'.format(esc(site), esc(game["name"]))
    return CARD.format(
        slug=esc(game["slug"]),
        site=esc(site),
        name=esc(game["name"]),
        cover=cover,
        meta=meta_line(game, store),
        description=esc(game["description"]),
        store=store_button(store),
    )


def page(title, description, root, body):
    head = HEAD.format(csp=CSP, title=esc(title), description=esc(description),
                       studio=STUDIO, site_url=SITE_URL, root=root, email=EMAIL)
    links = " · ".join('<a href="{0}">{1}</a>'.format(esc(game["site"]), esc(game["name"]))
                       for game in GAMES)
    return head + body + FOOT.format(year=YEAR, studio=STUDIO, game_links=links, root=root or SITE_URL,
                                     email=EMAIL)


def write(name, text):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(text)


def main():
    data = json.load(io.open(DATA, encoding="utf-8"))
    names = [game["name"] for game in GAMES]
    description = "{0} is an independent game studio. Home of {1}.".format(
        STUDIO, " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else names[0])

    cards = "\n".join(card(game, data[game["slug"]]) for game in GAMES)
    write("index.html", page(STUDIO, description, "",
                             INDEX.format(studio=STUDIO, email=EMAIL, cards=cards)))
    write("404.html", page("Page not found - " + STUDIO, description, "/", NOT_FOUND))
    write(os.path.join("assets", "site.css"), landing_style.CSS.lstrip("\n"))
    print("index.html: {0} games".format(len(GAMES)))


if __name__ == "__main__":
    main()
