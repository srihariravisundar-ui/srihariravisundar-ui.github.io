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


def show_caller(slug):
    S = []
    cues = [("01", "BRIEF", "—", "A screen for the person who calls the shots.", "When a concert is filmed, a spotter sits beside the camera director and calls shots from the music: a fill, a solo, a vocal entry. They have about a second to read the screen.", ""),
            ("02", "WHO", "spotter", "The spotter, the director, and whoever writes the show.", "The spotter listens and calls. The director needs the call early with the right player named. Whoever builds the show writes hundreds of cues and fixes them between songs.", ""),
            ("03", "CHALLENGE", "glance", "One second to read. Now, next, who.", "The top third shows only the current cue, the sound to listen for and the player to frame, at display size, with the next cue beside it. Everything else is reference and sized like it.", ""),
            ("04", "CHALLENGE", "notes", "Notes only when they matter.", "Each cue is one line. Only the current and next cues open to show the director's notes. The called player lights up on the stage plan; a player missing from the plan is listed as NOT ON PLOT, never dropped.", ""),
            ("05", "CHALLENGE", "hold", "Songs loop and stop off-script.", "Hold is a state, not a note. One key turns the cue and the player yellow, and it clears itself when the cue moves on. A stale hold can't exist.", "hold"),
            ("06", "CHALLENGE", "input", "One wrong keypress is a missed shot.", "Space is GO and can't fire twice. Keys stand down while you type a note. Close the laptop mid-set and the position, timer and hold come back.", ""),
            ("07", "CAVEAT", "offline", "Built for one operator.", "With no network there's no sync between devices. That's deliberate for reliability; two spotters would need two show files.", ""),
            ("08", "RESULT", "ireland", "The Ireland show, built and run in it.", "38 songs, 285 cues, 8 players, 7 configurable columns: section, ear trigger, targets, camera, shot, lighting, hold.", "")]
    S.append(sec(slug, "brief", "Facts", intro("I built this for the friends running our camera desk, so they always know what's coming next <em>with just a glance.</em>",
        [("Role", "Product design · front-end"), ("For", "Pradeep Kumar Live broadcasts"), ("When", "Sep – Oct 2026"), ("Stack", "React · TypeScript · Vite · Tailwind · Zustand"), ("Runs on", "One laptop, no network")])))
    S.append(sec(slug, "screen", "The screen", band("sc/go.webp", "", "live · demo show")))
    S.append(sec(slug, "cues", "Cue list", '<div class="cue-hint"><span><b>This case study is a cue list.</b> Scroll, or press <kbd>SPACE</kbd> to go to the next cue.</span><span data-cuepos>Q01 / 08</span></div><div class="cues" data-cues>'
        + "".join(f'<div class="cue{(" " + h) if h else ""}" data-q="{n}"><span class="no">{n}</span><span class="sec">{s}</span><div class="bd"><b>{t}</b><p>{p}</p></div><span class="tg">{tg}</span></div>' for n, s, tg, t, p, h in cues) + "</div>"))
    S.append(sec(slug, "results", "Results", '<div class="w pad">' + numrow([("285", "cues in the Ireland show"), ("38", "songs"), ("7", "configurable columns"), ("0", "network needed")]) + "</div>"))
    S.append(sec(slug, "gallery", "Screens", strip([("sc/vamp.webp", "Hold"), ("sc/standby.webp", "Standby")])))
    return S


def osai(slug):
    S = []
    S.append(sec(slug, "record", "The record", '<div class="rec"><div class="disc" style="--label:url(../img/ok/album-art.webp)" aria-hidden="true"></div><div class="w rv" style="padding-top:40px;padding-bottom:40px"><span class="lbl">Album · edition · platform</span><h3>Every record is also a key.</h3><p class="t">Pradeep Kumar\'s album on vinyl. Inside every sleeve is a card with a key that mints its owner a personal listening licence, so the record lives on their phone too.</p>'
        + ledger([("Role", "Art direction · album art · packaging · minting experience · site design"), ("Client", "Pradeep Kumar / Poorvaa"), ("Built with", "Zaytrics (development)"), ("Platform", "Internet Computer · IPFS · Shopify"), ("Live", '<a href="https://osaikekkudho.com" target="_blank" rel="noopener">osaikekkudho.com</a>')]) + "</div></div>"))
    A = [("A1", "The listener", "Mostly streams and has never used a crypto wallet, but wants the record to play on their phone too.", "who"),
         ("A2", "Session hosts", "Run listening sessions in cafés and studios, often without reliable Wi-Fi.", "who"),
         ("A3", "The label", "Needs numbered editions it can track across cities and sales channels.", "who"),
         ("A4", "Wallets scare people off", "Seed phrases and wallet apps lose most buyers at step one.", "challenge")]
    B = [("B1", "Passkeys, not seed phrases", "Sign in with a phone, Google or Apple. No wallet app to install.", "how"),
         ("B2", "The card is the manual", "Four steps printed inside the card next to that copy's own key, and the same steps as a swipe walkthrough on Instagram.", "how"),
         ("B3", "One key per copy", "Each card carries a QR code and a 6-digit key, generated per edition. Edition 2 runs from 501 to 1000.", "how"),
         ("B4", "Check-in without Wi-Fi", "A small offline tool loads the guest list, searches, checks people in and exports.", "how")]
    side = lambda name, rows: f'<div class="side"><h4>{name}</h4>' + "".join(f'<div class="trk rv"><span class="n">{n}</span><div><b>{t}</b><p>{p}</p></div><span class="d">{d}</span></div>' for n, t, p, d in rows) + "</div>"
    S.append(sec(slug, "sides", "Side A / B", '<div class="w pad" style="display:grid;gap:48px">' + side("Side A · The problem", A) + side("Side B · The answer", B) + "</div>"))
    S.append(sec(slug, "card", "The card", strip([("ok/card-outside.webp", "Imprint card, outside"), ("ok/card-inside.webp", "Inside: four steps and the copy's key")], "fit")))
    S.append(sec(slug, "flow", "The flow", '<div class="w pad">' + head("The flow", "From sleeve to phone in four steps.") + dg("""vinyl ─▶ gatefold ─▶ <i>digital imprint card</i>  (QR + 6-digit key)
                          │
                          ▼
         osaikekkudho.com/portal ─▶ sign in with a passkey
                          │
                          ▼
              <i>mint</i> · one per copy · not transferable
                          │
                          ▼
                  the album plays on any device""") + "</div>"))
    S.append(sec(slug, "phones", "Walkthrough", strip([("ok/site-2.webp", "Site on mobile"), ("ok/mint-1.webp", "Walkthrough, slide 1"), ("ok/mint-5.webp", "Keep your identity number"), ("ok/site-1.webp", "FAQ")])))
    S.append(sec(slug, "caveats", "Caveats", '<div class="w pad">' + head("Caveats", "Little details that mattered.") + '<div style="height:28px"></div>' + notes([
        ("A licence, not a collectible.", "The imprint is soulbound: it stays with its owner and can't be resold, so it's about listening, not flipping."),
        ("Keep your identity number.", "New buyers have to save their Internet Identity number; the walkthrough has a slide just for that."),
        ("Two systems, one purchase.", "Shopify handles the sale and shipping; the Internet Computer site handles the licence. The card ties them together.")]) + "</div>"))
    S.append(sec(slug, "results", "Results", '<div class="w" style="padding-bottom:96px">' + numrow([("488", "Edition 1 copies placed by 25 Sep 2025"), ("273", "sold online"), ("167", "sold at listening sessions"), ("5", "regions with sessions")]) + '<div style="height:48px"></div>' + credits([("Pradeep Kumar", "artist"), ("Poorvaa", "label"), ("Zaytrics", "development"), ("Internet Computer", "platform")]) + "</div>"))
    S.append(sec(slug, "sessions", "Sessions", band("ok/sessions.webp", head("Listening sessions", "Chennai, Bengaluru, Canada, Australia, Singapore–Malaysia."), "from 12 Jul 2025")))
    S.append(sec(slug, "art", "Artwork", mosaic([("ok/centre-label.webp", "Centre labels, A and B", "t"), ("ok/art-1.webp", "Campaign art", "t"), ("ok/album-art.webp", "Album art", "w")])))
    return S


def payday(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Many companies already had basic HR software but still needed payroll, without moving to a full service platform. <em>PayDay is that payroll: white-labelled, and built to work beside the HCM they already use.</em>",
        [("Role", "Senior UI/UX designer · led a small design team"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"), ("Platforms", "Web · tablet · mobile"),
         ("Scope", "Name and logo · research · flows · information architecture · roles and access · pay run · design system"),
         ("Built on", '<a href="https://minimals.cc/" target="_blank" rel="noopener">Minimal UI</a>, an MUI kit, with our own components'),
         ("Status", "White-labelled. The payroll is live for B2B clients in a customised format."),
         ("Site", '<a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>. It has grown into a bigger HR suite since; this page covers my work up to May 2025.')])))
    S.append(sec(slug, "business", "The business", '<div class="w pad">' + head("The business", "Payroll on its own, beside the HR system they already have.",
        "Our clients already kept their people records in basic HCM software. What they lacked was payroll, and they didn't want a full service platform to get it. "
        "So PayDay had to carry another company's name, and fit in beside software it didn't own.") + '<div style="height:28px"></div>' + notes([
        ("Research before screens.", "I studied how payroll is already done: Darwinbox's app, 4iApps' own Oracle-based systems, and other competitors. I mapped Darwinbox's whole menu structure before drawing ours."),
        ("Workflows before layouts.", "The payroll workflow, the product flow and the task flows for every input were mapped in FigJam first, decision points included."),
        ("Every client brings its own rules.", "Each client sets up its legislations, payroll definitions, elements and tables before the first run. So every setup module works the same way: a list, then add, edit and delete in the same places.")]) + "</div>"))
    S.append(sec(slug, "roles", "Roles", '<div class="w pad">' + head("Who does what", "Four roles, each with its own keys.",
        "Payroll touches salaries, bank details and tax, so not everyone should see or change everything. Access is built from roles. Each role gets a set of menus, "
        "and every item in a menu has its own level: full access, create, edit, delete or read only.") + '<div style="height:28px"></div>' + ledger([
        ("Super Admin", "Full control of the system, user accounts and settings."), ("Admin", "Employee records, payroll processing and compliance."),
        ("Finance Manager", "Financial transactions and payroll accuracy."), ("Analyst", "Payroll data, reports and insights.")])
        + '<p class="t" style="margin-top:22px">Each user also gets a start date for their access and their own security PIN. One person can hold more than one role.</p></div>'))
    S.append(sec(slug, "run", "The run", '<div class="w pad">' + head("The pay run", "Payroll only works in order.",
        "Back pay from earlier months is settled before the run. The run has to finish before the money is split into bank transfers, cheques and cash. "
        "And all of it is signed off before anyone is paid. It's a highly sequential model, so the run is step-based, and it passes several authorisations before it's submitted and run.")
        + dg("""<i>retro pay</i>   ─▶ <i>pay run</i>   ─▶ <i>pre-payment</i>    ─▶ <i>approval</i>
│              │            │                 │
back pay       every        split into bank   authorised
settled first  employee     transfer, cheque  before anything
               calculated   and cash          is paid""")
        + '<div style="height:40px"></div>' + notes([
        ("A stepper, after an accordion.", "In October 2024 I drew the run both ways. An accordion lets you open any section in any order. A stepper shows all four stages in a line and marks the ones that are done. The model is strictly sequential, so the stepper won."),
        ("Check the money before it moves.", "Before anyone asks for sign-off, the pre-payment screen shows the whole pay-out and how it splits into bank transfers, cheques and cash. Rollback sits right beside Request Authorization."),
        ("The country comes first.", "Payroll rules change at the border. So every run starts by picking a legislation, and the country sits in the header with its flag.")]) + "</div>"))
    S.append(sec(slug, "dashboard", "Dashboard", '<div class="light"><div class="w pad" style="padding-bottom:40px">' + head("The dashboard", "Start with what's due.",
        "The dashboard answers a payroll admin's first questions, in order: which runs are due, how much money each one moves, and whose pay has changed.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("pd/payday-2.webp", "PayDay dashboard, demo data") + '</figure></div></div><div class="w" style="padding-top:28px;padding-bottom:40px"><div class="anno rv">'
        '<div><b>Runs, by kind</b><span>Regular monthly, final settlement and off-cycle runs each get a card with their status, period and pay date.</span></div>'
        '<div><b>Money, then people</b><span>Each card shows gross, deductions and net pay, then the headcount: processed, new hires, exits and holds.</span></div>'
        '<div><b>The date that matters</b><span>The next payday is pinned above the calendar, with the six most common jobs one click away.</span></div></div></div>'
        '<div class="w" style="padding-bottom:40px">' + head("Records", "Hundreds of rows, still readable.", "Attendance, loans and advances share one table pattern: search, filters and export on top, status tabs with live counts, and a dense mode for long lists.") + '</div>'
        '<div class="screens rv" style="grid-template-columns:1fr 1fr;display:grid">' + f'<figure>{img("pd/payday-3.webp", "Loans and advances, demo data")}</figure><figure>{img("pd/payday-1.webp", "Attendance, demo data")}</figure>' + '</div><div style="height:80px"></div></div>'))
    S.append(sec(slug, "team", "Team", '<div class="w pad">' + head("How we worked", "Rough work to approved, one page at a time.",
        "Every module moved through the same four Figma pages: rough work, work in progress, for approval, then approved and pushed. "
        "Approved modules carried a dated task flow: every screen, and where each one leads.")
        + '<div style="height:28px"></div>' + ledger([("14 Oct 2024", "The pay run drawn as an accordion and as a stepper, side by side"),
            ("15 Oct", "The stepper refined: the flow's name on the card, View summary as a second button beside Finalize"),
            ("21–23 Oct", "A new round of the flow each day"), ("11 Nov", "Versions 2.2 and 2.3"), ("12 Nov", "Version 2.4 finalised and approved, with its task flow")]) + "</div>"))
    S.append(sec(slug, "system", "System", '<div class="w pad">' + head("Design system", "Minimal UI, made ours.",
        "We built PayDay on Minimal UI, a paid kit for MUI. We picked it because it was easy to use and easy to customise, so we could reuse its templates from one module to the next. On top of it we built our own components.")
        + '<div style="height:28px"></div>' + notes([
        ("One table pattern everywhere.", "Search, filters, export, status tabs and density work the same way in every list."),
        ("Status you can spot.", "Approved, open, closed and rejected each keep one chip colour across the app.")]) + "</div>"))
    S.append(payday_launch(slug))
    S.append(sec(slug, "outcome", "Outcome", '<div class="w pad">' + head("Where it is now", "Still white-label, already paying people.",
        "PayDay is still a white-label product. Its payroll is live for B2B clients, in a customised format.") + "</div>"))
    return S


def simple(slug, say, rows, extra=""):
    return [sec(slug, "brief", "Brief", intro(say, rows) + extra)]


def scroller(items):
    # tall website captures shown in a browser-height window; hover or tap scrolls the page
    return '<div class="scroller rv">' + "".join(
        f'<figure><div class="win"><img src="assets/img/{s}" alt="{c}" loading="lazy"></div><figcaption><b>{c}</b><span>{d}</span></figcaption></figure>' for s, c, d in items) + "</div>"


def outreach(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "When a flood hits, help exists. Volunteers, NGOs and doctors are ready, but the people who need them can't find them. <em>OutReach connects the two.</em>",
        [("Type", "UI/UX study · mobile app concept"), ("Role", "Research · IA · wireframes · UI"), ("Users", "Ages 16 – 65, seeking help or offering it"), ("Context", "Chennai floods, Turkey–Syria earthquake appeal")])))
    S.append(sec(slug, "problem", "Problem", band("or/brief.webp", head("Problem statement", "Connect people in a disaster with people who can help.", "Information spreads slowly in a disaster, and preparedness is low. Government relief plans exist, but local people are a faster, extra channel if someone organises them."))))
    S.append(sec(slug, "users", "Users &amp; goals", '<div class="w pad">' + head("Who it serves", "Two kinds of people, one screen.") + '<div style="height:28px"></div>' + notes([
        ("People who need help", "Report an emergency, find relief nearby and get clear instructions for the situation they're in."),
        ("People who want to help", "Volunteer, donate to a live campaign or join a relief movement in their area."),
        ("Everyone, offline too", "Emergency numbers and guides must still work with no mobile data or weak signal.")]) + "</div>"))
    S.append(sec(slug, "research", "Research", split("or/research.webp", head("Research", "First, I looked at what already exists.", "I reviewed apps doing parts of this job, including 112 India, Shakthi and Red Cross, to see what each user group could and couldn't do in them. None of them put news, volunteering and help requests in one place."), fit=True)))
    S.append(sec(slug, "structure", "Structure", '<div class="w pad" style="padding-bottom:40px">' + head("Site map", "Three doors from the home screen.", "News, Seek help and Volunteer / Donate. Every emergency action is at most two taps from home.") + "</div>" + '<div class="sheetimg rv"><img src="assets/img/or/sitemap.webp" alt="OutReach site map" loading="lazy"></div>'))
    S.append(sec(slug, "wireframes", "Wireframes", '<div class="sheetimg rv"><img src="assets/img/or/wireframes.webp" alt="OutReach wireframes" loading="lazy"></div>'))
    S.append(sec(slug, "system", "System", split("or/guidelines.webp", head("Look &amp; feel", "Calm colours for a stressful moment.", "Dark teal and pale goldenrod keep contrast high without alarm-red everywhere. Raleway for type, and a node-and-links mark for people connecting."), flip=True, fit=True)))
    S.append(sec(slug, "screens", "Screens", '<div class="sheetimg rv"><img src="assets/img/or/renders.webp" alt="OutReach app screens" loading="lazy"></div>'))
    return S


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


def covers(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Album covers, release kits and posters. <em>Each one tries to say what the music or the event feels like before anyone presses play.</em>",
        [("Role", "Art direction · illustration · design"), ("For", "Independent musicians, bands, events"), ("Includes", "Covers, launch slides, social kits, poster series")])))
    S.append(sec(slug, "bhor", "Bhor Bhaye", split("cov/bhor-bhaye.webp", head("Journey with Janani · release kit", "One photo, a whole launch.", "Cover, coming-soon, intro and end-credit slides and social handles, all cut from one dark portrait so the release reads as one thing everywhere."))))
    S.append(sec(slug, "covers", "Covers", mosaic([("cov/dharma.webp", "Dharma", ""), ("cov/mayamma.webp", "Mayamma", ""), ("cov/gajananam.webp", "Gajananam", ""), ("cov/frozen-banana.webp", "Frozen Banana", ""), ("cov/mayamma-2.webp", "Mayamma · alt", ""), ("cov/bhor-bhaye-soon.webp", "Bhor Bhaye · coming soon", "")])))
    S.append(sec(slug, "posters", "Posters", '<div class="w pad" style="padding-bottom:40px">' + head("Posters", "I like making them in series.", "Fluid 0.01–0.03, Hanging On / Severed Ties, and the Pooch insect pair were each made as sets that hang together.") + "</div>"
        + mosaic([("cov/fluid-1.webp", "Fluid 0.01", ""), ("cov/fluid-2.webp", "Fluid 0.02", ""), ("cov/fluid-3.webp", "Fluid 0.03", ""), ("cov/hanging-on.webp", "Hanging On", ""), ("cov/severed-ties.webp", "Severed Ties", ""), ("cov/vandu.webp", "Vandu", ""),
                  ("cov/vettukili.webp", "Vettukili", ""), ("cov/wim-hof.webp", "The Wim Hof Method", ""), ("cov/invasion.webp", "Invasion", ""), ("cov/lettieri.webp", "Mark Lettieri in conversation", ""), ("cov/deathtroll.webp", "Death troll", "")])))
    return S


def photography(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Band shoots, workshops, food and fashion. <em>Photography is where I learnt to light a subject and wait for the moment.</em>",
        [("Role", "Photography · creative direction · social creatives"), ("Clients", "Bayleaf · Asoka T · Sruthi Kannath · TPN"), ("When", "2022 –")])))
    S.append(sec(slug, "kulam", "Project Kulam", band("ph/kulam-sdim7822.webp", head("Project Kulam · May 2022", "A band, a garden and a studio, in one day.", "Outdoors in the grass in daylight, then inside under coloured practicals for each player."), "Band shoot")
        + mosaic([("ph/kulam-dsc06392.webp", "Guitar", ""), ("ph/kulam-sdim7662.webp", "The garden", ""), ("ph/kulam-sdim7722.webp", "From above", ""), ("ph/kulam-sdim7852.webp", "Drums, pink", ""), ("ph/kulam-sdim7884.webp", "Drums", ""), ("ph/kulam-dsc06492.webp", "Studio", ""),
                  ("ph/kulam-sdim7864.webp", "Drums, amber", ""), ("ph/kulam-dsc06521.webp", "Studio guitar", ""), ("ph/kulam-sdim7887.webp", "Drums, blue", "")])))
    S.append(sec(slug, "dmt", "Workshop", strip([("ph/dmt-dsc06745.webp", "DMT with DPT · Backyard Café"), ("ph/dmt-dsc06904.webp", "Facilitator"), ("ph/dmt-dsc06913.webp", "Circle"), ("ph/dmt-dsc06756.webp", "Group")])))
    S.append(sec(slug, "food", "Bayleaf", '<div class="w pad" style="padding-bottom:40px">' + head("Bayleaf · social creatives", "Food you can almost smell.") + "</div>"
        + mosaic([("ph/bayleaf-2.webp", "Mishti doi", ""), ("ph/bayleaf-3.webp", "Kathi rolls", ""), ("ph/bayleaf-4.webp", "Loyalty", ""), ("ph/bayleaf-7-2.webp", "Meals for two", ""), ("ph/bayleaf-5.webp", "Dining room", "")])))
    S.append(sec(slug, "products", "Products", mosaic([("ph/sk-wildflower.webp", "Sruthi Kannath · Wildflower blouse", ""), ("ph/sk-burgundy.webp", "Burgundy", ""), ("ph/sk-chandbali.webp", "Chandbali", ""), ("ph/sk-cherry-pink.webp", "Cherry pink", ""), ("ph/sk-mandala.webp", "Mandala", ""), ("ph/sk-vine-herb.webp", "Vine herb", ""),
                  ("ph/asoka-1.webp", "Asoka T · festive creative", ""), ("ph/asoka-2.webp", "Asoka T", ""), ("ph/asoka-3.webp", "Asoka T", "")])))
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


def payday_launch(slug):
    return sec(slug, "launch", "Launch", '<div class="w pad">' + head("Launch", "A name, a logo, and a brochure.", "I named the product PayDay and drew its logo. For the sales team I designed a four-page brochure: what PayDay does, who it's for, and the modules, in the same visual language as the app.")
        + '</div>' + flow([(f"pd/brochure-{i}.webp", t) for i, t in enumerate(["Cover", "What PayDay does", "Modules", "Back cover"], 1)]) + '<div style="height:80px"></div>')


def osai_flow(slug):
    steps = ["The walkthrough: minting your digital imprint", "Go to osaikekkudho.com and open Portal", "Connect a wallet", "Sign in with Internet Identity, using a passkey",
             "Save your identity number", "Scan the card's QR code, or type its 6-digit key", "Mint the digital imprint", "Minted. The album now plays anywhere",
             "Open Internet Identity settings", "Write down your recovery phrase"]
    return sec(slug, "flow", "Mint flow", '<div class="w pad">' + head("The flow, screen by screen", "Ten steps, written for someone who has never minted anything.",
        "This walkthrough went out with the card and on social media. Every screen says one thing to do, in the same words as the button you press.")
        + '</div>' + flow([(f"ok/mintflow-{i}.webp", t) for i, t in enumerate(steps, 1)]) + '<div style="height:80px"></div>')


def beacon(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Beacon helps people in the US form a company online. They had a website template to start from; <em>my job was to make it their own and design the form people fill in after they pay.</em>",
        [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "May – June 2025"), ("Scope", "Website UI · information architecture · formation module"), ("Delivered", "Figma file for all pages, PDF of design decisions, handoff notes")])))
    S.append(sec(slug, "goals", "Goals", '<div class="w pad">' + head("Goals", "What the redesign had to do.") + '<div style="height:28px"></div>' + notes([
        ("Make the template theirs.", "A new palette and refined components, without losing what already worked in the template."),
        ("Easier to read and use.", "Accessibility and clarity first: contrast, hierarchy, plain labels."),
        ("Design the formation module.", "The forms people complete after buying, so the hardest step of the journey feels short."),
        ("One system across every page.", "30-plus pages built from the same parts.")]) + "</div>"))
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    t = '<div class="smap rv">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"
    S.append(sec(slug, "map", "Site map", '<div class="w pad">' + head("Structure first", "Every page, mapped before any screen.", "The main menu has four sections. Guides are grouped by where the founder is: planning, growing or running the business.") + t + "</div>"))
    S.append(sec(slug, "home", "Home page", '<div class="w pad" style="padding-bottom:28px">' + head("Home page", "Start a business from the first screen.", "Entity type and state sit right in the hero with one button, so the first action is the real one. The four-step process, proof from customers and the packages follow in the order people ask about them.")
        + '</div><div class="w bc-scr">' + scroller([("bc/home.webp", "Home · final layout", "1440 px · scroll inside the frame")]) + '</div><div style="height:40px"></div>'))
    S.append(sec(slug, "process", "Process", '<div class="w pad">' + head("How it ran", "Four phases, two to three weeks.") + '<div style="height:28px"></div>' + notes([
        ("Adapt and prototype.", "Palette, components and layouts applied to the template."),
        ("Interaction and refinement.", "Menus, states and responsive behaviour."),
        ("Formation module.", "Form pages and their interactions."),
        ("Final refinements.", "Up to three review rounds on the main pages, then handoff.")]) + "</div>"))
    return S


def phones(items, cls=""):
    # one or two phone screens side by side, each with a caption; tap opens the lightbox
    return f'<div class="phs {cls} rv">' + "".join(f'<figure><div class="fi">{img(s, c)}</div><figcaption>{c}</figcaption></figure>' for s, c in items) + "</div>"


def tp(slug, sid, label, lbl, title, text, shots, flip=False, extra=""):
    # text beside phone screens; the screens carry the story
    tx = f'<div class="tx">{head(lbl, title, text)}{extra}</div>'
    n = {1: "", 2: " two", 3: " three"}.get(len(shots), "")
    return sec(slug, sid, label, f'<div class="w pad"><div class="tp{" flip" if flip else ""}">{tx}{phones(shots, n.strip())}</div></div>')


def breakthroughs(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Breakthroughs is Antano &amp; Harini's app for the people on their coaching programmes. <em>Version 3 is a UI redesign built around where each person is right now: what's next, where to be, and when it's their turn.</em>",
        [("Role", "UI/UX designer · UI redesign and interactive prototypes"), ("Company", "Antano &amp; Harini"), ("When", "At Antano &amp; Harini, 2022–24"), ("Platform", "Mobile app"),
         ("Covers", "Home · journey planner · programme stages · walk-in clinic · stage chat · notifications")])))
    S.append(tp(slug, "home", "Home", "The home", "The home follows the programme.",
        "A tag under your photo shows the mode the app is in: Preparation, Priority or Event. In Event Mode the live programme takes over the top of the home, "
        "with its snippets and the newest video. Your current stage and your place in the queue sit just above the tab bar.",
        [("bt/home.webp", "Home in Event Mode. Participants' photos blurred.")]))
    S.append(tp(slug, "journey", "Journey", "Plan your journey", "One question per programme.",
        "Upcoming programmes sit on the home as cards, and each card asks one thing: are you coming? A programme that runs in several cities lists each city and its dates with its own answer, "
        "plus “Not attending any”. Once you answer, the card says so and lets you change your mind. The dates carry a note that they may still move.",
        [("bt/journey.webp", "Plan Your Journey Ahead")], flip=True))
    S.append(tp(slug, "stages", "Stages", "Programme stages", "Always one next step.",
        "Each programme is a line of stages. The top shows where you are: what's done, what's now and what comes next. Below it, one card says what has to happen before you can move on, "
        "with one button to do it. Help, Support and Stage Chat sit on the same screen, so nobody has to leave it to ask.",
        [("bt/stages.webp", "uP! Diagnostics &amp; Implementation"), ("bt/consent.webp", "Walk-In Clinic, before the first step")]))
    S.append(tp(slug, "day", "On the day", "On the day", "Your place in the queue, on your phone.",
        "At the event, the stage card turns into your queue position. The people running the session, the specialists and the queue admin, can talk to you in Stage Chat, "
        "and a notification tells you when the next session starts and how to get ready for it.",
        [("bt/queue.webp", "In Diagnostics: queue position"), ("bt/chat.webp", "Stage Chat"), ("bt/notify.webp", "A notification for the next session")], flip=True))
    S.append(tp(slug, "clinic", "Walk-in clinic", "Walk-in clinic", "Book a slot in three choices.",
        "The walk-in clinic has its own short flow: pick the appointment, the date and a morning or evening slot. A consent form comes before anything else, "
        "and leaving halfway warns you that you'd have to start the pre-process again.",
        [("bt/clinic.webp", "Book your appointment")]))
    S.append(sec(slug, "notes", "Notes", '<div class="w pad">' + head("What holds it together", "Four rules, every screen.") + '<div style="height:28px"></div>' + notes([
        ("One next step.", "Every stage names the one thing to do before the next, with a single button for it."),
        ("Help where you are.", "Stage Chat, Help and Support live on the stage screen itself."),
        ("Say what leaving costs.", "Exiting a form mid-way tells you it restarts your pre-process, and Resume is the main button."),
        ("Dates can move.", "Programme dates carry a note that they're tentative, and an answer can be reverted.")]) + "</div>"))
    return S


def handdy(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Handdy tracks time and productivity for teams. <em>I redesigned it module by module, so a person can see their own week and a manager can see the whole team, on the same screens.</em>",
        [("Role", "UI/UX designer · redesign"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app"),
         ("Covers", "Insights · time and attendance · monitoring · productivity · manage · classification · settings")])))
    S.append(sec(slug, "insights", "Insights", '<div class="light"><div class="w pad" style="padding-bottom:40px">' + head("Insights", "Four numbers first.",
        "The dashboard opens on the week: total time worked, productive and unproductive hours, and productivity, each with its change from the week before. Everything under it explains those four numbers.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/insights.webp", "Insights, Me") + '</figure></div></div><div class="w" style="padding-top:28px;padding-bottom:80px"><div class="anno rv">'
        '<div><b>Me or Team</b><span>Every module has the same switch. You see your own data; a manager flips the same screen to the team.</span></div>'
        '<div><b>Day by day</b><span>Productive, unproductive and neutral time for each day of the week, side by side.</span></div>'
        '<div><b>Where the time went</b><span>Keystrokes, websites visited, top applications, and screenshots at the bottom.</span></div></div></div></div>'))
    S.append(sec(slug, "time", "Time", '<div class="w pad" style="padding-bottom:40px">' + head("Time and attendance", "One table, three zooms.",
        "Timesheets open by day, week or month, consolidated or detailed. The detailed day lays each person's work out as blocks on a timeline; hover one to see the client, task, type, start and end. "
        "Team, user and business unit filters sit on top, with export on every table.") + '</div><div class="w"><div class="screens two rv">'
        + f'<figure>{img("hd/timesheet-day.webp", "Timesheets, team, detailed day. Names blurred.")}<figcaption>Team · detailed day</figcaption></figure><figure>{img("hd/timesheet-week.webp", "Timesheets, team, week. Names blurred.")}<figcaption>Team · week</figcaption></figure>'
        + '</div></div>'))
    S.append(sec(slug, "today", "Today", '<div class="w pad" style="padding-bottom:40px">' + head("Who is working today", "Everyone's status, against their shift.",
        "Each person shows up as on time, early or late for their shift, and as online, offline, idle or logged in. Colour carries the status, and the word is always there too.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/working-today.webp", "Who is working today. Names blurred.") + '<figcaption>Who is working today</figcaption></figure></div></div>'))
    S.append(sec(slug, "classify", "Classification", '<div class="w pad" style="padding-bottom:40px">' + head("Productivity classification", "The company decides what counts.",
        "Before any of it can be measured, someone has to say which apps and websites count as work. Admins mark each one productive, unproductive, neutral or unclassified, by business unit, with categories and a default.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/classification.webp", "Productivity classification. Names blurred.") + '<figcaption>Applications and websites</figcaption></figure></div></div>'))
    S.append(sec(slug, "map", "Structure", '<div class="w pad">' + head("Structure", "Eight modules, one sidebar.", "The sidebar holds the modules; tabs along the top hold the pages inside each one.") + '<div style="height:28px"></div>' + ledger([
        ("Insights", "Me · Team"), ("Time", "Timesheets · Attendance · Who is working today · Project tracker · Task tracker"),
        ("Monitoring", "Applications · Websites · Keystroke and mouse · File transfer · Screenshots · Geolocation · USB device log"),
        ("Productivity", "Applications · Websites · Categories"), ("Manage", "Teams · Clients · Projects · Tasks · Shift · Schedule"),
        ("Classify", "Applications and websites · Categories · Default classification"), ("Leave", "Leave management"), ("Settings", "General settings")])
        + '<p class="t" style="margin-top:22px;color:var(--mid)">Names in these screens are blurred.</p></div>'))
    return S
