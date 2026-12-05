# Tiny Depth Studio site

Studio home page, served by GitHub Pages at https://tiny-depth-studio.github.io/ (organization site: the repository
name `tiny-depth-studio.github.io` is what puts it at the domain root).

- The page comes in 31 languages: English is `index.html`, every other language `<code>/index.html`, switched by a
  flag menu in the top bar. `404.html` stays English.
- `index.html`, `<code>/index.html`, `404.html` and the stylesheet `assets/site.css` are **generated** by
  `site/build_site.py`; never hand-edit them. The stylesheet is the studio's base, `site/base_style.py` (the same file in all four site
  repositories: this one and the three `<Game>-Legal` sites, so they keep one family look; change it in all four
  together), plus the studio theme in `site/landing_style.py`. `assets/` also holds the studio logo (512 px, square), the favicon, the touch icon, the card art in `assets/games/<slug>/` (`header.jpg` from Steam once the store page is public, `cover.jpg` committed by hand until then) and the language flags.
- `assets/flags/<code>.svg` are drawn by `site/flags.py` and serve all four sites: the game sites are project pages
  on this same domain and load them from `/assets/flags/`. Do not move them.
- Page text: `site/i18n.py` and `site/data/i18n/common.json` (languages, dates and the text every studio site
  shares; the same files in all four site repositories), `site/data/i18n/site.json` (this page's own text). A build
  fails when a language misses a key. Each card's description is the game's Steam short description in that
  language (`site/data/store_text.json`, written by `site/store_text.py` from the marketing repository).
- Every game keeps its own site in its own repository, published as a project page under this domain:
  - Clicker Ore: `Tiny-Depth-Studio/Clicker-Ore-Legal` at https://tiny-depth-studio.github.io/Clicker-Ore-Legal/.
    Its address must not move: shipped game builds read its privacy policy and `site/data/updates_*.json` from there.
  - Button Islands: `Tiny-Depth-Studio/Button-Islands-Legal` at https://tiny-depth-studio.github.io/Button-Islands-Legal/.
    The game opens its privacy policy and terms from there.
  - Pixel Glitch: `Tiny-Depth-Studio/Pixel-Glitch-Legal` at https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/.
    The game opens its privacy policy and terms from there.
- Links to game sites are absolute (`https://tiny-depth-studio.github.io/...`) so the page also works when opened from
  disk.

## Build

```bash
python site/steam.py        # Steam status, release date and header art -> site/data/games.json, assets/games/
python site/store_text.py   # each game's store short description per language (marketing repository)
python site/flags.py        # draw assets/flags/<code>.svg (only after adding a language)
python site/build_site.py   # render every language's page, 404.html and assets/site.css
```

`.github/workflows/refresh.yml` runs both twice a day, on every push that touches `site/`, and on
demand, and commits only when something changed. When a game's store page goes public, its card switches from
"Coming soon to Steam" to the Steam button and the store header on the next run.

## Adding a game

1. Create its `<Game>-Legal` repository with the same layout as `Button-Islands-Legal` (root `README.md`, `LICENSE`,
   `.gitignore`, `.nojekyll`, `site/` generator, generated pages in the root, `player_guide_<code>.html` for the guide)
   and enable Pages.
2. Add one entry to `GAMES` in `site/games.py` (slug, name, Steam app id, site URL, and `languages` when the game's
   site has fewer than all studio languages), its genre line `game.<slug>` to every language in
   `site/data/i18n/common.json` (all four repositories), and its store text to `site/store_text.py`.
3. Until the store page is public the card shows `assets/games/<slug>/cover.jpg` when one is committed, otherwise a cover with the game name on its accent colour. Once the store page is public, `site/steam.py` downloads the Steam header to `assets/games/<slug>/header.jpg`, which takes over.
4. Optional: give the card its own button colour with `.card.game.<slug> { --game-accent: ...; }` in `site/landing_style.py`.

## Security

See [SECURITY.md](SECURITY.md): no JavaScript, no cookies, no third-party requests, a strict Content-Security-Policy on
every page, HTTPS enforced by Pages, and build-time fetching restricted to Steam's CDN.

A game whose Steam name differs from its `name` in `site/games.py` (Steam still shows an older name) gets no header image: its card shows the name cover until Steam shows the new name.
