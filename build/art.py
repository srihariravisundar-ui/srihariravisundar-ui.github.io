"""Playground art: every piece shown whole, never cropped.

Each section is a list of groups (series, clients, shoots). Each piece is
(image, title, meta). Rows are justified from each image's real proportions,
read straight from the .webp header, so the build still needs no packages.
"""
import os

IMG = os.path.join(os.path.dirname(__file__), "..", "site", "assets", "img")


def wsize(src):
    """Width and height of a .webp, from its header."""
    b = open(os.path.join(IMG, src), "rb").read(40)
    t = b[12:16]
    if t == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if t == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if t == b"VP8L":
        v = int.from_bytes(b[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    return 1, 1


# ── The art, section by section ──────────────────────────────────────────────
# Group: (name, line, [(image, title, meta), …])
ILLUSTRATION = [
    ("Places", "", [
        ("art/forest.webp", "Forest", ""), ("art/night-hills.webp", "Night hills", ""), ("art/portal-1.webp", "Portal I", ""),
        ("art/portal-2.webp", "Portal II", ""), ("art/blackhole.webp", "Black hole", ""), ("art/sweep.webp", "Sweep", ""),
        ("art/jellyfish.webp", "Jellyfish", ""), ("art/hut.webp", "Hut", "Sketch")]),
    ("Characters", "", [
        ("art/frogs.webp", "Frogs", "Character turnaround"), ("art/frog-cafe.webp", "Frog café", ""), ("art/sprout.webp", "Sprout", ""),
        ("art/drum.webp", "Drum", ""), ("art/watch.webp", "Watch", ""), ("art/eye.webp", "Eye", ""), ("art/mask.webp", "Mask", "")]),
    ("Line and ornament", "Symmetry, drawn one line at a time.", [
        ("art/card.webp", "Card back", ""), ("art/pattern.webp", "Pattern", ""), ("art/beast-2.webp", "Beast", ""),
        ("art/beast-1.webp", "Beast, teal", ""), ("art/mandala.webp", "Mandala", ""), ("art/maze.webp", "Maze", "")]),
    ("Living Cities", "An isometric series.", [
        ("art/living-cities-1.webp", "Living Cities I", ""), ("art/living-cities-2.webp", "Living Cities II", "")]),
]

POSTERS = [
    ("Pradeep Kumar Live", "Posters for the shows I design the stages for.", [
        ("pk/blr-poster.webp", "Unplugged, Bengaluru", "Nov 2025"), ("pk/cbe-poster.webp", "Unplugged, Coimbatore", "Jan 2026"),
        ("pk/sg-poster.webp", "Unplugged, Singapore", "Jul 2026"), ("pk/chn-poster.webp", "Live, Chennai", "Sep 2026"),
        ("pk/eu-poster.webp", "Live in Europe", "Tour · 2026"), ("pk/eur-poster.webp", "Live in Europe", "Tour · 2026")]),
    ("Fluid", "Three posters, three words: movement, progress, compose.", [
        ("cov/fluid-1.webp", "Fluid 0.01", "Movement"), ("cov/fluid-2.webp", "Fluid 0.02", "Progress"), ("cov/fluid-3.webp", "Fluid 0.03", "Compose")]),
    ("Hanging On / Severed Ties", "One hand, before and after.", [
        ("cov/hanging-on.webp", "Hanging On", ""), ("cov/severed-ties.webp", "Severed Ties", "")]),
    ("Poochi", "Two insects, dressed up.", [
        ("cov/vandu.webp", "Vandu", ""), ("cov/vettukili.webp", "Vettukili", "")]),
    ("Singles", "", [
        ("cov/wim-hof.webp", "The Wim Hof Method", ""), ("cov/invasion.webp", "Invasion", ""),
        ("cov/lettieri.webp", "Mark Lettieri in conversation", "Instagram Live"), ("cov/deathtroll.webp", "Death troll", "")]),
]

COVERS = [
    ("Osai Kekkudho", "Pradeep Kumar's album on vinyl: the art, the sleeve and the labels.", [
        ("ok/album-art.webp", "Album art", "Pradeep Kumar · 2025"), ("ok2/sleeve-front.webp", "Sleeve, front", "Pradeep Kumar · 2025"),
        ("ok2/sleeve-back.webp", "Sleeve, back", "Pradeep Kumar · 2025"), ("ok/centre-label.webp", "Centre labels", "Side A and B")]),
    ("Bhor Bhaye", "A release kit for Journey with Janani, cut from one dark portrait.", [
        ("cov/bhor-bhaye.webp", "Bhor Bhaye", "Cover"), ("cov/bhor-bhaye-soon.webp", "Bhor Bhaye", "Coming soon")]),
    ("Poti", "Key art and end credits for Maalavika Sundar.", [
        ("id/poti-poster.webp", "Poti", "Key art · 2024"), ("id/poti-poster-2.webp", "Poti", "Key art, alternate · 2024"),
        ("id/poti-credits.webp", "Poti", "End credits · 2024")]),
    ("Covers", "", [
        ("cov/mayamma.webp", "Mayamma", "Cover"), ("cov/mayamma-2.webp", "Mayamma", "Alternate"), ("cov/dharma.webp", "Dharma", "Cover"),
        ("cov/gajananam.webp", "Gajananam", "Cover"), ("cov/frozen-banana.webp", "Frozen Banana", "Cover")]),
]

IDENTITY = [
    ("Bangalore Maharanis", "Team identity for a pickleball side: a queen mid-swing inside a shield, the mark on its own, and a one-colour version. 2025.", [
        ("id/maharanis.webp", "Bangalore Maharanis", "Logo · 2025"), ("id/maharanis-motif.webp", "Bangalore Maharanis", "The motif"),
        ("id/maharanis-white.webp", "Bangalore Maharanis", "One colour")]),
    ("PayDay", "Name, logo and launch material for 4iApps' payroll product, 2025.", [
        ("pd/brochure-1.webp", "PayDay", "Brochure cover"), ("pd/brochure-3.webp", "PayDay", "Brochure, modules"),
        ("v31/pd/g-teams.webp", "PayDay", "Video-call background"), ("v31/pd/g-ai.webp", "PayDay", "Launch post")]),
    ("Echo", "The design system I wrote for 4iApps: vision, principles, accessibility, colour and type. 2024–25.", [
        ("v31/pd/echo-open.webp", "Echo", "Cover"), ("v31/pd/echo-vision.webp", "Echo", "Vision"),
        ("v31/pd/echo-color.webp", "Echo", "Colour"), ("v31/pd/echo-type-1.webp", "Echo", "Typography")]),
    ("Osai Kekkudho", "The album's identity: typewriter lettering, a leaf-green centre label and a folded card. 2025.", [
        ("v31/ok/label-a.webp", "Osai Kekkudho", "Centre label, Side A"), ("v31/ok/card-front.webp", "Osai Kekkudho", "Digital imprint card"),
        ("v31/ok/card-inside.webp", "Osai Kekkudho", "Card, inside")]),
    ("Marks", "Each one starts from something the client already has: a sound, a place or a team.", [
        ("id/ttn.webp", "TTN Music", "Logo · 2026"), ("id/skratlabs.webp", "Skratlabs", "Logo · 2026"),
        ("id/8-ounces.webp", "8 Ounces", "Logo"),
        ("id/blink.webp", "Blink Fitness", "Logo · Manipal"), ("id/van-to-nirvana.webp", "Van to Nirvana", "Logo"),
        ("id/design-quotient.webp", "Design Quotient", "Logo")]),
    ("Print", "", [
        ("id/wandermile.webp", "Monsoon in Malabar", "Wandermile · 2026"), ("id/chinnanjiru.webp", "Chinnanjiru Kiliye", "Scorebook · Kalyani Nair · 2025"),
        ("id/supernuts.webp", "Supernuts", "Packaging")]),
]

PHOTO = [
    ("Project Kulam", "A band shoot in one day: the garden in daylight, then the studio under coloured lights. May 2022.", [
        ("ph/kulam-sdim7822.webp", "Project Kulam", "The band"), ("ph/kulam-dsc06392.webp", "Project Kulam", "Guitar"),
        ("ph/kulam-sdim7852.webp", "Project Kulam", "Drums, pink"), ("ph/kulam-dsc06492.webp", "Project Kulam", "Studio")]),
    ("DMT with DPT", "A workshop at Backyard Café.", [
        ("ph/dmt-dsc06745.webp", "DMT with DPT", "Backyard Café"), ("ph/dmt-dsc06904.webp", "DMT with DPT", "Facilitator"),
        ("ph/dmt-dsc06913.webp", "DMT with DPT", "Circle"), ("ph/dmt-dsc06756.webp", "DMT with DPT", "Group")]),
    ("Bayleaf and Asoka T", "Food and product creatives for The Pineapple Nation, 2021.", [
        ("ph/bayleaf-2.webp", "Bayleaf", "Mishti doi"), ("ph/bayleaf-3.webp", "Bayleaf", "Kathi rolls"), ("ph/bayleaf-7-2.webp", "Bayleaf", "Meals for two"),
        ("ph/bayleaf-5.webp", "Bayleaf", "Dining room"), ("ph/asoka-1.webp", "Asoka T", "Festive creative"), ("ph/asoka-2.webp", "Asoka T", ""), ("ph/asoka-3.webp", "Asoka T", "")]),
    ("Sruthi Kannath", "Fashion and product photographs.", [
        ("ph/sk-wildflower.webp", "Wildflower", "Sruthi Kannath"), ("ph/sk-burgundy.webp", "Burgundy", "Sruthi Kannath"),
        ("ph/sk-chandbali.webp", "Chandbali", "Sruthi Kannath"), ("ph/sk-cherry-pink.webp", "Cherry pink", "Sruthi Kannath"),
        ("ph/sk-mandala.webp", "Mandala", "Sruthi Kannath"), ("ph/sk-vine-herb.webp", "Vine herb", "Sruthi Kannath")]),
    ("Personal", "", [
        ("art/moon.webp", "Moon", ""), ("art/driftwood.webp", "Driftwood", "")]),
]

# id, title, line, groups
SECTIONS = [
    ("pg-illustration", "Illustration", "The sketchbook: places, characters and pattern.", ILLUSTRATION),
    ("pg-posters", "Posters", "Show posters, and the series I make for myself.", POSTERS),
    ("pg-covers", "Covers &amp; key art", "Album art, sleeves and release kits for musicians.", COVERS),
    ("pg-identity", "Identity &amp; print", "Logos, brands, design systems, packaging and print.", IDENTITY),
    ("pg-photo", "Photography", "Bands, workshops, food and products.", PHOTO),
]


def piece(src, title, meta, sec):
    w, h = wsize(src)
    r = w / h
    cap = f'<b>{title}</b>' + (f'<span>{meta}</span>' if meta else "")
    alt = title + (f", {meta}" if meta else "")
    return (f'<figure class="aw-i" style="--r:{r:.4f}" data-sec="{sec}">'
            f'<button type="button" class="aw-im" aria-label="Open {alt}"><img src="assets/img/{src}" alt="{alt}" loading="lazy" width="{w}" height="{h}"></button>'
            f'<figcaption>{cap}</figcaption></figure>')


def section(sid, title, line, groups):
    body = ""
    for name, gl, items in groups:
        head = f'<div class="aw-gh"><b>{name}</b>' + (f'<span>{gl}</span>' if gl else "") + "</div>"
        # A series that fits on one row fills the width (up to a tall cap); longer groups wrap at a set height.
        rs = sum(w / h for w, h in (wsize(s) for s, _, _ in items))
        gaps = 14 * (len(items) - 1)
        hfill = (1180 - gaps) / rs
        if rs * 300 + gaps <= 1180:
            hd = min(560, hfill)
            cls, sty = ("aw-row fill", f' style="--hd:{hd:.0f}px"') if hd < 560 else ("aw-row", ' style="--hd:560px"')
        else:
            cls, sty = "aw-row", ""
        body += f'<div class="aw-g rv">{head}<div class="{cls}"{sty}>' + "".join(piece(s, t, m, sid) for s, t, m in items) + "</div></div>"
    n = sum(len(g[2]) for g in groups)
    return (f'<section class="pg-sec aw" id="{sid}"><div class="wrap sec-h rv"><h2>{title}</h2><span class="k">{line}</span></div>'
            f'<div class="wrap">{body}</div></section>'), n


def count():
    return sum(len(g[2]) for _, _, _, gs in SECTIONS for g in gs)


# Clean names and one plain line for each shader in the live sets.
# (file, name, line, tag). The tag says what it was made for, from the file's own CREDIT field.
SHADERS = {
    "lightrefractions.fs": ("Light Refractions", "Crumpled-foil light for the acoustic sets.", "PK Live"),
    "ember-drift.fs": ("Ember Drift", "Embers rising through a warm, dark field.", "PK Live"),
    "more-waves.fs": ("More Waves", "Flowing lines, after a stage-screen animation.", ""),
    "movingwave1.fs": ("Moving Wave", "A rippling field of light.", ""),
    "melty-boi.fs": ("Melty Boi", "The whole frame slowly melts.", ""),
    "triangle_vj_shader.fs": ("Triangle VJ", "Morphing triangles for VJ sets.", ""),
    "i23.fs": ("Anemone", "Noise lines that sway like an anemone.", ""),
    "backlit-bloomfield.fs": ("Backlit Bloomfield", "A meadow of backlit blooms in the wind.", ""),
    "blurred-glow.fs": ("Blurred Glow", "Soft bokeh and light leaks.", "Resolume Wire"),
    "cyberpunk-sky.fs": ("Cyberpunk Sky", "A neon sun over a glowing grid.", ""),
    "drifting-orb.fs": ("Drifting Orb", "A glowing orb drifting through fog.", ""),
    "geometry-aerosol.fs": ("Geometry Aerosol", "Spray-paint grain over hard shapes.", "Resolume Wire"),
    "matrix.fs": ("Matrix", "Blocks switching on and off in a grid.", ""),
    "metry-blobs.fs": ("Metry Blobs", "A collage of gradient shapes.", "Resolume Wire"),
    "perlin-noise.fs": ("Perlin Noise", "A noise field you can tune by scale, speed and octaves.", "Resolume Wire"),
    "rectangular-noise.fs": ("Rectangular Noise", "Scanline glitch with RGB blocks.", "Resolume Wire"),
    "rounded-push.fs": ("Rounded Push", "Stacked gradients with a halftone.", "Resolume Wire"),
    "untitled-shader.fs": ("Starry Night", "A swirling night sky.", ""),
}
