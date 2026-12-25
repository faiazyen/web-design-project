# Image sources

All images on the site are AI-generated or freely licensed (course rule). Every image in `data.json` has `credit` and `source` fields.

## Images in the site (2026-11-17)
| Files | What | Tool | How made |
|---|---|---|---|
| `web/images/logos/*.svg` (56) | One logo per performer without a photograph: initials, a motif for the kind of act, a Golden Hour colour pair (2026-12-25, replaces the 12 shared avatars) | Claude Code (AI) | Drawn as code by `scripts/make-logos.py`. No photos, no real people. |
| `web/images/venues/*.svg` (3) | Illustrated scenes for Arena Stage, Pabellón Brisa and Marea Club | Claude Code (AI) | Same script |
| `web/images/logo.svg`, `social-card.svg` | Sun logo and the picture used when the site is shared | Claude Code (AI) | Same script |
| The hero scene (Day and Night) | Sunset scene drawn in the page itself | Claude Code (AI) | Written into the page by `scripts/build-site.py` |

Change to the data foundation: the `image` fields of the performers and venues in `data.json` now point to these files (before, they pointed to photo files that did not exist yet). Reason: the team chose vector graphics (now one logo per act) for performers without their own photo, and vector art is small and fast.

## Not yet made (optional, later)
AI photos (hero stills, venues, featured artists) may be added if time allows. Log each prompt, tool and date here when they exist.

## Fonts
Fraunces and Source Sans 3 (SIL Open Font License), see `web/fonts/LICENSE.txt`.

## Photographs from Google Flow (2026-12-01)
25 photographs were made by the team in Google Flow (Nano Banana) from the prompts in `docs/flow-prompt-pack.md` (prompt IDs H1 to R5). The record of every file (prompt ID, pixel size, date, model note) is `assets-src/flow/LOG.csv`. The big originals stay out of git; the site ships WebP files made by `scripts/optimize-images.py` (`web/images/photos/`, with `manifest.json`).

| Group | Files | Used on |
|---|---|---|
| Hero Day and Night (2752 x 1536) | `hero-day`, `hero-night` | home hero (by theme), share card |
| Venues (2400 x 1792) | `venue-arena-stage`, `venue-pabellon-brisa`, `venue-marea-club` | home, Venues, venue pages |
| 8 featured performers (1792 x 2400) | `marisol-and-tavo`, `noelia-and-bruno`, `yara-and-elias`, `dj-soledad-rey`, `dj-hugo-tamarit`, `cuarteto-salitre`, `ola-brava-dance-company`, `raiz-viva-ensemble` | lineup poster, performer pages |
| Gallery (1792 x 2400, cropped to 3:2) | `g-workshop-circle`, `g-footwork-detail`, `g-sunset-social`, `g-club-crowd`, `g-promenade`, `g-stage-show` | page headers, story mosaic |
| Roots (2752 x 1536 and 2048 x 2048) | `roots-barrio-dusk`, `roots-requinto`, `roots-segunda`, `roots-bongo`, `roots-guira`, `roots-bass` | Roots page |

**People policy:** fictional AI faces appear only in the 8 featured-performer photos (credited as AI-generated). The other photographs show people from behind, in silhouette or out of focus. All people are fictional.
**Checked by a person (2026-12-01):** every image was looked at on a contact sheet and in the page: hands and faces, instruments (guitar, bass, bongos, güira), no readable lettering, no watermark, same light direction. Known flaws: see `progress-04.md`, section 2.
