#!/usr/bin/env python3
"""Turn the Flow originals into small responsive WebP files and record them in data.json.

Usage:
  python3 scripts/optimize-images.py                 # assets-src/flow/*.png|jpg -> web/images/photos/, updates data.json
  python3 scripts/optimize-images.py --no-data       # only write the images and the manifest
  python3 scripts/optimize-images.py --src DIR --out DIR --no-data   # for tests

For every original that exists (named like the table SHOTS below, for example hero-day.png) the script
  1. crops it to the exact target ratio (faces are kept in the upper part for portraits),
  2. writes <slug>-<width>.webp for each width that does not upscale the original,
  3. writes web/images/photos/manifest.json (sizes and a dominant colour used as the placeholder),
  4. updates the matching image object in data.json (src, alt, credit, source) so the site shows the photo.
Originals that are missing are skipped, so photos can arrive one by one. Plain Python 3 plus Pillow (WebP support).
The originals stay out of git (assets-src/). Run on our own computers only; the site needs no build to run.
"""
import argparse
import csv
import json
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent

KINDS = {
    "hero": dict(ratio=(16, 9), widths=[640, 1280, 1920], quality=70, focus=(0.5, 0.5)),
    "venue": dict(ratio=(4, 3), widths=[480, 800, 1200], quality=74, focus=(0.5, 0.5)),
    "portrait": dict(ratio=(3, 4), widths=[360, 720, 1080], quality=76, focus=(0.5, 0.36)),
    "gallery": dict(ratio=(3, 2), widths=[480, 960, 1440, 1920], quality=72, focus=(0.5, 0.5)),
    "square": dict(ratio=(1, 1), widths=[360, 720, 1080], quality=76, focus=(0.5, 0.5)),
}

# slug, kind, prompt id, data target, alt text
# Images with a lot of fine detail (a dancer circle seen from above) need a lower quality to stay inside the size budget.
QUALITY_OVERRIDE = {"raiz-viva-ensemble": 60}

SHOTS = [
    ("hero-day", "hero", "H1", ("hero", "day"), "Dancers seen from behind on a sand dance floor at sunset, with a calm turquoise sea and a timber canopy"),
    ("hero-night", "hero", "H2", ("hero", "night"), "Couples dancing in silhouette on a club dance floor lit by amber and turquoise lights"),
    ("venue-arena-stage", "venue", "V1", ("venue", "ven-001"), "Arena Stage: a timber beach stage with string lights and a sand dance floor at sunset"),
    ("venue-pabellon-brisa", "venue", "V2", ("venue", "ven-002"), "Pabellón Brisa: a bright seaside pavilion with a wooden floor and sea-view windows, with a workshop in progress"),
    ("venue-marea-club", "venue", "V3", ("venue", "ven-003"), "Marea Club: a dance floor with a small stage and a DJ booth under amber and turquoise lights"),
    ("marisol-and-tavo", "portrait", "P1", ("performer", "marisol-and-tavo"), "Marisol and Tavo, dance teachers from Santo Domingo, smiling side by side with joined hands on the sand"),
    ("noelia-and-bruno", "portrait", "P2", ("performer", "noelia-and-bruno"), "Noelia and Bruno, dance teachers from Valencia, laughing as they walk along the seafront promenade"),
    ("yara-and-elias", "portrait", "P3", ("performer", "yara-and-elias"), "Yara and Elías, dance teachers from Santiago de los Caballeros, on a terrace with Elías holding a guitar"),
    ("dj-soledad-rey", "portrait", "P4", ("performer", "dj-soledad-rey"), "DJ Soledad Rey behind a vintage DJ booth with a stack of cassette tapes"),
    ("dj-hugo-tamarit", "portrait", "P5", ("performer", "dj-hugo-tamarit"), "DJ Hugo Tamarit at a beach bar DJ booth at sunset"),
    ("cuarteto-salitre", "portrait", "P6", ("performer", "cuarteto-salitre"), "Cuarteto Salitre, four musicians with guitar, bongo, güira and bass on a small stage at dusk"),
    ("ola-brava-dance-company", "portrait", "P7", ("performer", "ola-brava-dance-company"), "Eight dancers of Ola Brava Dance Company in a stage pose, in silhouette against coral light"),
    ("raiz-viva-ensemble", "portrait", "P8", ("performer", "raiz-viva-ensemble"), "About ten dancers of Raíz Viva Ensemble in a circle on a stage, seen from above"),
    ("g-workshop-circle", "gallery", "G1", ("gallery", None), "A bachata workshop on the sand, about fifteen people in a circle learning the basic step"),
    ("g-footwork-detail", "gallery", "G2", ("gallery", None), "Close-up of the bare feet of two dancers doing the bachata side step on sand"),
    ("g-sunset-social", "gallery", "G3", ("gallery", None), "Couples dancing in silhouette on a beach under strings of warm lights after sunset"),
    ("g-club-crowd", "gallery", "G4", ("gallery", None), "A crowd of dancers seen from behind in a club, lit by amber and turquoise light through haze"),
    ("g-promenade", "gallery", "G5", ("gallery", None), "Friends walking along a palm-lined seafront promenade at sunset, seen from behind"),
    ("g-stage-show", "gallery", "G6", ("gallery", None), "Six dancers in silhouette in a lifted pose against a coral spotlight on a stage"),
    ("roots-barrio-dusk", "hero", "R0", ("roots-header", None), "A narrow street in an old Caribbean neighbourhood at dusk, with a man playing guitar on a doorstep"),
    ("roots-requinto", "square", "R1", ("instrument", "Requinto guitar"), "A requinto guitar resting on a wooden table in warm window light"),
    ("roots-segunda", "square", "R2", ("instrument", "Segunda guitar"), "A segunda guitar leaning against a whitewashed wall next to an open shutter"),
    ("roots-bongo", "square", "R3", ("instrument", "Bongo"), "A pair of bongo drums on a wooden crate"),
    ("roots-guira", "square", "R4", ("instrument", "Güira"), "A güira, a ridged metal cylinder, with its metal scraper on a wooden table"),
    ("roots-bass", "square", "R5", ("instrument", "Bass"), "A four-string bass guitar leaning on a wooden stool"),
]


def crop_to_ratio(img, ratio, focus):
    w, h = img.size
    tw, th = ratio
    if w * th > h * tw:                       # too wide: cut the sides
        nw = round(h * tw / th)
        left = min(max(round((w - nw) * focus[0]), 0), w - nw)
        return img.crop((left, 0, left + nw, h))
    nh = round(w * th / tw)                   # too tall: cut top and bottom
    top = min(max(round((h - nh) * focus[1]), 0), h - nh)
    return img.crop((0, top, w, top + nh))


def read_log(path):
    out = {}
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                out[row["file"]] = row
    return out


def find_source(src, slug):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = src / (slug + ext)
        if p.exists():
            return p
    return None


def process(src_path, slug, kind, out):
    spec = KINDS[kind]
    img = ImageOps.exif_transpose(Image.open(src_path)).convert("RGB")
    img = crop_to_ratio(img, spec["ratio"], spec["focus"])
    widths = [w for w in spec["widths"] if w <= img.width] or [img.width]
    written = []
    for w in widths:
        h = round(w * spec["ratio"][1] / spec["ratio"][0])
        small = img.resize((w, h), Image.LANCZOS)
        dst = out / ("%s-%d.webp" % (slug, w))
        small.save(dst, "WEBP", quality=QUALITY_OVERRIDE.get(slug, spec["quality"]), method=6)
        written.append((w, dst.stat().st_size))
    r, g, b = img.resize((1, 1), Image.LANCZOS).getpixel((0, 0))
    return {
        "ratio": list(spec["ratio"]),
        "widths": [w for w, _ in written],
        "bytes": {str(w): s for w, s in written},
        "mid": widths[len(widths) // 2],
        "color": "#%02x%02x%02x" % (r, g, b),
        "source": [src_path.name, img.width],
    }


def image_object(slug, pid, mid, alt, kind, log_row):
    model = (log_row or {}).get("flow_model", "").strip()
    date = (log_row or {}).get("date", "").strip()
    credit = "AI-generated with Google Flow (Nano Banana)" + (", fictional people" if kind == "portrait" else "")
    source = "docs/flow-prompt-pack.md, prompt %s" % pid + ("; %s" % model if model else "") + ("; %s" % date if date else "")
    return {"src": "images/photos/%s-%d.webp" % (slug, mid), "alt": alt, "credit": credit, "source": source}


def update_data(done, log):
    path = ROOT / "data.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    fest = d["festival"]
    venues = {v["id"]: v for v in d["venues"]}
    perfs = {p["slug"]: p for p in d["performers"]}
    for slug, kind, pid, target, alt in SHOTS:
        if slug not in done:
            continue
        mid = done[slug]["mid"]
        obj = image_object(slug, pid, mid, alt, kind, log.get(slug + ".png") or log.get(slug + ".jpg"))
        t, key = target
        if t == "venue":
            venues[key]["image"] = obj
        elif t == "performer":
            perfs[key]["image"] = obj
        elif t == "hero":
            fest.setdefault("hero", {})[key] = obj
        elif t == "gallery":
            g = fest.setdefault("gallery", [])
            obj = dict(obj, id=slug)
            for i, row in enumerate(g):
                if row.get("id") == slug:
                    g[i] = obj
                    break
            else:
                g.append(obj)
        elif t == "roots-header":
            fest["roots"]["header"] = obj
        elif t == "instrument":
            for ins in fest["roots"]["instruments"]:
                if ins["name"] == key:
                    ins["image"] = obj
    path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT / "assets-src" / "flow"))
    ap.add_argument("--out", default=str(ROOT / "web" / "images" / "photos"))
    ap.add_argument("--no-data", action="store_true")
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    log = read_log(src / "LOG.csv")
    manifest_path = out / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    done, missing = {}, []
    for slug, kind, pid, target, alt in SHOTS:
        sp = find_source(src, slug)
        if not sp:
            missing.append(slug)
            continue
        info = process(sp, slug, kind, out)
        manifest[slug] = info
        done[slug] = info
        print("%-26s %-8s %s  mid %d  %s" % (slug, kind, ", ".join("%d:%dKB" % (w, round(s / 1024)) for w, s in [(int(k), v) for k, v in info["bytes"].items()]), info["mid"], info["color"]))
    manifest_path.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if not a.no_data and done:
        update_data(done, log)
    print("\n%d image(s) processed, %d not yet delivered%s" % (len(done), len(missing), (": " + ", ".join(missing)) if missing and len(missing) < 8 else ""))


if __name__ == "__main__":
    main()
