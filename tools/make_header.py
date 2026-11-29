"""Builds assets/header-light.svg and assets/header-dark.svg in the style of the CV page.

Fonts (OFL, from github.com/google/fonts) are instanced, subset to the glyphs used and embedded as woff2,
so GitHub renders the header with the real typefaces.

    python tools/make_header.py <dir with Archivo[wdth,wght].ttf, Geist[wght].ttf, GeistMono[wght].ttf>
"""

import base64
import io
import math
import sys
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

OUT = Path(__file__).resolve().parents[1] / "assets"

KICK = "AUTOMATION ENGINEER BY TRADE · COMPUTER GEEK BY HEART"
NAME = "Marek Sroka"
LINES = ["10+ years of PLCs, robots and vision in live plants.",
         "Now I build AI agents, and the evals that keep them honest."]
CHIPS = ["Industry OT/IT & AI", "AI engineering"]
LOOP = ["Sense", "Think", "Act", "Check", "Ship", "Learn"]
CENTER = ["AGENT", "LOOP"]
GATE = "human ok"

THEMES = {
    "light": {"bg": "#FFFFFF", "card": "#FFFFFF", "line": "#E7E3DC", "ink": "#151515", "muted": "#6B6964",
              "accent": "#D9480F", "soft": "#FBEEE7", "node": "#FFFFFF"},
    "dark": {"bg": "#0F0F0E", "card": "#151514", "line": "#2A2825", "ink": "#F3F1EC", "muted": "#A7A29A",
             "accent": "#FF8A3D", "soft": "#2A1A10", "node": "#151514"},
}


def font_face(path: Path, family: str, axes: dict, text: str) -> str:
    f = TTFont(path)
    f = instancer.instantiateVariableFont(f, axes)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga"]
    sub = subset.Subsetter(opts)
    sub.populate(text=text)
    sub.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def svg(t: dict, faces: str) -> str:
    W, H = 1200, 380
    cx, cy, r = 990, 190, 112
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
             f'aria-label="{NAME}: {KICK.lower()}">',
             f"<style>{faces}"
             f".d{{font-family:'AD';font-size:86px;fill:{t['ink']};letter-spacing:-1.5px}}"
             f".k{{font-family:'GM';font-size:14px;letter-spacing:2.6px;fill:{t['accent']}}}"
             f".b{{font-family:'GB';font-size:22px;fill:{t['muted']}}}"
             f".c{{font-family:'GM';font-size:14px;fill:{t['ink']}}}"
             f".n{{font-family:'GM';font-size:13px;fill:{t['ink']}}}"
             f".m{{font-family:'GM';font-size:11px;letter-spacing:2px;fill:{t['muted']}}}</style>",
             f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{t["card"]}" stroke="{t["line"]}"/>']
    # faint dot grid on the right, like the skill map
    for gx in range(760, W - 20, 28):
        for gy in range(28, H - 20, 28):
            parts.append(f'<circle cx="{gx}" cy="{gy}" r="1.1" fill="{t["line"]}"/>')
    # text block
    parts += [
        f'<text x="64" y="92" class="k">{KICK}</text>',
        f'<text x="60" y="178" class="d">{NAME}</text>',
        f'<rect x="64" y="196" width="150" height="4" rx="2" fill="{t["accent"]}">'
        f'<animate attributeName="width" values="0;0;150" keyTimes="0;.143;1" dur="1.4s" fill="freeze" '
        f'calcMode="spline" keySplines="0 0 1 1;.2 .8 .2 1"/></rect>',
        f'<text x="64" y="244" class="b">{LINES[0]}</text>',
        f'<text x="64" y="276" class="b">{LINES[1]}</text>',
    ]
    x = 64
    for i, chip in enumerate(CHIPS):
        w = len(chip) * 8.6 + 34
        fill = t["accent"] if i == 0 else "none"
        ink = "#FFFFFF" if i == 0 else t["ink"]
        stroke = t["accent"] if i == 0 else t["line"]
        parts.append(f'<rect x="{x}" y="304" width="{w:.0f}" height="34" rx="17" fill="{fill}" stroke="{stroke}"/>'
                     f'<text x="{x + 17}" y="326" class="c" style="fill:{ink}">{escape(chip)}</text>')
        x += w + 10
    # agent loop
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
    path = f"M{cx} {cy - r} a{r} {r} 0 1 1 -0.01 0"
    parts.append(f'<path id="lp" d="{path}" fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-linecap="round" '
                 f'stroke-dasharray="70 {2 * math.pi * r:.0f}"><animate attributeName="stroke-dashoffset" from="0" '
                 f'to="-{2 * math.pi * r:.0f}" dur="7s" repeatCount="indefinite"/></path>')
    for i, name in enumerate(LOOP):
        a = -math.pi / 2 + i * 2 * math.pi / len(LOOP)
        nx, ny = cx + r * math.cos(a), cy + r * math.sin(a)
        lx, ly = cx + (r + 30) * math.cos(a), cy + (r + 30) * math.sin(a)
        anchor = "middle" if abs(math.cos(a)) < 0.2 else ("start" if math.cos(a) > 0 else "end")
        if anchor != "middle":
            lx += -6 if anchor == "end" else 6
        parts.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="8" fill="{t["node"]}" stroke="{t["accent"]}" stroke-width="2">'
                     f'<animate attributeName="r" values="8;10;8" dur="7s" begin="{i * 7 / len(LOOP):.2f}s" '
                     f'repeatCount="indefinite"/></circle>')
        parts.append(f'<text x="{lx:.1f}" y="{ly + 4.5:.1f}" class="n" text-anchor="{anchor}">{name}</text>')
    # human approval gate between Check and Ship
    a = -math.pi / 2 + 3.5 * 2 * math.pi / len(LOOP)
    gx, gy = cx + r * math.cos(a), cy + r * math.sin(a)
    parts.append(f'<rect x="{gx - 7:.1f}" y="{gy - 7:.1f}" width="14" height="14" rx="3" fill="{t["accent"]}" '
                 f'transform="rotate(45 {gx:.1f} {gy:.1f})"/>')
    ix, iy = cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a)
    parts.append(f'<text x="{ix:.1f}" y="{iy + 4:.1f}" class="m" text-anchor="middle" style="letter-spacing:.5px">{GATE}</text>')
    parts.append(f'<text x="{cx}" y="{cy - 4}" class="m" text-anchor="middle">{CENTER[0]}</text>'
                 f'<text x="{cx}" y="{cy + 14}" class="m" text-anchor="middle">{CENTER[1]}</text>')
    parts.append("</svg>")
    return "".join(parts)


def main() -> None:
    fdir = Path(sys.argv[1])
    mono_text = KICK + "".join(CHIPS) + "".join(LOOP) + "".join(CENTER) + GATE + " "
    faces = (font_face(fdir / "Archivo[wdth,wght].ttf", "AD", {"wght": 800, "wdth": 118}, NAME)
             + font_face(fdir / "Geist[wght].ttf", "GB", {"wght": 400}, "".join(LINES))
             + font_face(fdir / "GeistMono[wght].ttf", "GM", {"wght": 500}, mono_text))
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(svg(t, faces))
        print(name, len(svg(t, faces)) // 1024, "KB")


if __name__ == "__main__":
    main()
