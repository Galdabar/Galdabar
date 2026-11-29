"""Animated profile sections and the avatar, in the CV's style. Fonts embedded (see make_header.py).

    python tools/make_svgs.py <fonts dir> <activity.json>

activity.json: {"since": "YYYY-MM-DD", "days": {"YYYY-MM-DD": commits}, "repos": {name: commits}}, counted from the
main repos with `git log --all --since` (worktrees skipped so nothing is counted twice).
"""

import datetime as dt
import json
import math
import sys
from html import escape
from pathlib import Path

from make_header import THEMES, font_face

OUT = Path(__file__).resolve().parents[1] / "assets"
HEAT = {"light": ["#EFEFEC", "#FFD8A8", "#FFA94D", "#F76707", "#C2410C"],
        "dark": ["#21211F", "#4A2C12", "#8A4310", "#E8590C", "#FF9A52"]}


def hold_in(attr: str, start, end, delay: float, dur: float, spline: bool = False) -> str:
    """Animate attr from start to end after `delay`, beginning at t=0 so viewers without SMIL see the base value
    (= end) and viewers with SMIL never see a flash of the end value first."""
    T = delay + dur
    k = f"0;{delay / T:.4f};1"
    sp = ' calcMode="spline" keySplines="0 0 1 1;.2 .8 .2 1"' if spline else ""
    return (f'<animate attributeName="{attr}" values="{start};{start};{end}" keyTimes="{k}" dur="{T:.3f}s" '
            f'fill="freeze"{sp}/>')


def fonts(fdir: Path, display: str, body: str, mono: str, wdth: int = 118, weight: int = 800) -> str:
    out = ""
    if display:
        out += font_face(fdir / "Archivo[wdth,wght].ttf", "AD", {"wght": weight, "wdth": wdth}, display)
    if body:
        out += font_face(fdir / "Geist[wght].ttf", "GB", {"wght": 400}, body)
    if mono:
        out += font_face(fdir / "GeistMono[wght].ttf", "GM", {"wght": 500}, mono)
    return out


def head(w: int, h: int, label: str, faces: str, t: dict, extra_css: str = "") -> list[str]:
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{escape(label)}">',
            f"<style>{faces}"
            f".d{{font-family:'AD';fill:{t['ink']}}}.b{{font-family:'GB';fill:{t['muted']}}}"
            f".m{{font-family:'GM';fill:{t['muted']}}}.k{{font-family:'GM';fill:{t['accent']};letter-spacing:2.4px}}"
            f".i{{font-family:'GM';fill:{t['ink']}}}{extra_css}</style>",
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t["card"]}" stroke="{t["line"]}"/>']


# ---------------------------------------------------------------- plant-to-AI stack
STACK = [  # bottom to top
    ("L0", "Field", "sensors · drives · robots · vision"),
    ("L1", "Control", "S7-1500 · Studio 5000 · safety PLC"),
    ("L2", "SCADA", "Ignition · HMI · historian"),
    ("L3", "Plant data", "OPC UA · MQTT · Kafka · TimescaleDB"),
    ("DMZ", "IEC 62443 boundary", "read-only conduit"),
    ("L4", "AI", "agents · evals · LLMs"),
]
S_KICK = "DATA FLOWS UP · NOTHING FLOWS DOWN"
S_TITLE = ["From the field bus", "to the agent"]
S_BODY = ["Ten years in the bottom layers.", "Now I build the top one, and keep", "the line between them read-only."]
S_BLOCK = "write blocked"


def stack_svg(t: dict, faces: str) -> str:
    W, H = 1200, 440
    p = head(W, H, "Plant layers from field to AI, data flows up, writes are blocked at the DMZ", faces, t)
    p += [f'<text x="56" y="92" class="k" font-size="13">{S_KICK}</text>']
    for i, line in enumerate(S_TITLE):
        p.append(f'<text x="54" y="{142 + i * 44}" class="d" font-size="40" letter-spacing="-0.8">{line}</text>')
    for i, line in enumerate(S_BODY):
        p.append(f'<text x="56" y="{250 + i * 28}" class="b" font-size="19">{line}</text>')
    x0, x1, bh, gap, top = 500, 1148, 46, 12, 46
    ys = {}
    for idx, (lv, name, tools) in enumerate(STACK):
        y = top + (len(STACK) - 1 - idx) * (bh + gap)
        ys[lv] = y
        dmz, ai = lv == "DMZ", lv == "L4"
        fill = t["soft"] if ai else t["card"]
        stroke = t["accent"] if (dmz or ai) else t["line"]
        dash = ' stroke-dasharray="6 4"' if dmz else ""
        p.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{bh}" rx="10" fill="{fill}" stroke="{stroke}"'
                 f' stroke-width="{1.6 if (dmz or ai) else 1.2}"{dash}>'
                 + hold_in("opacity", 0, 1, 0.15 * idx, 0.5) + '</rect>')
        p.append(f'<text x="{x0 + 18}" y="{y + 29}" class="{"k" if (dmz or ai) else "m"}" font-size="12" '
                 f'style="letter-spacing:1px">{lv}</text>')
        p.append(f'<text x="{x0 + 70}" y="{y + 29}" class="i" font-size="14.5" font-weight="500">{escape(name)}</text>')
        p.append(f'<text x="{x1 - 18}" y="{y + 29}" class="m" font-size="13" text-anchor="end">{escape(tools)}</text>')
    # packets flowing up from L0 to L4
    y_bot, y_top = ys["L0"] + bh / 2, ys["L4"] + bh / 2
    for j, px in enumerate((772, 794, 816)):
        p.append(f'<circle cx="0" cy="0" r="5" fill="{t["accent"]}" opacity="0.9">'
                 f'<animateMotion path="M{px} {y_bot} V{y_top}" dur="3.6s" begin="-{j * 1.2:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="3.6s" '
                 f'begin="-{j * 1.2:.1f}s" repeatCount="indefinite"/></circle>')
    # a write coming down from L4 is stopped at the DMZ
    wx, wy0, wy1 = 860, ys["L4"] + bh / 2, ys["DMZ"] + bh / 2
    p.append(f'<g><path d="M{wx} {wy0} V{wy1 - 10}" stroke="{t["muted"]}" stroke-width="2" stroke-dasharray="3 4">'
             f'<animate attributeName="stroke-dashoffset" from="0" to="-14" dur="0.6s" repeatCount="indefinite"/></path>'
             f'<g transform="translate({wx} {wy1})"><path d="M-7 -7 L7 7 M7 -7 L-7 7" stroke="{t["accent"]}" '
             f'stroke-width="3" stroke-linecap="round"><animate attributeName="opacity" values="1;.25;1" dur="1.2s" '
             f'repeatCount="indefinite"/></path></g>'
             f'<text x="{wx + 16}" y="{wy1 + 5}" class="k" font-size="11.5" style="letter-spacing:1px">{S_BLOCK}</text></g>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- activity heatmap
def activity_svg(t: dict, faces: str, act: dict, theme: str, title: str, sub: str) -> str:
    W, H = 1200, 330
    p = head(W, H, title, faces, t)
    p += [f'<text x="56" y="70" class="d" font-size="34" letter-spacing="-0.6">{escape(title)}</text>',
          f'<text x="56" y="102" class="b" font-size="17">{escape(sub)}</text>']
    since = dt.date.fromisoformat(act["since"])
    start = since - dt.timedelta(days=(since.weekday() + 1) % 7)  # back to Sunday
    cell, gap, gx, gy = 13, 3, 56, 150
    colors = HEAT[theme]
    last_month, last_label_col = None, -9
    for n in range((dt.date.today() - start).days + 1):
        d = start + dt.timedelta(days=n)
        col, row = n // 7, n % 7
        x, y = gx + col * (cell + gap), gy + row * (cell + gap)
        if row == 0 and d.month != last_month and d >= since and col - last_label_col >= 3:
            last_month, last_label_col = d.month, col
            p.append(f'<text x="{x}" y="{gy - 10}" class="m" font-size="11">{d.strftime("%b")}</text>')
        if d < since:
            continue
        c = act["days"].get(d.isoformat(), 0)
        lvl = 0 if c == 0 else 1 if c <= 10 else 2 if c <= 40 else 3 if c <= 100 else 4
        p.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{colors[lvl]}">'
                 + hold_in("opacity", 0, 1, 0.2 + col * 0.035, 0.35) + '</rect>')
    # top repos
    repos = sorted(act["repos"].items(), key=lambda kv: -kv[1])[:5]
    bx, bw, by = 950, 190, 150
    top = repos[0][1]
    p.append(f'<text x="{bx}" y="{by - 10}" class="m" font-size="11">TOP REPOS (PRIVATE)</text>')
    for i, (name, n) in enumerate(repos):
        y = by + i * 26
        w = max(6, bw * n / top)
        p.append(f'<text x="{bx}" y="{y + 11}" class="i" font-size="12.5">{escape(name)}</text>')
        p.append(f'<rect x="{bx}" y="{y + 15}" width="{w:.0f}" height="5" rx="2.5" fill="{t["accent"]}">'
                 + hold_in("width", 0, f"{w:.0f}", 0.4 + i * 0.12, 1.1, spline=True) + '</rect>')
        p.append(f'<text x="{bx + bw}" y="{y + 11}" class="m" font-size="11.5" text-anchor="end">{n:,}</text>')
    lx = gx
    p.append(f'<text x="{lx}" y="{gy + 7 * (cell + gap) + 22}" class="m" font-size="11">Less</text>')
    for i, c in enumerate(colors):
        p.append(f'<rect x="{lx + 36 + i * 17}" y="{gy + 7 * (cell + gap) + 12}" width="{cell}" height="{cell}" rx="3" fill="{c}"/>')
    p.append(f'<text x="{lx + 36 + 5 * 17 + 4}" y="{gy + 7 * (cell + gap) + 22}" class="m" font-size="11">More</text>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- count-up numbers
NUMS = [  # (final text, numeric target, prefix fmt, label lines)
    ("10+", 10, "{:.0f}", ["years in", "automation"]),
    ("18k", 18, "{:.0f}k", ["commits in", "the last year"]),
    ("13+", 13, "{:.0f}", ["AI agents", "in production"]),
    ("99.1%", 99.1, "{:.1f}%", ["reviewer agreement", "with my grades"]),
    ("38", 38, "{:.0f}", ["alarms in my", "LangGraph golden set"]),
]


def numbers_svg(t: dict, faces: str) -> str:
    W, H = 1200, 170
    p = head(W, H, " · ".join(f"{n[0]} {' '.join(n[3])}" for n in NUMS), faces, t)
    tw = (W - 2 * 40) / len(NUMS)
    frames, dur = 14, 1.3
    for i, (final, target, fmt, label) in enumerate(NUMS):
        x = 40 + i * tw + 22
        if i:
            p.append(f'<line x1="{40 + i * tw}" y1="34" x2="{40 + i * tw}" y2="{H - 34}" stroke="{t["line"]}"/>')
        begin = 0.2 + i * 0.15
        T = begin + dur + 0.05
        for f in range(frames + 1):
            val = final if f == frames else fmt.format(target * (1 - (1 - f / frames) ** 3))
            t0, t1 = (begin + dur * f / frames) / T, (begin + dur * (f + 1) / frames) / T
            if f == frames:
                anim = (f'<animate attributeName="opacity" values="0;1" keyTimes="0;{t0:.4f}" calcMode="discrete" '
                        f'dur="{T:.3f}s" fill="freeze"/>')
                base, color = "1", f' style="fill:{t["accent"]}"'
            else:
                anim = (f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{t0:.4f};{min(t1, 1):.4f}" '
                        f'calcMode="discrete" dur="{T:.3f}s" fill="freeze"/>')
                base, color = "0", ""
            p.append(f'<text x="{x}" y="88" class="d" font-size="48" letter-spacing="-1" opacity="{base}"{color}>'
                     f'{escape(val)}{anim}</text>')
        for j, line in enumerate(label):
            p.append(f'<text x="{x + 2}" y="{116 + j * 19}" class="b" font-size="15">{escape(line)}</text>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- avatar
def avatar_svg(t: dict, faces: str, bg: str, ink: str, accent: str, ring: str) -> str:
    S, c, r = 1000, 500, 352
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">',
         f"<style>{faces}.d{{font-family:'AD'}}</style>",
         f'<rect width="{S}" height="{S}" fill="{bg}"/>']
    for gx in range(40, S, 40):
        for gy in range(40, S, 40):
            if (gx - c) ** 2 + (gy - c) ** 2 < 470 ** 2:
                p.append(f'<circle cx="{gx}" cy="{gy}" r="2" fill="{ring}" opacity=".6"/>')
    p.append(f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{ring}" stroke-width="6"/>')
    # lit arc, like the loop on the CV
    a0, a1 = math.radians(-90 - 70), math.radians(-90 + 25)
    p.append(f'<path d="M{c + r * math.cos(a0):.1f} {c + r * math.sin(a0):.1f} A{r} {r} 0 0 1 '
             f'{c + r * math.cos(a1):.1f} {c + r * math.sin(a1):.1f}" fill="none" stroke="{accent}" stroke-width="12" '
             f'stroke-linecap="round"/>')
    for i in range(6):
        a = -math.pi / 2 + i * math.pi / 3
        x, y = c + r * math.cos(a), c + r * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="{bg}" stroke="{accent}" stroke-width="9"/>')
    a = -math.pi / 2 + 3.5 * math.pi / 3
    gx, gy = c + r * math.cos(a), c + r * math.sin(a)
    p.append(f'<rect x="{gx - 22:.1f}" y="{gy - 22:.1f}" width="44" height="44" rx="8" fill="{accent}" '
             f'transform="rotate(45 {gx:.1f} {gy:.1f})"/>')
    p.append(f'<text x="{c - 10}" y="{c + 84}" class="d" font-size="236" letter-spacing="-10" text-anchor="middle" '
             f'fill="{ink}">MS<tspan fill="{accent}">.</tspan></text>')
    p.append("</svg>")
    return "".join(p)


def main() -> None:
    fdir, act = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text())
    total = sum(act["repos"].values())
    active = sum(1 for v in act["days"].values() if v)
    title = f"{total:,} commits in the last 365 days"
    sub = (f"{len(act['repos'])} private repos · {active} active days · most of the code written by a fleet of "
           "Claude Code agents that I run and review")
    mono = (S_KICK + S_BLOCK + "".join(s[0] + s[1] + s[2] for s in STACK)
            + "JanFebMarAprMayJunJulAugSepOctNovDecLessMoreTOP REPOS (PRIVATE)0123456789,"
            + "".join(act["repos"]))
    body = "".join(S_BODY) + sub + "".join(" ".join(n[3]) for n in NUMS)
    display = "".join(S_TITLE) + title + "0123456789.%+k"
    faces = fonts(fdir, display, body, mono)
    for theme, t in THEMES.items():
        (OUT / f"stack-{theme}.svg").write_text(stack_svg(t, faces))
        (OUT / f"activity-{theme}.svg").write_text(activity_svg(t, faces, act, theme, title, sub))
        (OUT / f"numbers-{theme}.svg").write_text(numbers_svg(t, faces))
    av_faces = fonts(fdir, "MS.", "", "", wdth=125, weight=900)
    (OUT / "avatar-dark.svg").write_text(avatar_svg(THEMES["dark"], av_faces, "#0F0F0E", "#F3F1EC", "#FF8A3D", "#2A2825"))
    (OUT / "avatar-light.svg").write_text(avatar_svg(THEMES["light"], av_faces, "#FFFFFF", "#151515", "#D9480F", "#E7E3DC"))
    for f in sorted(OUT.glob("*.svg")):
        print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
