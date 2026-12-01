#!/usr/bin/env python3
"""Write docs/flow-prompt-pack.md and assets-src/flow/LOG.csv.

The pack holds every prompt for Google Flow (Nano Banana) in full, so each one can be pasted as it is.
Edit the SHOTS list or the STYLE blocks here and run:  python3 scripts/make-flow-pack.py
Plain Python 3, standard library only.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STYLE = {
    "A": ("Scenery by day or at sunset",
          "Editorial travel photograph, full-frame camera, 35mm lens, natural film look like Kodak Portra 400, fine grain, soft highlight glow, "
          "rich but natural colour. Valencia beachfront, Spain, early summer. Colour story: coral and amber sunset sky, turquoise sea, warm cream "
          "highlights, deep navy shadows. Candid, joyful, tasteful. Every sign, banner, screen and garment is plain and unbranded, with no lettering "
          "anywhere in the frame. Photorealistic, natural skin and fabric texture."),
    "B": ("Night and indoor club",
          "Editorial nightlife photograph, full-frame camera, 35mm lens at f/1.8, natural film look like CineStill 800T, fine grain, soft halation around "
          "the lights, rich but natural colour. A bachata club in Valencia, Spain. Colour story: warm amber and tungsten light, turquoise rim light, deep "
          "navy shadows. Candid, sensual but tasteful. Every sign, banner, screen and garment is plain and unbranded, with no lettering anywhere in the "
          "frame. Photorealistic, natural skin and fabric texture."),
    "P": ("Portraits of the featured artists",
          "Editorial portrait photograph, full-frame camera, 85mm lens at f/1.8, natural film look like Kodak Portra 400, fine grain, soft golden light, "
          "rich but natural colour, natural skin texture with visible pores and no beauty retouching. Coral, turquoise and cream colour story with deep "
          "navy shadows. Candid and warm. Every sign, garment and object is plain and unbranded, with no lettering anywhere in the frame. Photorealistic."),
    "C": ("Still lifes of instruments (Roots page)",
          "Editorial still-life photograph, 85mm lens at f/2.8, natural film look like Kodak Portra 400, fine grain, warm window light from the left, soft "
          "shadows, shallow depth of field. Colour story: honey-coloured wood, a folded cream cloth, hints of coral and turquoise in the blurred "
          "background. The instrument and the frame carry no lettering, no logos and no stickers. Photorealistic."),
}

FICTION = "Fictional people, not based on any real person, natural faces."

# id, file, title, who, ratio, minimum width, style, attach, body, expect, check
SHOTS = [
    ("H1", "hero-day", "Home hero by day (STYLE ANCHOR)", "Faiaz", "16:9", "2048", "A", [],
     "Subject: about twenty adults dancing bachata barefoot on a wide sand dance floor, seen from behind and in three-quarter back view so no face is "
     "clearly visible, in loose summer clothes in cream, coral and white. Action: couples in a close embrace taking a gentle side step, a few spectators "
     "sitting on the sand at the edge. Location: open-air beachfront dance floor with a simple timber canopy at the far left, calm turquoise sea behind, "
     "the sun a hand's width above the horizon. Composition: wide shot, camera at waist height, dancers in the lower two thirds, open sky above them, "
     "the left third of the frame kept calm and uncluttered for a headline. Lighting: low golden-hour backlight with a warm rim glow on hair and "
     "shoulders. Aspect ratio 16:9.",
     "2 to 5 rounds. The winner becomes image 1 for every scenery shot, so take your time here.",
     "No clear faces. Natural hands and feet. Sun not burnt out. The left third is calm. Sea level horizon."),
    ("H2", "hero-night", "Home hero by night", "Faiaz", "16:9", "2048", "B", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a packed indoor dance club at night, couples dancing bachata seen from "
     "behind, silhouetted against the light. Location: a large dance floor with a small stage and a DJ booth far away, light haze in the air, warm amber "
     "and turquoise spotlights, deep navy shadows. Composition: wide shot, low camera angle, the left third of the frame darker and quiet for a headline. "
     "Keep the same film look as image 1. Aspect ratio 16:9.",
     "2 to 4 rounds.",
     "Looks like the same photographer as H1. No readable screens or signs. People are silhouettes, not distorted blobs."),
    ("V1", "venue-arena-stage", "Venue: Arena Stage (beach stage)", "Faiaz", "4:3", "1600", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: an open-air bachata stage on a beach: a low timber platform with a light "
     "timber canopy and warm string lights, a smooth sand dance floor in front of it. Action: a small group of dancers softly out of focus on the sand in "
     "the middle distance. Location: Valencia beachfront at sunset, calm turquoise sea and a low sun behind, nobody in the near foreground. Composition: "
     "eye level, symmetrical, the stage slightly left of centre, empty foreground sand. Aspect ratio 4:3.",
     "1 to 3 rounds.",
     "Stage structure makes sense (no floating beams). Foreground is empty sand. Same light as H1."),
    ("V2", "venue-pabellon-brisa", "Venue: Pabellón Brisa (seaside pavilion)", "Faiaz", "4:3", "1600", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a bright seaside dance pavilion interior with a sprung pale wooden floor, "
     "white walls with turquoise accents and tall windows along one side showing the sea. Action: a bachata workshop in progress, about twenty people in "
     "loose rows learning a step, an instructor couple at the front seen from behind, everyone slightly soft in focus. Lighting: warm afternoon sun "
     "streaming through the windows across the floor. Composition: wide interior, eye level, camera at the back of the room. Aspect ratio 4:3.",
     "2 to 3 rounds.",
     "Windows and floor perspective are straight. Nobody has extra limbs. No lettering on walls."),
    ("V3", "venue-marea-club", "Venue: Marea Club (night club)", "Faiaz", "4:3", "1600", "B", ["hero-night"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: the main dance floor of a bachata club: a large dark wooden floor, a small "
     "stage with a live band in silhouette, a long bar at the side with warm pendant lamps, a DJ booth at the back. Action: a few couples dancing in "
     "silhouette. Lighting: warm amber and turquoise spotlights through light haze, deep navy shadows. Composition: wide shot, eye level from the entrance, "
     "symmetrical. Aspect ratio 4:3.",
     "1 to 3 rounds.",
     "No readable menu boards or signs. Same grade as H2."),

    ("P1", "marisol-and-tavo", "Featured: Marisol & Tavo (instructors, Santo Domingo)", "Oscar", "3:4", "1200", "P", [],
     "Subject: a Dominican dance-teacher couple: a woman in her late thirties with warm brown skin and long dark curls tied up, wearing a cream linen top, "
     "and a man in his early forties with a short fade and light stubble, wearing a coral short-sleeved shirt. Action: standing side by side, hands "
     "lightly joined as if mid-count in a class, smiling at the camera. Location: a sand dance floor under a timber canopy, softly blurred, golden hour. "
     "Composition: medium shot from the waist up, centred, eyes in the upper third, shallow depth of field. " + FICTION + " Both faces clearly visible. "
     "Aspect ratio 3:4.",
     "3 to 6 rounds (faces and hands).",
     "Hands: five fingers. Teeth and eyes natural. Both people look different from the other portraits."),
    ("P2", "noelia-and-bruno", "Featured: Noelia & Bruno (instructors, Valencia)", "Oscar", "3:4", "1200", "P", [],
     "Subject: a Spanish couple in their early thirties from Valencia: a woman with a dark bob and light olive skin wearing a white t-shirt and high-waisted "
     "jeans, and a man with tousled brown hair and a short beard wearing a navy linen shirt. Action: walking towards the camera, laughing together, her arm "
     "through his, white trainers. Location: a palm-lined seafront promenade at golden hour, the sea blurred behind them. Composition: medium shot from "
     "the thighs up, shallow depth of field. " + FICTION + " Both faces clearly visible. Aspect ratio 3:4.",
     "3 to 6 rounds.",
     "Natural stride (no crossed legs). Palm trees look like palms. No signs in the background."),
    ("P3", "yara-and-elias", "Featured: Yara & Elías (instructors, Santiago de los Caballeros)", "Oscar", "3:4", "1200", "P", [],
     "Subject: a Dominican couple in their fifties: a woman with short silver-grey natural hair wearing a turquoise linen dress, and a man with a trimmed "
     "grey beard and a straw hat sitting on a wooden chair holding an acoustic guitar, the woman standing behind him with a hand on his shoulder. Action: "
     "both smiling gently at the camera. Location: a shaded terrace with whitewashed walls and a bougainvillea in soft focus, warm evening light. "
     "Composition: medium shot at eye level, shallow depth of field. " + FICTION + " Both faces clearly visible. The guitar has six strings, one sound "
     "hole and a correctly shaped neck. Aspect ratio 3:4.",
     "3 to 6 rounds (guitar and hands are the usual problems).",
     "Guitar anatomy: neck, frets, strings, sound hole. His fretting hand has five fingers."),
    ("P4", "dj-soledad-rey", "Featured: DJ Soledad Rey (Santo Domingo)", "Oscar", "3:4", "1200", "P", [],
     "Subject: a Dominican woman in her fifties with silver-streaked dark hair and round tortoiseshell glasses, wearing a deep coral shirt and headphones "
     "resting around her neck. Action: standing behind a vintage DJ booth with a stack of plain unlabelled cassette tapes and a small mixer, one hand on "
     "a cassette deck, a half-smile at the camera. Location: a warm indoor club corner, amber light, soft haze, the background blurred with turquoise "
     "light dots. Composition: medium shot from the waist up, slightly low angle, shallow depth of field. " + FICTION + " Face clearly visible. "
     "Aspect ratio 3:4.",
     "3 to 5 rounds.",
     "Cassettes are unlabelled. Mixer has no readable text. Glasses sit correctly on the face."),
    ("P5", "dj-hugo-tamarit", "Featured: DJ Hugo Tamarit (Valencia)", "Oscar", "3:4", "1200", "P", [],
     "Subject: a man in his early thirties from Valencia with short wavy dark hair and light stubble, wearing an unbuttoned cream linen shirt over a white "
     "t-shirt and one headphone cup on his ear. Action: leaning over a DJ booth at a beach bar, adjusting a knob, glancing up with a relaxed smile. "
     "Location: a beach bar at sunset, strings of warm bulbs, turquoise sea and a coral sky behind him, backlit with a warm rim light. Composition: "
     "medium shot from the chest up, shallow depth of field. " + FICTION + " Face clearly visible. Aspect ratio 3:4.",
     "3 to 5 rounds.",
     "The booth equipment is plain and unlabelled. Natural hands. Looks different from P4 and P1."),
    ("P6", "cuarteto-salitre", "Featured: Cuarteto Salitre (band, Santo Domingo)", "Oscar", "3:4", "1200", "P", [],
     "Subject: four musicians of different ages, from about thirty to sixty, on a small wooden stage: a guitarist in a straw hat, a bongo player seated with "
     "the pair of small joined drums between his knees, a woman playing the güira (a metal ridged cylinder held upright and scraped with a metal comb), "
     "and a bass player in a white shirt with a four-string bass guitar. Action: playing together, relaxed, one of them smiling at the camera. Location: "
     "a small outdoor stage at dusk with warm string lights, blurred. Composition: full-length group shot, the four arranged on a slight diagonal, "
     "shallow depth of field. " + FICTION + " Instruments must look anatomically correct. Aspect ratio 3:4.",
     "4 to 8 rounds. This is the hardest portrait. If it fails, drop to three musicians and tell me.",
     "Four people, four different instruments. Güira and bongos look right. Nobody has merged arms."),
    ("P7", "ola-brava-dance-company", "Featured: Ola Brava Dance Company (show team, Valencia)", "Oscar", "3:4", "1200", "P", [],
     "Subject: eight dancers of a stage dance company in a dramatic synchronised pose, seen as silhouettes against a saturated coral backlight, costumes in "
     "black with coral accents, arms and legs in clean elegant lines, no faces visible. Location: a theatre stage with light haze. Composition: wide, "
     "slightly low angle, the dancers in a staggered V formation, empty stage floor in the foreground. Aspect ratio 3:4.",
     "4 to 6 rounds (count of dancers and limbs).",
     "Eight dancers (seven or nine is fine), each with two arms and two legs, no merged bodies."),
    ("P8", "raiz-viva-ensemble", "Featured: Raíz Viva Ensemble (show team, Santo Domingo)", "Oscar", "3:4", "1200", "P", [],
     "Subject: about ten dancers in white and gold costumes forming a circle on a wooden stage, seen from a high angle, arms raised, skirts and shirts in "
     "motion, joyful, warm spotlights, faces small and soft. Composition: high angle, centred, the circle fills the frame. Aspect ratio 3:4.",
     "4 to 6 rounds.",
     "Circle is readable. No extra limbs. Costume details plain, no lettering."),

    ("G1", "g-workshop-circle", "Gallery: workshop circle on the sand (also a page header)", "Sebastian", "3:2", "1800", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a bachata workshop on the sand: about fifteen people in a loose circle "
     "learning the basic step, an instructor couple in the centre seen from behind, everyone barefoot and relaxed. Location: a beach in bright late "
     "morning light, turquoise sea behind. Composition: wide, camera at chest height, faces turned away or soft. Aspect ratio 3:2.",
     "2 to 4 rounds.", "Bare feet look natural. People in the circle are not identical clones."),
    ("G2", "g-footwork-detail", "Gallery: footwork close-up", "Sebastian", "3:2", "1200", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: close-up of the bare feet and ankles of two dancers on sand doing the "
     "bachata side step with a tap, sand lifting slightly. Lighting: low golden light from the side. Composition: low camera at sand level, legs cropped "
     "at the knees, shallow depth of field, no faces. Aspect ratio 3:2.",
     "2 to 5 rounds (feet are tricky).", "Five toes on every foot. Two people, four feet."),
    ("G3", "g-sunset-social", "Gallery: sunset social with string lights", "Sebastian", "3:2", "1800", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: couples dancing on a beach dance floor as the sun has just set, in "
     "silhouette. Lighting: strings of warm bulbs overhead, the sky fading from coral to navy (blue hour). Composition: wide, eye level, the lights "
     "leading across the frame, sea in the distance. Aspect ratio 3:2.",
     "1 to 3 rounds.", "Light strings hang on posts. No lettering. Silhouettes are clean."),
    ("G4", "g-club-crowd", "Gallery: club crowd", "Sebastian", "3:2", "1800", "B", ["hero-night"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a crowd of dancers seen from behind inside a club, a few arms raised. "
     "Lighting: shafts of amber and turquoise light through haze. Composition: low camera, wide, the crowd as dark shapes against the light. Aspect "
     "ratio 3:2.",
     "1 to 3 rounds.", "Crowd looks natural, not copy-pasted heads."),
    ("G5", "g-promenade", "Gallery: seafront promenade at sunset", "Sebastian", "3:2", "1800", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a group of friends walking along a palm-lined seafront promenade, seen "
     "from behind, carrying their shoes. Lighting: sunset with long soft shadows. Composition: wide, the friends small in the frame, apartment blocks "
     "soft in the background, no readable signs. Aspect ratio 3:2.",
     "1 to 3 rounds.", "No shop signs or street names visible."),
    ("G6", "g-stage-show", "Gallery: stage show", "Sebastian", "3:2", "1800", "B", ["hero-night"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a dance show on a stage: six dancers in silhouette in a dramatic lifted "
     "pose against a coral spotlight, light haze, the dark silhouettes of the audience in the foreground. Composition: wide, eye level from the "
     "audience. Aspect ratio 3:2.",
     "2 to 4 rounds.", "Six dancers, clean limbs, audience is only dark shapes."),

    ("R0", "roots-barrio-dusk", "Roots header: a barrio at dusk", "Sebastian", "16:9", "2048", "A", ["hero-day"],
     "Using image 1 only for the colour grade, film grain and lens look. Subject: a narrow street in an old Caribbean neighbourhood at dusk, low pastel "
     "houses with wooden shutters and faded paint, strings of bulbs. Action: a small neighbourhood gathering, a man playing an acoustic guitar on a "
     "doorstep and a few neighbours chatting, seen from a distance. Lighting: warm lamp light and the last coral light in the sky. Composition: wide "
     "street view with leading lines, no signs, no lettering and no landmarks. Aspect ratio 16:9.",
     "2 to 4 rounds.", "No signs or graffiti text. Guitar looks like a guitar."),
    ("R1", "roots-requinto", "Roots: requinto guitar (STILL-LIFE ANCHOR)", "Sebastian", "1:1", "1200", "C", [],
     "Subject: a requinto guitar, a small high-pitched acoustic guitar with six steel strings, resting on a worn wooden table. Props: a folded cream cloth "
     "beside it. Location: by a window in late afternoon, the background softly blurred. Composition: three-quarter view slightly from above, the "
     "instrument filling two thirds of the frame. Aspect ratio 1:1.",
     "2 to 4 rounds. The winner is image 1 for R2 to R5.", "Six strings, one sound hole, a correct neck and headstock."),
    ("R2", "roots-segunda", "Roots: segunda guitar", "Sebastian", "1:1", "1200", "C", ["roots-requinto"],
     "Using image 1 only for the table, cloth, window light and colour grade. Subject: a segunda guitar, a standard nylon-string acoustic guitar used for "
     "the rhythm in bachata, leaning against a whitewashed wall beside an open wooden shutter. Composition: three-quarter view, the instrument filling "
     "two thirds of the frame. Keep the same look as image 1. Aspect ratio 1:1.",
     "2 to 4 rounds.", "Nylon-string guitar (lighter, wider neck). Same light as R1."),
    ("R3", "roots-bongo", "Roots: bongo drums", "Sebastian", "1:1", "1200", "C", ["roots-requinto"],
     "Using image 1 only for the table, cloth, window light and colour grade. Subject: a pair of bongo drums, two small joined hand drums, one larger and "
     "one smaller, with natural skin heads and metal tuning lugs, on a wooden crate. Composition: three-quarter view from slightly above. Keep the same "
     "look as image 1. Aspect ratio 1:1.",
     "2 to 4 rounds.", "Exactly two drums, joined. No text on the heads."),
    ("R4", "roots-guira", "Roots: güira", "Sebastian", "1:1", "1200", "C", ["roots-requinto"],
     "Using image 1 only for the table, cloth, window light and colour grade. Subject: a güira, a hollow metal cylinder with a ridged scraping surface and a "
     "wooden handle, with its metal scraper (a small comb with several prongs) lying beside it on a wooden table. Composition: three-quarter view from "
     "slightly above. Keep the same look as image 1. Aspect ratio 1:1.",
     "3 to 5 rounds (the model often invents the shape).", "Ridged metal cylinder, a handle, a separate scraper."),
    ("R5", "roots-bass", "Roots: bass guitar", "Sebastian", "1:1", "1200", "C", ["roots-requinto"],
     "Using image 1 only for the table, cloth, window light and colour grade. Subject: a four-string bass guitar with a warm wooden body leaning on a "
     "wooden stool in a rehearsal corner with a plain wall. Composition: three-quarter view, the instrument filling two thirds of the frame. Keep the "
     "same look as image 1. Aspect ratio 1:1.",
     "2 to 4 rounds.", "Four strings, one pickup layout that makes sense, no brand logo on the headstock."),
]

FIXUPS = [
    ("Hands or fingers wrong", "Fix only the hands of [the man on the left] so each hand has five natural fingers. Change nothing else in the image."),
    ("Lettering or a logo appeared", "Remove all lettering from [the sign at the top right] and replace it with a plain blank surface that matches the surroundings. Change nothing else."),
    ("Visible mark in a corner", "Remove the small mark in the [bottom-right] corner by continuing the surrounding texture. Change nothing else."),
    ("Face looks uncanny", "Make the face of [the woman] look natural and symmetrical with the same expression and the same lighting. Change nothing else."),
    ("Too orange or too saturated", "Reduce the saturation of the whole image by about fifteen percent and bring the highlights to a warm cream. Keep composition and subjects unchanged."),
    ("Need more empty sky on the left for the headline", "Extend the image to the left by about a quarter of its width, continuing the sky and sea. Keep everything else unchanged."),
    ("Instrument anatomy wrong", "Fix only the [guitar]: it must have six strings, one round sound hole and a correctly shaped neck and headstock. Change nothing else."),
]

TROUBLE = [
    ("Every person has the same face", "The model reuses its default face", "Describe age, skin tone, hair, build and clothes for each person. Do not attach another portrait."),
    ("Group shot has extra limbs or merged bodies", "Too many bodies for the pixels available", "Use silhouettes or backs, lower the number to about six, and run narrow fix-ups instead of re-rolling."),
    ("Result drifts away from image 1", "The attached image pulled the content, not just the look", "Say 'Using image 1 only for the colour grade, film grain and lens look' and keep the prompt about the new scene."),
    ("Colours look different between shots", "No shared reference", "Attach the style anchor (hero-day or hero-night) as image 1 for every scenery shot."),
    ("Instrument looks wrong", "The model guessed the shape", "Describe the parts (strings, sound hole, scraper, paired drums). Fix with a narrow prompt."),
    ("Text or signs appear", "The model likes adding signage", "The style block already says 'plain and unbranded, no lettering'. Run the fix-up that removes it."),
    ("Image is small (about 1365 px wide)", "Flow gave the 1K size", "Use Flow's upscale to 2K, or make that shot in the Gemini app with Nano Banana Pro. Tell Claude the real size."),
]


def block(text):
    return "> " + text.replace("\n", "\n> ")


def main():
    out = []
    w = out.append
    w("# Flow prompt pack: Atardecer Bachata Festival\n")
    w("For Google Flow and Nano Banana (Nano Banana Pro or the best Nano Banana model your Flow shows). 25 images, one optional clip later. "
      "Generated by `scripts/make-flow-pack.py`. Every prompt below is complete: copy the whole quote.\n")

    w("## 1. Read once (5 minutes)\n")
    w("**Who makes what (three people in parallel):**\n")
    w("| Person | Shots | Needs first |")
    w("|---|---|---|")
    w("| Faiaz | H1, H2, V1, V2, V3 (heroes and venues) | nothing. Share `hero-day.png` and `hero-night.png` with the others as soon as they are chosen |")
    w("| Oscar | P1 to P8 (8 featured artists) | nothing (portraits attach no image) |")
    w("| Sebastian | G1 to G6, R0 to R5 (gallery and Roots) | `hero-day.png` and `hero-night.png` from Faiaz for G1 to G6 and R0. R1 first, then R2 to R5 |\n")
    w("**Settings in Flow (menu names can differ a little):** image mode, model Nano Banana Pro, 4 outputs per prompt, set the aspect ratio for the shot, then "
      "download the largest size (2K or upscale). Check the real pixel size once (Preview, Tools, Show Inspector) and tell Claude. "
      "Full-width images need 2048 px wide or more, cards and portraits 1200 px or more.\n")
    w("**The chain (one image, one job):**\n")
    w("1. H1 first. When it is good it is the **style anchor**. Save it as `hero-day.png` and send it to the others.")
    w("2. Scenery shots (H2, V1 to V3, G1 to G6, R0): attach the anchor named in the shot as image 1. The prompt says it is for the look only.")
    w("3. Portraits (P1 to P8): attach nothing. An attached landscape drags the composition.")
    w("4. R1 is the anchor for the still lifes R2 to R5.")
    w("5. Nearly right? Use a narrow fix-up (section 4) on that image. Wrong anatomy or text everywhere: start again from the prompt, do not iterate on a poisoned image.")
    w("6. Do not attach photos of real people, ever.\n")
    w("**Where to save:** `/Users/faiazyen/Documents/web design project/assets-src/flow/`, one file per shot, named exactly as in the table "
      "(for example `hero-day.png`). Alternatives go in `assets-src/flow/_alt/`. Big originals stay out of git; Claude makes the small web versions. "
      "Fill one line per image in `assets-src/flow/LOG.csv` (model, date, pixel size, rounds). That line becomes the credit record in `docs/image-prompts.md`.\n")
    w("**Per-image check, at 100% zoom:** five fingers and natural hands, natural symmetric faces, no duplicated or merged limbs, correct instrument "
      "anatomy, no lettering or signs, no watermark or sparkle in a corner, one light direction and one time of day, no plastic skin. "
      "People are fictional: if a face looks like a real celebrity, regenerate.\n")

    w("## 2. Style blocks (already pasted into every prompt below)\n")
    for k, (name, txt) in STYLE.items():
        w("**Style %s: %s**\n" % (k, name))
        w(block(txt) + "\n")
    w("The wording is positive on purpose: 'plain and unbranded, no lettering' works better than a long list of 'no' words.\n")

    w("## 3. Shot list\n")
    w("| ID | File | Who | Ratio | Min width | Attach as image 1 |")
    w("|---|---|---|---|---|---|")
    for s in SHOTS:
        w("| %s | `%s` | %s | %s | %s px | %s |" % (s[0], s[1] + ".png", s[3], s[4], s[5], (", ".join("`%s.png`" % a for a in s[7]) or "nothing")))
    w("")
    for sid, f, title, who, ratio, minw, sk, attach, body, expect, check in SHOTS:
        w("### %s · %s\n" % (sid, title))
        w("- **Who:** %s. **Ratio:** %s. **Size:** %s px wide or more. **Save as:** `assets-src/flow/%s.png`." % (who, ratio, minw, f))
        w("- **Attach:** %s" % (("image 1 = `%s.png` (your chosen one)." % attach[0]) if attach else "nothing."))
        w("- **Prompt:**\n")
        w(block(STYLE[sk][1] + " " + body) + "\n")
        w("- **Expect:** %s" % expect)
        w("- **Check:** %s\n" % check)

    w("## 4. Narrow fix-ups (use on a nearly right image, attach only that image)\n")
    w("| Problem | Prompt |")
    w("|---|---|")
    for p, t in FIXUPS:
        w("| %s | %s |" % (p, t))
    w("")
    w("## 5. When something goes wrong\n")
    w("| Symptom | Cause | Fix |")
    w("|---|---|---|")
    for a, b, c in TROUBLE:
        w("| %s | %s | %s |" % (a, b, c))
    w("")
    w("## 6. Rules for the whole team\n")
    w("- All people in the images are fictional. Faces are allowed only for the 8 featured performers (P1 to P8). Everywhere else people are seen from behind, in silhouette or out of focus.")
    w("- No real brands, logos, trademarks, famous buildings or real private venues. No text in any image: titles and dates are added in code.")
    w("- Credit line on the site: AI-generated with Google Flow (Nano Banana), fictional people. We record the prompt and the date for every image.")
    w("- Time: about 25 images with 2 to 4 rounds each is roughly one to one and a half hours per person when split three ways.")
    w("- The hero loop clip (stretch goal) comes after the stills are approved. Its prompts will be added here.\n")

    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "flow-prompt-pack.md").write_text("\n".join(out), encoding="utf-8")

    log = ROOT / "assets-src" / "flow"
    log.mkdir(parents=True, exist_ok=True)
    (log / "_alt").mkdir(exist_ok=True)
    p = log / "LOG.csv"
    if not p.exists():
        with p.open("w", newline="", encoding="utf-8") as fh:
            cw = csv.writer(fh)
            cw.writerow(["id", "file", "who", "flow_model", "date", "pixel_size", "rounds", "notes"])
            for s in SHOTS:
                cw.writerow([s[0], s[1] + ".png", s[3], "", "", "", "", ""])
    print("wrote docs/flow-prompt-pack.md (%d shots) and assets-src/flow/LOG.csv" % len(SHOTS))


if __name__ == "__main__":
    main()
