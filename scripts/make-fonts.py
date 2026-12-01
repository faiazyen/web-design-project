#!/usr/bin/env python3
"""Cut the Fraunces display fonts for the site (run on our own computer, needs fonttools and brotli).

Usage:
  python3 -I scripts/make-fonts.py <fraunces-full-normal.woff2> <fraunces-full-italic.woff2>

The two inputs are the latin variable files with all four axes from Google Fonts (SIL Open Font License):
  https://fonts.gstatic.com/s/fraunces/v38/6NUV8FyLNQOQZAnv9ZwIlOkuy91B.woff2   (normal)
  https://fonts.gstatic.com/s/fraunces/v38/6NUT8FyLNQOQZAnv9ZwNpOskzP9Ddt0.woff2 (italic)
The script pins SOFT to 50 and WONK to 1 (a rounder, friendlier display with the leaning h, n, m of the "wonky" forms),
keeps optical size (14 and up, headings are never smaller) and a limited weight range, and writes web/fonts/fraunces-display-latin.woff2 and
web/fonts/fraunces-display-italic-latin.woff2. The site itself needs no build: it only ships the two small files.
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib import instancer

OUT = Path(__file__).resolve().parent.parent / "web" / "fonts"
SOFT, WONK = 50, 1


# Basic Latin, Latin-1 (Spanish and Catalan letters), dashes, quotes, ellipsis, bullet, euro
UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026, 0x2022, 0x20AC]
FEATURES = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "tnum", "lnum", "onum", "pnum", "case", "ss01", "ss02", "ss03"]


def cut(src, dst, wght, opsz):
    font = TTFont(src)
    opts = subset.Options()
    opts.layout_features = FEATURES
    opts.notdef_outline = True
    opts.name_IDs = [1, 2, 3, 4, 6]
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=UNICODES)
    sub.subset(font)                      # subset first, then pin the axes (the other order breaks gvar in the italic)
    font = instancer.instantiateVariableFont(font, {"SOFT": SOFT, "WONK": WONK, "wght": wght, "opsz": opsz}, inplace=False)
    font.flavor = "woff2"
    font.save(dst)
    return dst.stat().st_size


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    normal, italic = sys.argv[1], sys.argv[2]
    OUT.mkdir(parents=True, exist_ok=True)
    a = cut(normal, OUT / "fraunces-display-latin.woff2", (500, 900), (14, 144))
    b = cut(italic, OUT / "fraunces-display-italic-latin.woff2", (500, 800), (14, 144))
    print("fraunces-display-latin.woff2        %6d bytes (wght 500-900, opsz 14-144, SOFT %d, WONK %d)" % (a, SOFT, WONK))
    print("fraunces-display-italic-latin.woff2 %6d bytes (wght 500-800, opsz 14-144, SOFT %d, WONK %d)" % (b, SOFT, WONK))


if __name__ == "__main__":
    main()
