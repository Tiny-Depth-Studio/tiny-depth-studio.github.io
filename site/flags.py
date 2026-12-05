"""Draw the studio's language flags: assets/flags/<code>.svg, one per language code in site/data/i18n/common.json.

Every Tiny Depth Studio site shows these in its language menu and language tiles. They are served once, from the
studio root (https://tiny-depth-studio.github.io/assets/flags/), so the game sites (project pages on the same origin)
load them under their own img-src 'self'.

Simplified 3:2 drawings (viewBox 30 x 20), written here so the art is the studio's own: no third-party flag assets.
A language spoken in several countries uses one flag: English GB, Latin American Spanish Mexico, Traditional Chinese
Taiwan, Arabic the United Arab Emirates.

Run:  python site/flags.py
"""

import io
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "flags")
W, H = 30, 20


def rect(x, y, w, h, fill):
    return '<rect x="{0:g}" y="{1:g}" width="{2:g}" height="{3:g}" fill="{4}"/>'.format(x, y, w, h, fill)


def hstripes(*colors):
    step = H / len(colors)
    return "".join(rect(0, i * step, W, step + 0.01, c) for i, c in enumerate(colors))


def vstripes(*colors):
    step = W / len(colors)
    return "".join(rect(i * step, 0, step + 0.01, H, c) for i, c in enumerate(colors))


def bands(colors_and_weights, width=W, height=H, x=0):
    total = sum(weight for _, weight in colors_and_weights)
    parts, y = [], 0.0
    for color, weight in colors_and_weights:
        size = height * weight / total
        parts.append(rect(x, y, width, size + 0.01, color))
        y += size
    return "".join(parts)


def nordic(background, cross, cross_width, inner=None, inner_width=0, cx=10.5, cy=10):
    parts = [rect(0, 0, W, H, background),
             rect(cx - cross_width / 2, 0, cross_width, H, cross), rect(0, cy - cross_width / 2, W, cross_width, cross)]
    if inner:
        parts += [rect(cx - inner_width / 2, 0, inner_width, H, inner), rect(0, cy - inner_width / 2, W, inner_width, inner)]
    return "".join(parts)


def star(cx, cy, outer, fill, points=5, inner=None, angle=-90):
    inner = inner if inner is not None else outer * 0.382
    coords = []
    for i in range(points * 2):
        radius = outer if i % 2 == 0 else inner
        theta = math.radians(angle + i * 180.0 / points)
        coords.append("{0:.3f},{1:.3f}".format(cx + radius * math.cos(theta), cy + radius * math.sin(theta)))
    return '<polygon points="{0}" fill="{1}"/>'.format(" ".join(coords), fill)


def circle(cx, cy, r, fill, extra=""):
    return '<circle cx="{0:g}" cy="{1:g}" r="{2:g}" fill="{3}"{4}/>'.format(cx, cy, r, fill, extra)


def union_jack():
    blue, red, white = "#012169", "#C8102E", "#FFFFFF"
    return "".join([
        rect(0, 0, W, H, blue),
        '<path d="M0,0 L30,20 M30,0 L0,20" stroke="{0}" stroke-width="4"/>'.format(white),
        '<path d="M0,0 L30,20 M30,0 L0,20" stroke="{0}" stroke-width="1.4"/>'.format(red),
        rect(12, 0, 6, H, white), rect(0, 7, W, 6, white),
        rect(13.3, 0, 3.4, H, red), rect(0, 8.3, W, 3.4, red),
    ])


def turkey():
    red = "#E30A17"
    return rect(0, 0, W, H, red) + circle(11, 10, 5, "#FFFFFF") + circle(12.25, 10, 4, red) + \
        star(17.1, 10, 2.5, "#FFFFFF", angle=180)


def mexico():
    return vstripes("#006847", "#FFFFFF", "#CE1126") + \
        circle(15, 10, 2.6, "none", ' stroke="#8C5A2B" stroke-width="0.9"') + circle(15, 10, 1.1, "#6B8E23")


def portugal():
    return rect(0, 0, 12, H, "#046A38") + rect(12, 0, 18, H, "#DA291C") + \
        circle(12, 10, 3.6, "none", ' stroke="#FFE900" stroke-width="1.2"') + \
        '<path d="M10.2,7.6 h3.6 v3.4 a1.8,1.8 0 0 1 -3.6,0 z" fill="#FFFFFF" stroke="#DA291C" stroke-width="0.6"/>'


def brazil():
    return rect(0, 0, W, H, "#009C3B") + \
        '<polygon points="3,10 15,2.2 27,10 15,17.8" fill="#FFDF00"/>' + circle(15, 10, 4.7, "#002776") + \
        '<path d="M10.5,9.2 Q15,7.6 19.6,11.2" fill="none" stroke="#FFFFFF" stroke-width="0.8"/>'


def czechia():
    return hstripes("#FFFFFF", "#D7141A") + '<polygon points="0,0 15,10 0,20" fill="#11457E"/>'


def greece():
    blue, white = "#0D5EAF", "#FFFFFF"
    step = H / 9
    parts = [rect(0, i * step, W, step + 0.01, blue if i % 2 == 0 else white) for i in range(9)]
    side = step * 5
    parts += [rect(0, 0, side, side, blue), rect(side * 0.4, 0, side * 0.2, side, white),
              rect(0, side * 0.4, side, side * 0.2, white)]
    return "".join(parts)


def china():
    red, yellow = "#EE1C25", "#FFFF00"
    parts = [rect(0, 0, W, H, red), star(5, 5, 3, yellow)]
    for x, y in [(10, 2), (12, 4), (12, 7), (10, 9)]:
        parts.append(star(x, y, 1, yellow, angle=math.degrees(math.atan2(5 - y, 5 - x))))
    return "".join(parts)


def taiwan():
    blue, white = "#000095", "#FFFFFF"
    return rect(0, 0, W, H, "#FE0000") + rect(0, 0, 15, 10, blue) + \
        star(7.5, 5, 3.75, white, points=12, inner=2.15) + circle(7.5, 5, 2.05, blue) + circle(7.5, 5, 1.75, white)


def japan():
    return rect(0, 0, W, H, "#FFFFFF") + circle(15, 10, 6, "#BC002D")


def korea():
    red, blue, black = "#CD2E3A", "#0047A0", "#000000"
    taeguk = ('<g transform="rotate(33.69 15 10)">'
              '<path d="M10,10 A5,5 0 0 1 20,10 Z" fill="{0}"/><path d="M10,10 A5,5 0 0 0 20,10 Z" fill="{1}"/>'
              '{2}{3}</g>').format(red, blue, circle(12.5, 10, 2.5, red), circle(17.5, 10, 2.5, blue))
    bars = []
    for angle in (33.69, 146.31, 213.69, 326.31):
        group = "".join(rect(15 + 7.2 + i * 1.05, 10 - 2, 0.65, 4, black) for i in range(3))
        bars.append('<g transform="rotate({0} 15 10)">{1}</g>'.format(angle, group))
    return rect(0, 0, W, H, "#FFFFFF") + taeguk + "".join(bars)


def thailand():
    red, white, blue = "#A51931", "#F4F5F8", "#2D2A4A"
    return bands([(red, 1), (white, 1), (blue, 2), (white, 1), (red, 1)])


def vietnam():
    return rect(0, 0, W, H, "#DA251D") + star(15, 10.6, 6, "#FFFF00")


def malaysia():
    red, white, blue, yellow = "#CC0001", "#FFFFFF", "#010066", "#FFCC00"
    step = H / 14
    parts = [rect(0, i * step, W, step + 0.01, red if i % 2 == 0 else white) for i in range(14)]
    parts += [rect(0, 0, 15, step * 8, blue), circle(5.6, 5.7, 3.6, yellow), circle(6.7, 5.7, 3.0, blue),
              star(11, 5.7, 2.6, yellow, points=14, inner=1.1)]
    return "".join(parts)


def emirates():
    return rect(0, 0, 7.5, H, "#EF3340") + bands([("#009739", 1), ("#FFFFFF", 1), ("#000000", 1)], width=22.5, x=7.5)


def spain():
    return bands([("#AA151B", 1), ("#F1BF00", 2), ("#AA151B", 1)])


FLAGS = {
    "en": union_jack,
    "tr": turkey,
    "fr": lambda: vstripes("#002395", "#FFFFFF", "#ED2939"),
    "it": lambda: vstripes("#009246", "#FFFFFF", "#CE2B37"),
    "de": lambda: hstripes("#000000", "#DD0000", "#FFCE00"),
    "es": spain,
    "es_la": mexico,
    "pt": portugal,
    "pt_br": brazil,
    "nl": lambda: hstripes("#AE1C28", "#FFFFFF", "#21468B"),
    "da": lambda: nordic("#C8102E", "#FFFFFF", 3),
    "no": lambda: nordic("#BA0C2F", "#FFFFFF", 4, "#00205B", 2),
    "sv": lambda: nordic("#006AA7", "#FECC00", 3),
    "fi": lambda: nordic("#FFFFFF", "#002F6C", 4),
    "pl": lambda: hstripes("#FFFFFF", "#DC143C"),
    "cs": czechia,
    "hu": lambda: hstripes("#CD2A3E", "#FFFFFF", "#436F4D"),
    "ro": lambda: vstripes("#002B7F", "#FCD116", "#CE1126"),
    "bg": lambda: hstripes("#FFFFFF", "#00966E", "#D62612"),
    "el": greece,
    "ru": lambda: hstripes("#FFFFFF", "#0039A6", "#D52B1E"),
    "uk": lambda: hstripes("#0057B7", "#FFD700"),
    "zh_hans": china,
    "zh_hant": taiwan,
    "ja": japan,
    "ko": korea,
    "th": thailand,
    "vi": vietnam,
    "id": lambda: hstripes("#FF0000", "#FFFFFF"),
    "ms": malaysia,
    "ar": emirates,
}


def main():
    common = json.load(io.open(os.path.join(HERE, "data", "i18n", "common.json"), encoding="utf-8"))
    codes = [entry["code"] for entry in common["languages"]]
    missing = [code for code in codes if code not in FLAGS]
    if missing:
        raise SystemExit("no flag drawn for: " + ", ".join(missing))
    os.makedirs(OUT, exist_ok=True)
    for code in codes:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {0} {1}" width="{0}" height="{1}">'
               '<clipPath id="c"><rect width="{0}" height="{1}" rx="2"/></clipPath>'
               '<g clip-path="url(#c)">{2}</g></svg>\n').format(W, H, FLAGS[code]())
        io.open(os.path.join(OUT, code + ".svg"), "w", encoding="utf-8", newline="\n").write(svg)
    stale = [name for name in os.listdir(OUT) if name.endswith(".svg") and name[:-4] not in codes]
    for name in stale:
        os.remove(os.path.join(OUT, name))
    print("assets/flags: {0} flags".format(len(codes)))


if __name__ == "__main__":
    main()
