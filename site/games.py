"""The studio's games, in the order the home page lists them.

A new game is one entry here. `site` is the game's own site (its `<Game>-Legal`
repository on GitHub Pages); its privacy policy and terms live next to it.

`genre` and `description` are written by hand for the card. Everything else on
the card (Steam button, release date, header image) comes from Steam through
site/steam.py. Until a game's store page is public, its card shows
"Coming soon to Steam" and a cover with its name instead of art (no image of an
unreleased game is committed).
"""

GAMES = [
    {
        "slug": "clicker-ore",
        "name": "Clicker Ore",
        "app_id": 3810540,
        "site": "https://tiny-depth-studio.github.io/Clicker-Ore-Legal/",
        "genre": "Idle mining & clicker",
        "description": "Grab your pickaxe, descend into the depths, and become the master of wealth. "
                       "Your mine keeps working even while you're away.",
    },
    {
        "slug": "button-islands",
        "name": "Button Islands",
        "app_id": 5526030,
        "site": "https://tiny-depth-studio.github.io/Button-Islands-Legal/",
        "genre": "Shape-fitting 3D clicker",
        "description": "Buy block-shaped buttons, fit them onto a floating board and click them for cash. "
                       "Harder shapes pay bigger multipliers.",
    },
    {
        "slug": "pixel-glitch",
        "name": "Pixel Glitch",
        "app_id": 5792760,
        "site": "https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/",
        "genre": "Incremental pixel destruction",
        "description": "Fire exploit packets at a perfect pixel city and watch it dissolve into code. "
                       "Agent programs fight back; break each guardian and go 100 layers deep.",
    },
]
