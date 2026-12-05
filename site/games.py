"""The studio's games, in the order the home page lists them.

A new game is one entry here. `site` is the game's own site (its `<Game>-Legal`
repository on GitHub Pages); its privacy policy and terms live next to it.

The card's genre line is game.<slug> in site/data/i18n/common.json and its
description the store page's short description (site/data/store_text.json),
both in every language. The Steam button, release date and header image come
from Steam through site/steam.py. Until a game's store page is public, its card
shows "Coming soon to Steam" and assets/games/<slug>/cover.jpg (or, without
one, a cover with its name).
"""

GAMES = [
    {
        "slug": "clicker-ore",
        "name": "Clicker Ore",
        "app_id": 3810540,
        "site": "https://tiny-depth-studio.github.io/Clicker-Ore-Legal/",
        # The languages the game ships; its site has a page for each. Without this key: every studio language.
        "languages": ["en", "tr", "de", "fr", "es", "es_la", "it", "pl", "pt_br", "ru", "uk",
                      "ja", "ko", "zh_hans", "zh_hant", "th", "id", "vi"],
    },
    {
        "slug": "button-islands",
        "name": "Button Islands",
        "app_id": 5526030,
        "site": "https://tiny-depth-studio.github.io/Button-Islands-Legal/",
    },
    {
        "slug": "pixel-glitch",
        "name": "Pixel Glitch",
        "app_id": 5792760,
        "site": "https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/",
    },
]
