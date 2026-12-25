#!/usr/bin/env python3
"""Write one logo (SVG badge) for every performer without a photograph and point data.json at it.

Answers the teacher's remark of 2026-12-01 ("pictures and logos for performers"). Each badge is different:
the initials of the act, a motif that belongs to the kind of act and a colour pair of the Golden Hour palette.
Run from the repository root: python3 scripts/make-logos.py
"""
import json
import pathlib
import re
import xml.sax.saxutils as sx

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "images" / "logos"

NAVY, CREAM, CORAL, AMBER, TEAL, PLUM, DEEP = "#1B2A41", "#FFF7EC", "#C4452F", "#F2A541", "#0B6E77", "#5B2A4E", "#0D1B2A"
# (background, lettering, accent): lettering keeps a contrast of 4.5:1 or more on its background
PAIRS = [(NAVY, CREAM, AMBER), (CORAL, CREAM, NAVY), (TEAL, CREAM, AMBER), (AMBER, NAVY, CORAL), (CREAM, NAVY, CORAL),
         (PLUM, CREAM, AMBER), (DEEP, AMBER, TEAL), (CREAM, TEAL, AMBER)]


def ring(a, extra=""):
    return '<circle cx="60" cy="60" r="52" fill="none" stroke="%s" stroke-width="3" %s/>' % (a, extra)


MOTIFS = {
    "instructor": [  # two partners, turning
        lambda a: '<path d="M16 60a44 44 0 0 1 44-44M104 60a44 44 0 0 1-44 44" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/><circle cx="60" cy="16" r="7" fill="%s"/><circle cx="60" cy="104" r="7" fill="%s"/>' % (a, a, a),
        lambda a: '<circle cx="48" cy="60" r="38" fill="none" stroke="%s" stroke-width="3"/><circle cx="72" cy="60" r="38" fill="none" stroke="%s" stroke-width="3"/>' % (a, a),
        lambda a: ring(a, 'stroke-dasharray="2 9" stroke-linecap="round"') + '<path d="M28 96q32 14 64 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % a,
        lambda a: '<path d="M60 8L112 60 60 112 8 60Z" fill="none" stroke="%s" stroke-width="3"/>' % a,
        lambda a: '<path d="M22 26q38-26 76 0M22 94q38 26 76 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % a,
    ],
    "dj": [  # record, sound
        lambda a: ring(a) + '<circle cx="60" cy="60" r="44" fill="none" stroke="%s" stroke-width="1.5"/><circle cx="60" cy="100" r="5" fill="%s"/>' % (a, a),
        lambda a: "".join('<rect x="%d" y="%d" width="6" height="%d" rx="3" fill="%s"/>' % (30 + i * 11, 104 - h, h, a) for i, h in enumerate((8, 18, 12, 22, 10, 15))),
        lambda a: '<path d="M16 62a44 44 0 0 1 88 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/><rect x="10" y="56" width="12" height="24" rx="6" fill="%s"/><rect x="98" y="56" width="12" height="24" rx="6" fill="%s"/>' % (a, a, a),
        lambda a: '<path d="M20 96q10-14 20 0t20 0 20 0 20 0" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % a + ring(a, 'stroke-dasharray="60 22"'),
    ],
    "singer": [  # voice
        lambda a: ring(a) + '<path d="M50 104V86l18-5v18" fill="none" stroke="%s" stroke-width="3"/><circle cx="45" cy="104" r="5" fill="%s"/><circle cx="63" cy="99" r="5" fill="%s"/>' % (a, a, a),
        lambda a: '<path d="M26 22a52 52 0 0 0 0 76M94 22a52 52 0 0 1 0 76M38 32a36 36 0 0 0 0 56M82 32a36 36 0 0 1 0 56" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % a,
    ],
    "band": [  # strings and drum
        lambda a: ring(a) + '<path d="M38 96h44M38 103h44M44 110h32" stroke="%s" stroke-width="2"/>' % a,
        lambda a: '<rect x="12" y="12" width="96" height="96" rx="48" fill="none" stroke="%s" stroke-width="8" stroke-dasharray="4 8"/>' % a,
    ],
    "show-team": [  # stage light
        lambda a: "".join('<path d="M60 4v13" transform="rotate(%d 60 60)" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (d, a) for d in range(0, 360, 30)),
        lambda a: '<path d="M60 7l15 24h29L90 60l14 29H75L60 113 45 89H16l14-29-14-29h29Z" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % a,
        lambda a: '<path d="M14 92Q60 118 106 92M24 24Q60 2 96 24" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/><circle cx="14" cy="60" r="5" fill="%s"/><circle cx="106" cy="60" r="5" fill="%s"/>' % (a, a, a),
    ],
}
KINDS = {"instructor": "instructor", "dj": "DJ", "singer": "singer", "band": "band", "show-team": "show team"}
SKIP = {"dj", "the", "de", "del", "la", "el", "los", "las", "y", "and", "of"}


def initials(name):
    if "&" in name:
        a, b = name.split("&", 1)
        return a.strip()[0].upper() + "&" + b.strip()[0].upper()
    words = [w for w in re.split(r"[\s\-]+", name) if w and w.lower() not in SKIP]
    return "".join(w[0] for w in words[:3]).upper() if len(words) > 1 else words[0][:2].capitalize()


def badge(p, i, n):
    bg, ink, accent = PAIRS[(i * 3 + n) % len(PAIRS)]
    motif = MOTIFS[p["type"]][n % len(MOTIFS[p["type"]])]
    text = initials(p["name"])
    size = {1: 46, 2: 40, 3: 30}.get(len(text), 26)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">'
            '<circle cx="60" cy="60" r="60" fill="%s"/>%s'
            '<text x="60" y="%d" text-anchor="middle" font-family="Georgia, serif" font-size="%d" font-weight="700" fill="%s">%s</text></svg>\n'
            % (bg, motif(accent), 60 + round(size * 0.35), size, ink, sx.escape(text)))


def main():
    path = ROOT / "data.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    seen, per_kind, i = set(), {}, 0
    for p in data["performers"]:
        src = p["image"]["src"]
        if not src.startswith(("images/avatars/", "images/logos/")):
            continue
        n = per_kind.get(p["type"], 0)
        per_kind[p["type"]] = n + 1
        k = 0
        svg = badge(p, i, n)
        while svg in seen:          # never two identical badges
            k += 1
            svg = badge(p, i + k, n + k)
        seen.add(svg)
        (OUT / (p["slug"] + ".svg")).write_text(svg, encoding="utf-8")
        p["image"] = {"src": "images/logos/%s.svg" % p["slug"], "alt": "Logo of %s, %s" % (p["name"], KINDS[p["type"]]),
                      "credit": "AI-generated vector logo (Claude Code)", "source": "scripts/make-logos.py, 2026-12-25"}
        i += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote %d logos in %s" % (i, OUT.relative_to(ROOT)))


if __name__ == "__main__":
    main()
