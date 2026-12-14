"""Bespoke case studies. Each project gets a structure drawn from what it is."""

def img(src, alt=""): return f'<img src="assets/img/{src}" alt="{alt}" loading="lazy">'
def fig(src, cap, cls=""): return f'<figure class="{cls}">{img(src, cap)}<figcaption>{cap}</figcaption></figure>'
def strip(items, cls=""): return f'<div class="strip {cls} rv">' + "".join(fig(s, c) for s, c in items) + "</div>"
def mosaic(items):
    # pack into rows that always add up to six columns, so there are never holes
    pats = [(4, 2), (2, 2, 2), (3, 3), (2, 4), (2, 2, 2)]
    out, i, r = [], 0, 0
    while i < len(items):
        if "f" in items[i][2].split():
            out.append((items[i], 6, "f")); i += 1; continue
        left = len(items) - i
        p = pats[r % len(pats)]; r += 1
        if left < len(p) or (left - len(p)) == 1 and len(p) == 2:
            p = {1: (6,), 2: (3, 3), 3: (2, 2, 2)}.get(min(left, 3)) if left <= 3 else p
        for span in p:
            if i >= len(items): break
            out.append((items[i], span, "")); i += 1
    h = ""
    for (s, c, k), span, f in out:
        fit = " fit" if "fit" in k.split() else ""
        h += f'<figure class="c{span}{fit}{" f" if f else ""}">{img(s)}<figcaption>{c}</figcaption></figure>'
    return '<div class="mosaic rv">' + h + "</div>"
def ledger(rows): return '<dl class="ledger rv">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"
def numrow(rows): return '<div class="numrow rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in rows) + "</div>"
def notes(rows): return '<div class="notes rv">' + "".join(f'<div><span class="n">NOTE {i+1:02d}</span><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(rows)) + "</div>"
def credits(rows): return '<p class="credits rv">' + " · ".join(f"<b>{n}</b> {r}" for n, r in rows) + "</p>"
def dg(t): return f'<div class="dg2 rv"><pre>{t}</pre></div>'
def intro(say, rows): return f'<div class="w intro2"><p class="say rv">{say}</p>{ledger(rows)}</div>'
def head(lbl, title, text=""):
    t = f'<p class="t">{text}</p>' if text else ""
    return f'<div class="rv"><span class="lbl">{lbl}</span><h3>{title}</h3>{t}</div>'
def sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="{cls}" id="{slug}-{sid}">{html}</section>')
def band(src, inner, cap=""):
    c = f'<span class="cap">{cap}</span>' if cap else ""
    return f'<div class="band">{img(src)}{c}<div class="w rv">{inner}</div></div>'
def split(src, inner, flip=False, fit=False):
    return f'<div class="split{" flip" if flip else ""}"><div class="im{" fit" if fit else ""}">{img(src)}</div><div class="tx rv">{inner}</div></div>'


def show(slug, sid, label, no, date, city, venue, cover, did, story, gallery, mos=False, light=False):
    """One chapter per show: a full-bleed photo, what I did there, then the pictures."""
    inner = (f'<div class="rv"><span class="lbl">Show {no} · {date}</span><h3>{city}</h3><p class="venue">{venue}</p>'
             f'<p class="did">{did}</p><p class="t">{story}</p></div>')
    pics = mosaic(gallery) if mos else strip(gallery)
    top = f'<div class="split showsplit"><div class="im fit">{img(cover)}</div><div class="tx">{inner}</div></div>' if light else band(cover, inner)
    return sec(slug, sid, label, top + pics)


def pk_live(slug):
    S = []
    S.append(sec(slug, "brief", "Hello", intro(
        "I've been part of Pradeep Kumar's live team since May 2025. I started on live visuals at his band shows, and when the acoustic set began that November, "
        "I started designing a new stage for each show. <em>Every hall and every line-up needed something different, so no two of these look the same.</em>",
        [("What I do", "Live visuals · stage design · show artwork"), ("With", "Pradeep Kumar and the band · Poorvaa Productions"), ("Since", "May 2025"),
         ("Shows here", "Bengaluru · Coimbatore · Singapore · Kuala Lumpur · Chennai · Europe tour"), ("Tools", "SketchUp · AutoCAD · Resolume · TouchOSC · Affinity · paint")])))
    stops = [
        ("01", "1 Nov 2025", "Bengaluru", "Prestige Centre for Performing Arts", "pk/blr-red.webp", "Six hand-painted panels for the first acoustic show", "bengaluru"),
        ("02", "17 Jan 2026", "Coimbatore", "PSG Convention Centre", "pk/cbe-feed.webp", "Live visuals with a camera feed, on a stage by Phase Four Architects", "coimbatore"),
        ("03", "11 Jul 2026", "Singapore", "Star Theatre", "pk/sg-art-1.webp", "Seven panels in CMYK line art", "singapore"),
        ("04", "Jul 2026", "Kuala Lumpur", "KLCC Plenary Hall", "pk/kl-front.webp", "A stage for a full orchestra and the band", "kualalumpur"),
        ("05", "20 Sep 2026", "Chennai", "The Music Academy", "pk/chn-banner.webp", "Nine backlit panels at home", "chennai"),
        ("06", "Oct 2026", "Europe tour", "Switzerland · France · Germany · Ireland · Netherlands", "pk/eu-de-2.webp", "A stage that packs into luggage", "europe"),
        ("07", "31 Oct 2026", "Amsterdam", "PK Trio", "pk/trio-ams.webp", "Live visuals for the trio", "trio"),
    ]
    tour = '<div class="tour">' + "".join(
        f'<a class="stop rv" href="#{slug}" data-to="#{slug}-{sid}" style="--img:url(../img/{im})"><span class="cd">{no}<span>{d}</span></span><span class="vn">{city}<span>{venue}</span></span><span class="ds">{txt}</span></a>'
        for no, d, city, venue, im, txt, sid in stops) + "</div>"
    S.append(sec(slug, "shows", "The shows", '<div class="w pad" style="padding-bottom:40px">' + head("The shows", "Seven stops so far.", "Tap a show to jump to it.") + "</div>" + tour))
    S.append(show(slug, "bengaluru", "Bengaluru", "01", "1 Nov 2025", "Bengaluru", "Prestige Centre for Performing Arts · Pradeep Kumar Unplugged",
        "pk/blr-red.webp", "Stage design · panel art · posters and campaign",
        "This was the first acoustic show, with seven musicians and no harmonium yet. I made six panels, 6 × 3 ft each, and painted the loops on them by hand on the floor at home. "
        "On stage they stood behind the band and took on each lighting colour, red, blue and violet. I also drew the line art used on the posters and the sold-out post.",
        [("pk/blr-painting.webp", "Painting the panels"), ("pk/blr-panels-up.webp", "All six, standing"), ("pk/blr-model.webp", "SketchUp model"), ("pk/blr-stage-blue.webp", "Soundcheck"), ("pk/blr-poster.webp", "Poster")]))
    S.append(show(slug, "coimbatore", "Coimbatore", "02", "17 Jan 2026", "Coimbatore", "PSG Convention Centre",
        "pk/cbe-feed.webp", "Live visuals · posters and band carousel",
        "Phase Four Architects designed the stage for this one. My part was the screen behind the band: I ran ISF shaders in Resolume and mixed them with a live camera feed on the projector, "
        "so the audience could see faces and hands up close with the visuals moving around them. I also made the posters, standees and the band introduction carousel.",
        [("pk/cbe-lit.webp", "The hall, lit"), ("pk/cbe-kalyani.webp", "Kalyani Nair"), ("pk/cbe-laxman.webp", "Laxman Arvind"), ("pk/cbe-rahul.webp", "Rahul Vanamali"), ("pk/cbe-poster.webp", "Poster")]))
    S.append(show(slug, "singapore", "Singapore", "03", "11 Jul 2026", "Singapore", "Star Theatre · with 1st Bench Productions",
        "pk/sg-art-1.webp", "Stage design · panel art · drawings for the theatre · campaign art",
        "For Singapore I designed seven panels with dense CMYK line art, which became the look of the whole campaign too, from the artist intro posters to the ticketing banners. "
        "The theatre got a full drawing set: plan, elevations and a lighting plot.",
        [("pk/sg-elev.webp", "Seven panels, elevation"), ("pk/sg-iso.webp", "Stage model"), ("pk/sg-art-2.webp", "Panel art"), ("pk/sg-poster.webp", "Poster"), ("pk/sg-intro.webp", "Artist intro")]))
    S.append(show(slug, "kualalumpur", "Kuala Lumpur", "04", "Jul 2026", "Kuala Lumpur", "KLCC Plenary Hall",
        "pk/kl-plot.webp", "Stage design for the orchestra and artists",
        "Kuala Lumpur had a full orchestra on stage with the band. I worked out the risers and sections so every player could see the conductor and Pradeep, "
        "and tried several layouts in 3D before we picked one.",
        [("pk/kl-front.webp", "Front view"), ("pk/kl-risers.webp", "Riser sizes"), ("pk/kl-front2.webp", "Another option"), ("pk/kul-opt1.webp", "First option")], light=True))
    S.append(show(slug, "chennai", "Chennai", "05", "20 Sep 2026", "Chennai", "The Music Academy · An Eclectic Ensemble Experience",
        "pk/chn-banner.webp", "Stage design · panel art · posters, lanyards and signage",
        "A home show. Nine panels, 0.9 × 1.8 m, painted in acrylic on Gada cloth and lit from behind with a batten light under each one. "
        "The instrument drawings from the panels carried on into the posters, the crew lanyards and the seating signs.",
        [("pk/chn-front.webp", "Stage plot"), ("pk/chn-top.webp", "From above"), ("pk/chn-poster.webp", "Poster"), ("pk/chn-lanyard.webp", "Lanyard")]))
    S.append(sec(slug, "europe", "Europe tour",
        band("pk/eu-de-2.webp", '<div class="rv"><span class="lbl">Show 06 · October 2026</span><h3>Europe tour</h3><p class="venue">Switzerland · France · Germany · Ireland · Netherlands</p>'
             '<p class="did">Stage design for the whole tour · panel art · tour posters · cue lists</p>'
             '<p class="t">The panels had to travel with us by plane and by road, so I redesigned the frames. Each one is six hinged 0.9 m pieces that fold into a single bundle and lock together on site. '
             'For Europe I painted a forest, and in Dublin we ran the show from my Show Caller cue screen.</p></div>')
        + split("pk/eur-painting-3.webp", head("Made to travel", "Six pieces, one bundle.", "We built and tested everything in Chennai before we left, so the stage looked the same every night instead of depending on what each city could rent.")
            + '<div class="fold rv" data-fold aria-hidden="true">' + "".join(f'<i style="--k:{k}"></i>' for k in range(6)) + '</div><div class="fold-cap"><span>5.4 m frame</span><span>→ 0.9 m bundle</span></div>', flip=True)
        + mosaic([("pk/eu-ch-2.webp", "Switzerland", ""), ("pk/eu-de-1.webp", "Germany, soundcheck", ""), ("pk/eu-concert.webp", "Germany, 17 Oct", ""), ("pk/eu-de-3.webp", "Forest panels", ""), ("pk/eu-painting.webp", "Painting the forest", ""), ("pk/eu-dublin-screen.webp", "Dublin screen art", ""),
                  ("pk/eu-ch-1.webp", "Switzerland, under the lights", ""), ("pk/eu-poster.webp", "Tour poster", ""), ("pk/eu-panelart.webp", "Panel art", "")])))
    S.append(show(slug, "trio", "PK Trio", "07", "31 Oct 2026", "PK Trio", "Amsterdam",
        "pk/trio-ams.webp", "Live visuals",
        "The last show of the tour was the trio, and I went back to where I started: playing live visuals. I used PK Final, the instrument I built in Resolume and played from an iPad. "
        "There's a playable version of it in its own case study.",
        [("pk/trio-ipad.webp", "The iPad layout"), ("rig/demo-1.webp", "PK Final"), ("rig/demo-3.webp", "PK Final")]))
    S.append(sec(slug, "thanks", "Thanks", '<div class="w pad" style="padding-bottom:96px">' + head("Thank you", "Made with a lot of people.") + '<div style="height:28px"></div>'
        + credits([("Pradeep Kumar", ""), ("Kalyani Nair", ""), ("Ashwin Suresh", ""), ("Tapass Naresh", ""), ("Rithu Vysakh", ""), ("Rahul Vanamali", ""), ("Satyajeet Sanju", ""), ("Laxman Arvind", ""), ("Amrit Kishan", ""), ("Jhanu Chanthar", "")])
        + '<div style="height:20px"></div>' + credits([("Poorvaa Productions", "producer"), ("Phase Four Architects", "Coimbatore stage"), ("1st Bench Productions", "Singapore")]) + "</div>"))
    return S


def pk_final(slug, demo):
    S = []
    S.append(sec(slug, "play", "Play it", '<div class="w" style="padding-top:72px;padding-bottom:28px">' + head("Play it", "The instrument, in your browser.", "Rebuilt from the tour's glyph atlas. Pick a look and a palette, push the faders, tap the tempo. On stage the same controls drive a shader in Resolume from an iPad.") + "</div>" + demo))
    S.append(sec(slug, "brief", "Brief", intro(
        "I wanted the visuals to listen to the band instead of running on a timeline. <em>So I wrote them in code and play them live, like one more instrument on stage.</em>",
        [("Role", "Design · shader code · control layout · live operation"), ("Client", "Pradeep Kumar Live"), ("Stack", "Resolume Arena · ISF / GLSL · TouchOSC · MIDI"), ("Hardware", "iPad · Akai APC mini · MIDI Mix"), ("Scale", "2,538-line shader · 153 inputs · 125 controls")])))
    pages = [("PERFORM", "who it's for", "The operator stands at the side of the stage, in the dark, eyes on the band.", "<b>Big targets, found by feel.</b> Twelve one-tap looks, and the most-used faders on the first page."),
             ("COLOUR", "challenge", "Pre-rendered clips repeat; the band never plays a song the same way twice.", "<b>One generative shader.</b> Everything is a parameter, so any look turns into any other without a cut. Sixteen palettes blend into each other."),
             ("MOTION", "challenge", "A live set needs dozens of controls, but there's no time to look down.", "<b>Presets on top, faders underneath.</b> A look sets the whole mood; energy, density, speed, size, trails and glow still work on top of it."),
             ("ATMOS", "challenge", "If something goes wrong, the screen has to go dark instantly.", "<b>Blackout and master never move.</b> They sit on page one, always in the same place."),
             ("CUES", "challenge", "Every venue has a different laptop and setup.", "<b>Five-minute setup.</b> A fixed effect name and a shipped MIDI preset turn setup into a short checklist."),
             ("SHAPES", "caveat", "The iPad only sends; it never listens back.", "<b>Fewer ways to fail,</b> at a cost: when a look changes automatically, its button doesn't light up.")]
    S.append(sec(slug, "pages", "The pages", '<div class="w pad">' + head("Eight pages, 125 controls", "Each page answers one problem.") + '<div style="height:30px"></div><div class="pages">' + "".join(f'<div class="page rv"><span class="pn">{p}<span>{k}</span></span><span class="q">{q}</span><span class="a">{a}</span></div>' for p, k, q, a in pages) + "</div></div>"))
    S.append(sec(slug, "frames", "Frames", strip([("rig/demo-2.webp", "KALEIDO · EMBER"), ("rig/demo-3.webp", "STORM · OCEAN"), ("rig/demo-4.webp", "SWIRL · VIOLET")])))
    S.append(sec(slug, "versions", "Versions", split("rig/ipad-layout.webp", head("Iteration", "Thirteen versions to get here.", "Arena 1–7 were shader-only. V2 and V3 added the iPad layout and a mapping sheet for every control. The trio shows got their own layouts. FINAL merged it all into one shader with eight pages, used across the European tour.")
        + dg("Arena 1–7 ──▶ V2 ──▶ V3 ──▶ Trio v1–3 ──▶ <i>FINAL</i>"), fit=True)))
    S.append(sec(slug, "results", "Results", '<div class="w pad">' + numrow([("125", "mapped controls"), ("2,538", "lines of shader"), ("12 / 16", "looks / palettes"), ("5 min", "venue setup")]) + '<div style="height:48px"></div>' + credits([("Pradeep Kumar Live", "band"), ("Resolume Arena", "media server"), ("TouchOSC", "control surface")]) + "</div>"))
    S.append(sec(slug, "atlas", "The atlas", band("rig/atlas.webp", head("Source", "Hand-drawn marks, played by code.", "The shader scatters glyphs from the tour artwork's atlas, so the screen and the posters belong together."), "glyph atlas")))
    return S


def scroller(items):
    # tall website captures shown in a browser-height window; hover or tap scrolls the page
    return '<div class="scroller rv">' + "".join(
        f'<figure><div class="win"><img src="assets/img/{s}" alt="{c}" loading="lazy"></div><figcaption><b>{c}</b><span>{d}</span></figcaption></figure>' for s, c, d in items) + "</div>"


def architecture(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "I trained and worked as an architect before I moved to screens. <em>I still start every project the same way: the place, the people, and how they move through it.</em>",
        [("Training", "B.Arch"), ("Work", "Masterplans, institutional buildings, interiors"), ("With", "Transform Architects · Svaksha Architects · Forum"), ("Tools", "SketchUp · Lumion · AutoCAD")])))
    S.append(sec(slug, "wellness", "Wellness centre", band("arch/wcc-lake.webp", head("Wellness community centre · Transform Architects", "A campus you walk, not drive.", "Pavilions, pools, an amphitheatre and cottages spread through existing trees, tied together by shaded paths."), "Masterplan")
        + mosaic([("arch/wcc-aerial.webp", "Aerial", ""), ("arch/wcc-approach.webp", "Approach to the pavilion", ""), ("arch/wcc-amphi.webp", "Amphitheatre", ""), ("arch/wcc-pavilion.webp", "Pavilion on the water", ""), ("arch/wcc-path.webp", "Shaded walk", ""), ("arch/wcc-pergola.webp", "Pergola court", ""), ("arch/wcc-entry.webp", "Entry", ""), ("arch/wcc-cottages.webp", "Cottages", ""), ("arch/wcc-site.webp", "Site", "")])))
    S.append(sec(slug, "school", "School", split("arch/gn-view.webp", head("School extension · Velachery, Chennai", "Add classrooms without losing the courtyard.", "A proposed block for Guru Nanak Matriculation Higher Secondary School, wrapped along the existing building so the open courtyard and play ground stay.")) +
        strip([("arch/gn-site.webp", "Site plan"), ("arch/gn-plan.webp", "Typical floor"), ("arch/gn-class.webp", "40-seater classroom")], "fit")))
    S.append(sec(slug, "cafe", "Reading café", split("arch/rc-plan.webp", head("Reading café · Hadiqa, Manipal", "Quiet corners on a sloping site.", "A café for reading, planned around small seating nooks and the garden edge."), flip=True, fit=True)
        + strip([("arch/rc-sections.webp", "Sections"), ("arch/rc-long.webp", "Long section")], "fit")))
    S.append(sec(slug, "home", "Residence", '<div class="w pad" style="padding-bottom:40px">' + head("Residence interiors · Svaksha Architects", "Warm light, quiet storage.") + "</div>"
        + mosaic([("arch/res-liv1.webp", "Living", ""), ("arch/res-kit02.webp", "Kitchen", ""), ("arch/res-mb1.webp", "Master bedroom", ""), ("arch/res-liv3.webp", "Living", ""), ("arch/res-livdin01.webp", "Dining", ""), ("arch/res-gb1.webp", "Guest bedroom", "")])))
    return S


def antano_harini(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Several coaching programmes, each with its own launch, website and live event. <em>One recognisable family across all of them, and pages that move people to the next step.</em>",
        [("Role", "UX designer · creative director"), ("Since", "2022"), ("Web", "Funnel and landing pages for CTD, Launch Your Legacy and lead magnets"), ("App", "Interactive prototypes for Breakthroughs"), ("Events", "Collateral for live programmes")])))
    S.append(sec(slug, "funnels", "Funnels", '<div class="w pad" style="padding-bottom:40px">' + head("Funnels", "Long pages, one decision.", "Each page answers one doubt per section, repeats the same call to action and ends on the price. Hover a page to scroll it.") + "</div>"
        + scroller([("ah/antano-harini-com.webp", "antanoharini.com", "Main site"), ("ah/ctd-assurance.webp", "CTD Assurance", "Programme sales page"), ("ah/ctd-march-23.webp", "CTD · March 2023", "Live event funnel"),
                    ("ah/fastrack-legacy.webp", "Fastrack Legacy", "Launch Your Legacy"), ("ah/sleep-deep-lm.webp", "Sleep Deep", "Lead magnet"), ("ah/embedded-commands.webp", "Embedded Commands", "Lead magnet"), ("ah/antano-solar.webp", "Antano Solar", "Landing page")])))
    return S


def flow(items):
    # a real sequence: numbered screens in order, scrolls sideways
    return '<div class="flow rv">' + "".join(
        f'<figure><div class="fi">{img(s, c)}</div><figcaption><span class="n">{i+1:02d}</span>{c}</figcaption></figure>' for i, (s, c) in enumerate(items)) + "</div>"

