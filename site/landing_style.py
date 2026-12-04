"""Stylesheet of the studio home page, written to assets/site.css by build_site.py.

The studio's shared base (base_style.py, the same file on every Tiny Depth Studio site) plus the studio theme:
near-black and neutral greys, so each game card can carry its own game's accent colour.
"""

from base_style import BASE_CSS

THEME = """
  :root {
    --bg: #0b0b0c;
    --bg-soft: #131315;
    --card: rgba(255, 255, 255, 0.04);
    --card-hover: rgba(255, 255, 255, 0.075);
    --text: #ececee;
    --text-dim: #a4a4ab;
    --text-faint: #6f6f76;
    --line: rgba(255, 255, 255, 0.10);
    --line-strong: rgba(255, 255, 255, 0.22);
    --accent: #e4e4e8;
    --accent-strong: #ffffff;
    --on-accent: #111113;
    --link: var(--text);
    --link-hover: #ffffff;
    color-scheme: dark;
  }

  body {
    background:
      radial-gradient(1200px 700px at 50% -10%, rgba(255, 255, 255, 0.07), transparent 60%),
      var(--bg);
  }
  .kicker { color: var(--text-faint); }

  .hero-logo {
    width: min(220px, 52vw);
    margin: 0 auto 1.8rem;
    filter: drop-shadow(0 24px 60px rgba(0, 0, 0, 0.6));
  }

  .card.game { padding: 0; gap: 0; overflow: hidden; }
  .card.game img { width: 100%; aspect-ratio: 460 / 215; object-fit: cover; }
  .card.game .cover {
    display: flex;
    align-items: center;
    justify-content: center;
    aspect-ratio: 460 / 215;
    background: radial-gradient(70% 90% at 50% 0%, var(--game-accent, var(--line-strong)), transparent 75%), var(--card);
    color: var(--text);
    font-family: var(--font-display);
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: 0.02em;
  }
  .card.game .body { display: flex; flex-direction: column; gap: 0.6rem; padding: 1.1rem 1.2rem 1.3rem; flex: 1; }
  .card.game h3 { font-size: 1.25rem; }
  .card.game .actions { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: auto; padding-top: 0.4rem; }
  .card.game .btn:not(.ghost):not(.soon) { background: var(--game-accent, var(--accent)); color: #1a1208; }
  .card.game .btn:not(.ghost):not(.soon):hover { filter: brightness(1.08); }
  .card.game .legal { display: flex; flex-wrap: wrap; gap: 0.25rem 1rem; font-size: 0.8rem; }
  .card.game .legal a { color: var(--text-faint); }
  .card.game .legal a:hover { color: var(--text-dim); }
  .card.game.soon {
    align-items: center;
    justify-content: center;
    min-height: 16rem;
    padding: 1.5rem;
    border-style: dashed;
    color: var(--text-faint);
    text-align: center;
  }
  .card.game.soon:hover { transform: none; background: var(--card); }
  .card.game.clicker-ore { --game-accent: #f0b45c; }
  .card.game.button-islands { --game-accent: #ffc63a; }
  .card.game.pixel-glitch { --game-accent: #3dff7a; }

  @media (max-width: 560px) {
    .topbar-brand span { display: none; }
  }
"""

CSS = BASE_CSS + THEME
