#!/usr/bin/env python3
"""Build the animated profile pictures in assets/ (light and dark).

Standard library only. Run from the repo root:  python3 scripts/build_profile.py
Each picture is one self-contained SVG: CSS animation only, no script, and a
still pose when the reader asks for reduced motion.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W = 720
FONT = '-apple-system,BlinkMacSystemFont,"SF Pro Text","Inter","Helvetica Neue",system-ui,sans-serif'
SETTLE = "cubic-bezier(.22,1,.36,1)"

THEMES = {
    "light": dict(card="#f5f5f7", ink="#1d1d1f", ink2="#5f5f64", hair="#d2d2d7",
                  accent="#c2410c", atext="#a83a0b", node="#ffffff"),
    "dark": dict(card="#161b22", ink="#f0f6fc", ink2="#a3adb8", hair="#3d444d",
                 accent="#f26a32", atext="#f58a5c", node="#0d1117"),
}

REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}%s}"


def svg(h, t, css, body, title):
    base = (
        f"text{{font-family:{FONT};fill:{t['ink']}}}"
        f".s{{fill:{t['ink2']}}}.a{{fill:{t['atext']}}}.b{{font-weight:600;letter-spacing:-.02em}}"
        f"@keyframes rise{{from{{opacity:0;transform:translateY(18px)}}}}"
        f".r{{animation:rise 520ms {SETTLE} both}}.r2{{animation-delay:70ms}}.r3{{animation-delay:140ms}}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img">'
        f"<title>{title}</title><style>{base}{css}</style>"
        f'<rect width="{W}" height="{h}" rx="22" fill="{t["card"]}"/>{body}</svg>\n'
    )


def lines(x, y, rows, size, cls="", step=None, anchor="start"):
    step = step or round(size * 1.3)
    return "".join(
        f'<text x="{x}" y="{y + i * step}" font-size="{size}" class="{cls}" text-anchor="{anchor}">{r}</text>'
        for i, r in enumerate(rows)
    )


# ---------------------------------------------------------------- hero: the loop
def hero(t):
    path = "M8 250H640A50 50 0 0 1 640 350H95A50 50 0 0 1 95 250"
    stations = [150, 300, 450, 600]
    labels = [("shrink what", "goes in"), ("don't call", "twice"),
              ("run it the same", "way twice"), ("keep what", "happened")]
    cut = [9.5, 19.6, 29.6]                       # where a token is saved, in % of the path
    css = (
        f".d{{offset-path:path('{path}');offset-rotate:0deg;fill:{t['accent']};"
        f"animation:go 16s linear infinite,k0 16s linear infinite}}"
        "@keyframes go{from{offset-distance:0%}to{offset-distance:100%}}"
        "@keyframes k0{0%{opacity:0}2%,95%{opacity:1}100%{opacity:0}}"
        + "".join(
            f"@keyframes k{i + 1}{{0%{{opacity:0}}2%,{c}%{{opacity:1}}{c + 3}%,100%{{opacity:0}}}}"
            f".k{i + 1}{{animation-name:go,k{i + 1}}}"
            for i, c in enumerate(cut)
        )
        + REDUCE % ""
    )
    order = [1, 2, 1, 3, 1, 0, 2, 1, 3, 1, 2, 0] * 4   # per 12: 5 saved at stage 1, 3 at 2, 2 at 3, 2 kept
    end = {1: cut[0], 2: cut[1], 3: cut[2], 0: 95}       # still pose: each token sits before its exit
    seen = {0: 0, 1: 0, 2: 0, 3: 0}
    dots = ""
    for i, k in enumerate(order):
        seen[k] += 1
        pos = round(end[k] * seen[k] / (order.count(k) + 1), 1)
        d = round(i * 16 / len(order), 2)
        dots += (f'<circle r="5.5" class="d k{k}" style="offset-distance:{pos}%;'
                 f'animation-delay:-{d}s,-{d}s"/>')
    body = (
        '<g class="r">' + lines(36, 84, ["Karthick Raja M"], 44, "b") + "</g>"
        '<g class="r r2">' + lines(36, 122, ["Applied LLM research, built for production."], 22, "s") + "</g>"
        f'<path d="{path}" fill="none" stroke="{t["hair"]}" stroke-width="3" stroke-linecap="round"/>'
    )
    for x, (a, b) in zip(stations, labels):
        body += lines(x, 190, [a, b], 19, "b", 24, "middle")
        body += f'<circle cx="{x}" cy="250" r="10" fill="{t["node"]}" stroke="{t["ink"]}" stroke-width="3"/>'
    body += dots
    body += lines(367, 292, ["An agent loop leaks tokens at every stage.",
                             "Each package makes one stage cheap, or visible."], 17, "s", 24, "middle")
    body += lines(367, 390, ["the next task starts warmer"], 19, "a b", anchor="middle")
    return svg(420, t, css, body,
               "Tokens enter an agent loop of four stages and get fewer at each one; what is kept feeds the next task.")


# ---------------------------------------------------------------- the four stage strips
def strip(t, title, text, pkgs, caption, css, art, alt):
    body = (
        lines(36, 62, [title], 26, "b")
        + lines(36, 98, text, 18, "s", 25)
        + art
        + lines(525, 188, [caption], 15, "s", anchor="middle")
        + f'<line x1="36" x2="684" y1="210" y2="210" stroke="{t["hair"]}"/>'
        + lines(36, 240, [pkgs], 17, "a b")
    )
    return svg(264, t, css, body, alt)


def shrink(t):
    n, keep = 20, [1, 4, 8, 11, 15, 18]
    css = (
        f".t{{fill:{t['ink2']}}}.kp{{fill:{t['accent']}}}"
        f".t{{animation:drop 8s {SETTLE} infinite}}.kp{{animation:pack 8s {SETTLE} infinite}}"
        "@keyframes drop{0%,18%{opacity:1}30%,88%{opacity:0}100%{opacity:1}}"
        "@keyframes pack{0%,30%{transform:translateX(0)}46%,88%{transform:translateX(var(--dx))}100%{transform:translateX(0)}}"
        + REDUCE % ".t{opacity:.18}"
    )
    art = ""
    for i in range(n):
        x = 366 + i * 16
        if i in keep:
            dx = 366 + keep.index(i) * 16 - x
            art += f'<rect x="{x}" y="70" width="10" height="64" rx="3" class="kp" style="--dx:{dx}px"/>'
        else:
            art += f'<rect x="{x}" y="70" width="10" height="64" rx="3" class="t"/>'
    return strip(t, "Shrink what goes in",
                 ["Route only the relevant", "knowledge, compress the", "payload, spec before generating."],
                 "context-rainbow · distill-json · rubricon",
                 "60 to 85% fewer tokens in the payload", css, art,
                 "A row of twenty token bars shrinks to six.")


def cache(t):
    css = (
        f".q{{fill:{t['accent']};opacity:0}}.hit{{opacity:0}}"
        f".qa{{animation:qa 8s {SETTLE} infinite}}.qb{{animation:qb 8s {SETTLE} infinite}}"
        ".hit{animation:hit 8s linear infinite}"
        "@keyframes qa{0%{opacity:0;transform:translateX(0)}3%{opacity:1}22%,27%{transform:translateX(290px)}"
        "45%{opacity:1;transform:translateX(0)}48%,100%{opacity:0;transform:translateX(0)}}"
        "@keyframes qb{0%,52%{opacity:0;transform:translateX(0)}55%{opacity:1}66%,71%{transform:translateX(145px)}"
        "82%{opacity:1;transform:translateX(0)}85%,100%{opacity:0;transform:translateX(0)}}"
        "@keyframes hit{0%,65%{opacity:0}68%,82%{opacity:1}88%,100%{opacity:0}}"
        + REDUCE % ".qb{opacity:1;transform:translateX(145px)}.hit{opacity:1}"
    )
    art = f'<line x1="380" x2="670" y1="100" y2="100" stroke="{t["hair"]}" stroke-width="3"/>'
    for x, name in ((380, "agent"), (525, "cache"), (670, "model")):
        art += f'<circle cx="{x}" cy="100" r="12" fill="{t["node"]}" stroke="{t["ink"]}" stroke-width="3"/>'
        art += lines(x, 146, [name], 15, "s", anchor="middle")
    art += f'<circle cx="525" cy="100" r="19" fill="none" stroke="{t["accent"]}" stroke-width="3" class="hit"/>'
    art += f'<text x="525" y="66" font-size="16" class="a b hit" text-anchor="middle">hit</text>'
    art += '<circle cx="380" cy="100" r="6" class="q qa"/><circle cx="380" cy="100" r="6" class="q qb"/>'
    return strip(t, "Don't call twice", ["Cache by meaning,", "not by string."],
                 "semantic-llm-cache", "20 to 40% of calls never leave", css, art,
                 "The first request travels to the model; the second, similar one is answered by the cache.")


def replay(t):
    path = "M380 138L440 68L510 120L580 58L662 100"
    css = (
        f".tr{{fill:none;stroke:{t['accent']};stroke-width:3;stroke-linecap:round;stroke-linejoin:round;"
        "stroke-dasharray:1;stroke-dashoffset:1;animation:draw 8s linear infinite}"
        f".rn{{offset-path:path('{path}');offset-rotate:0deg;opacity:0}}"
        f".r1{{fill:{t['accent']};animation:r1 8s linear infinite}}.r2x{{fill:{t['ink']};animation:r2 8s linear infinite}}"
        ".rc{opacity:0;animation:rc 8s linear infinite}"
        "@keyframes draw{0%{stroke-dashoffset:1;opacity:1}38%,90%{stroke-dashoffset:0;opacity:1}96%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1;opacity:0}}"
        "@keyframes r1{0%{offset-distance:0%;opacity:1}38%{offset-distance:100%;opacity:1}41%,100%{offset-distance:100%;opacity:0}}"
        "@keyframes r2{0%,50%{offset-distance:0%;opacity:0}52%{offset-distance:0%;opacity:1}84%{offset-distance:100%;opacity:1}87%,100%{offset-distance:100%;opacity:0}}"
        "@keyframes rc{0%,40%{opacity:0}45%,90%{opacity:1}96%,100%{opacity:0}}"
        + REDUCE % ".tr{stroke-dashoffset:0}.rc{opacity:1}"
    )
    art = (
        f'<path d="{path}" fill="none" stroke="{t["hair"]}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
        f'<path d="{path}" pathLength="1" class="tr"/>'
        f'<g class="rc"><rect x="668" y="78" width="26" height="32" rx="5" fill="{t["node"]}" stroke="{t["ink"]}" stroke-width="2.5"/>'
        f'<path d="M674 95l5 5 9-11" fill="none" stroke="{t["accent"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
        '<circle r="6.5" class="rn r1"/><circle r="6.5" class="rn r2x"/>'
    )
    return strip(t, "Run it the same way twice",
                 ["Deterministic runs, replayable", "receipts, node to node", "across chains."],
                 "auto-any · langgraph-crosschain", "the second run follows the first exactly", css, art,
                 "A run draws a path and leaves a receipt; the second run follows the same path.")


def keep(t):
    start = [(366, 52), (398, 76), (446, 100), (486, 124)]
    end = [(372, 88), (500, 52), (500, 124), (618, 88)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    css = (
        f".sp{{animation:mv 8s {SETTLE} infinite}}.ed{{stroke:{t['ink2']};stroke-width:2.5;opacity:0;animation:ed 8s linear infinite}}"
        "@keyframes mv{0%,24%{transform:translate(0,0)}44%,88%{transform:translate(var(--dx),var(--dy))}100%{transform:translate(0,0)}}"
        "@keyframes ed{0%,44%{opacity:0}54%,84%{opacity:1}88%,100%{opacity:0}}"
        + REDUCE % ".sp{transform:translate(var(--dx),var(--dy))}.ed{opacity:1}"
    )
    art = ""
    for a, b in edges:
        (x1, y1), (x2, y2) = end[a], end[b]
        art += f'<line x1="{x1 + 72}" y1="{y1 + 10}" x2="{x2}" y2="{y2 + 10}" class="ed"/>'
    for i, ((x, y), (ex, ey)) in enumerate(zip(start, end)):
        fill = t["accent"] if i == 0 else t["ink2"]
        art += (f'<rect x="{x}" y="{y}" width="72" height="20" rx="6" fill="{fill}" class="sp" '
                f'style="--dx:{ex - x}px;--dy:{ey - y}px"/>')
    return strip(t, "Keep what happened",
                 ["Traces become diagrams.", "Decisions become", "git-native memory."],
                 "tracemaid · clinotes", "the run feeds the next one", css, art,
                 "Four trace spans rearrange into a diagram of connected steps.")


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        for key, fn in (("hero", hero), ("stage-1-shrink", shrink), ("stage-2-cache", cache),
                        ("stage-3-replay", replay), ("stage-4-keep", keep)):
            (OUT / f"{key}-{name}.svg").write_text(fn(t), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)


if __name__ == "__main__":
    main()
