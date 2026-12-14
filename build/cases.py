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


def chain(cols, cls=""):
    # columns read left to right, each step leading to the next
    n = len(cols)
    return (f'<div class="smap chain {cls} rv" style="--n:{n}">' + "".join(
        f'<div class="sm-col"><b>{t}{"<i>→</i>" if i < n - 1 else ""}</b>' + "".join(f"<span>{x}</span>" for x in xs) + "</div>" for i, (t, xs) in enumerate(cols)) + "</div>")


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


def pay_run():
    """The pay run, rebuilt: the stepper that shipped, and the accordion it beat."""
    steps = [("Retro pay", "Back pay first", "Pay owed from earlier months is settled before this month's run, so the run starts from the right numbers.",
              '<div class="pr-rows"><div><span>Arrears found</span><b>12 employees</b></div><div><span>Months covered</span><b>Aug – Sep</b></div><div><span>Status</span><b class="ok">Settled into this run</b></div></div>'),
             ("Pay run", "Everyone, calculated", "Every employee's gross pay, deductions and net pay is calculated for the period.",
              '<div class="pr-rows"><div><span>Employees processed</span><b>248 / 248</b></div><div><span>New hires · exits · holds</span><b>6 · 2 · 1</b></div><div><span>Status</span><b class="ok">Run complete</b></div></div>'),
             ("Pre-payment", "Check the money before it moves", "The whole pay-out, split the way it will leave: bank transfer, cheque and cash. If anything looks wrong, roll back.",
              '<div class="pr-split"><div style="--v:86"><span>Bank transfer</span><b>86%</b></div><div style="--v:9"><span>Cheque</span><b>9%</b></div><div style="--v:5"><span>Cash</span><b>5%</b></div></div>'
              '<div class="pr-btns"><button type="button" class="pr-ghost" data-rollback>Rollback</button><button type="button" class="pr-main" data-next>Request Authorization</button></div>'),
             ("Approval", "Signed off, then paid", "Nothing is paid until the run is authorised. Once it is, the results come back as cards.",
              '<div class="pr-rows"><div><span>Authorisations</span><b>2 of 2</b></div><div><span>Status</span><b class="ok">Approved · ready to pay</b></div></div>')]
    lis = "".join(f'<li><button type="button" data-go="{i}"><i>{i+1}</i>{t}</button></li>' for i, (t, _, _, _) in enumerate(steps))
    panes = "".join(f'<div class="pr-pane" data-pane="{i}"><b>{h}</b><p>{d}</p>{body}</div>' for i, (_, h, d, body) in enumerate(steps))
    acc = "".join(f'<details class="pr-acc"{" open" if i == 0 else ""} data-acc="{i}"><summary><i>{i+1}</i>{t}</summary><div><p>{d}</p><p class="pr-warn" hidden>This needs {steps[i-1][0].lower() if i else ""} to finish first. An accordion lets you open it anyway.</p></div></details>'
                  for i, (t, _, d, _) in enumerate(steps))
    return (f'<div class="pr rv" data-payrun>'
            f'<div class="pr-top"><span class="k">Pay run · regular monthly · demo</span>'
            f'<div class="pr-mode" role="tablist"><button type="button" class="on" data-mode="step" aria-pressed="true">Stepper · shipped</button><button type="button" data-mode="acc" aria-pressed="false">Accordion · rejected</button></div></div>'
            f'<div class="pr-step"><ol class="pr-steps">{lis}</ol>{panes}'
            f'<div class="pr-nav"><button type="button" class="pr-ghost" data-prev>Back</button><span class="pr-pos"></span><button type="button" class="pr-main" data-next>Finalize &amp; continue</button></div></div>'
            f'<div class="pr-accs" hidden>{acc}</div></div>')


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
        + '<p class="t" style="margin-top:22px">Each user also gets a start date for their access and their own security PIN. One person can hold more than one role.</p>'
        + '<div style="height:36px"></div>' + head("How access is built", "From one menu entry up to a person.")
        + chain([("Functions", ["What the app can do"]), ("Menu entries", ["Each one set to full access, create, edit, delete or read only"]),
                 ("Menus", ["Entries grouped the way the app shows them"]), ("Roles", ["A set of menus, with a request group and a business group"]),
                 ("Users", ["Start and end dates", "A security PIN", "One or more roles"])]) + "</div>"))
    S.append(sec(slug, "run", "The run", '<div class="w pad">' + head("The pay run", "Payroll only works in order.",
        "Back pay from earlier months is settled before the run. The run has to finish before the money is split into bank transfers, cheques and cash. "
        "And all of it is signed off before anyone is paid. It's a highly sequential model, so the run is step-based, and it passes several authorisations before it's submitted and run.")
        + pay_run() + "<p class=\"k\" style=\"margin-top:14px\">A rebuild of the run with demo figures. Switch to the accordion to see the version I didn't ship.</p>"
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


def bt_post():
    # the app's core post, rebuilt in HTML (the participant's name left out)
    return ('<div class="btp rv" aria-label="A breakthrough post, rebuilt">'
            '<div class="btp-h"><span class="btp-av">A</span><div><b>A participant</b><em>Breakthrough</em></div><span class="btp-t">Visible · 1 hour ago</span></div>'
            '<div class="btp-old"><span>Old pattern</span><p>Not able to explain things properly to anyone.</p></div>'
            '<div class="btp-new"><span>New behaviour</span><p>With patience, I explained something to a student, with a metaphor that came to me in the flow.</p></div>'
            '<div class="btp-f"><span>16 likes</span><span>16 comments</span></div></div>')


def breakthroughs(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Breakthroughs is the app for people on Antano &amp; Harini's programmes. It does two jobs at once: it's a feed where participants share what changed for them, "
        "and a guide that walks each person through a programme, before, during and after the event. <em>Version 3 is my redesign, and it's the app that's live today.</em>",
        [("Role", "UI/UX designer · v3 redesign and interactive prototypes"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"),
         ("Status", "Live. The app runs on this design, with small updates since.")])))
    S.append(sec(slug, "post", "The post", '<div class="w pad"><div class="tp">' + '<div class="tx">' + head("The product", "Named after its one post.",
        "A breakthrough post has two parts: the old pattern someone lived with, and the new behaviour that replaced it. Every post is a small before and after, in the participant's own words, "
        "and the feed fills with them during a programme. Achievements and the community's event photos share the same feed. The tab bar holds the rest: Explore, Solar Voice, EI Flix and Journal.")
        + '</div><div class="btp-wrap">' + bt_post() + '<p class="k" style="margin-top:14px">The post format, rebuilt. Name left out.</p></div></div></div>'))
    modes = chain([("Preparation mode", ["Before the event", "Videos to prepare with", "Plan your journey: one answer per programme and city"]),
                   ("Event mode", ["At the event", "The live programme takes over the top", "Your stage and your place in the queue"]),
                   ("Walk-In Clinic", ["Its own short flow", "The consent form first", "Then the appointment, date and time of day"])])
    S.append(sec(slug, "modes", "Modes", '<div class="w pad">' + head("The idea", "The app changes with where you are in the programme.",
        "The same person needs different things a month before an event, on the day, and at a clinic. So the app has modes. A chip under your name says which one it's in, "
        "and the home rearranges itself around it. Nobody has to dig for today's task.") + modes + "</div>"))
    S.append(tp(slug, "home", "Event mode", "Event mode", "On the day, the programme comes first.",
        "In Event mode the live programme takes over the top of the home, with its snippets and the newest video. Your current stage and your place in the queue sit just above the tab bar.",
        [("bt/home.webp", "Home in Event mode. Participants' photos blurred.")]))
    S.append(tp(slug, "journey", "Before", "Preparation mode", "One question per programme: are you coming?",
        "Upcoming programmes sit on the home as cards, and each card asks one thing. A programme that runs in several cities lists each city with its dates and its own answer, "
        "plus “Not attending any”. Once you answer, the card says so and lets you change your mind. The dates carry a note that they may still move.",
        [("bt/journey.webp", "Plan Your Journey Ahead")], flip=True))
    S.append(tp(slug, "stages", "Stages", "At the event", "Always one next step, with one button.",
        "Each programme is a line of stages: done, now and next. Below it, one card says what has to happen before you can move on, such as a self-evaluation or a consent form, with one button to do it. "
        "Help, Support and Stage Chat sit on the same screen, so nobody has to leave it to ask.",
        [("bt/stages.webp", "uP! Diagnostics &amp; Implementation"), ("bt/consent.webp", "A form to finish before the next step")]))
    S.append(tp(slug, "day", "Your turn", "At the event", "Your place in the queue, on your phone.",
        "During diagnostics, the stage card turns into your queue position. The specialists and the queue admin can reach you in Stage Chat, "
        "and a notification tells you when your session starts and how to get ready for it.",
        [("bt/queue.webp", "Queue position"), ("bt/chat.webp", "Stage Chat"), ("bt/notify.webp", "Ready for consultation")], flip=True))
    S.append(tp(slug, "clinic", "Clinic", "Walk-in clinic", "Consent first, then three choices.",
        "The walk-in clinic has its own short flow. The consent form comes before anything else. Then you pick the appointment, the date and a morning or evening slot. "
        "Leave halfway and the app tells you plainly that you'd have to start the pre-process again.",
        [("bt/clinic.webp", "Book your appointment")]))
    S.append(sec(slug, "notes", "Rules", '<div class="w pad">' + head("What holds it together", "Four rules on every screen.") + '<div style="height:28px"></div>' + notes([
        ("One next step.", "Every stage names the one thing to do before the next, with a single button for it."),
        ("Help where you are.", "Stage Chat, Help and Support live on the stage screen itself."),
        ("Say what leaving costs.", "Exiting a form mid-way tells you it restarts your pre-process, and Resume is the main button."),
        ("Dates can move.", "Programme dates carry a note that they're tentative, and any answer can be changed.")]) + "</div>"))
    return S


def handdy(slug):
    """Handdy: what the product is, what was wrong, and the four changes that fixed it."""
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "Handdy records how a company's working day is spent: hours, attendance, the apps and websites people use. The web app is where all of that gets read. "
        "<em>It had grown into a sprawl of separate pages, and people struggled to find what they came for. I reorganised it into eight modules and redesigned each one around the few things people actually open it for.</em>",
        [("Role", "UI/UX designer · full redesign of the web app"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app, fed by Handdy's desktop tracker and mobile app"),
         ("Status", "Live. Handdy runs on this design today, with small updates since.")])))
    sysd = dg(
        "  desktop tracker                  mobile app\n"
        "  apps · websites · keystrokes     geofenced check-in\n"
        "  and mouse · screenshots          and location\n"
        "           │                             │\n"
        "           └──────────────┬──────────────┘\n"
        "                          ▼\n"
        "                     web app  ← where it's read\n"
        "           ┌──────────────┴──────────────┐\n"
        "          Me                           Team\n"
        "   my day, my week,              everyone, against\n"
        "   my productivity               their shift and projects")
    S.append(sec(slug, "product", "The product", '<div class="w pad">' + head("The product", "One record of the working day, read two ways.",
        "Handdy's desktop tracker and mobile app collect the data. The web app turns it into timesheets, attendance and productivity. "
        "The same screens serve two people: someone checking their own week, and a manager looking across a team. So every module got one switch at the top, Me or Team, "
        "instead of separate pages for each.") + sysd + "</div>"))
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    smap = '<div class="smap hd-map rv">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    S.append(sec(slug, "order", "Order", '<div class="w pad">' + head("01 · Find your way", "Too many pages, so everything got a place.",
        "The old app grew page by page, with no order to it. I grouped every feature into eight modules in one sidebar. Inside a module, its pages sit as tabs along the top, "
        "with one filter bar for team, person, time zone and dates. Two clicks reach any page, and you always know which module you're in.") + smap + "</div>"))
    S.append(sec(slug, "insights", "Essentials", '<div class="light"><div class="w pad" style="padding-bottom:40px">' + head("02 · Essentials first", "Four big numbers, then the detail.",
        "Insights opens on the week in four numbers: time worked, productive hours, unproductive hours and productivity, each with its change from last week. "
        "They're set large and bold, so the answer is there before you read anything else. Everything below explains them: day by day, then the apps, websites and screenshots behind the hours.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/insights.webp", "Insights, Me") + '<figcaption>Insights · Me</figcaption></figure></div></div><div style="height:80px"></div></div>'))
    S.append(sec(slug, "timesheet", "Timesheets", '<div class="w pad" style="padding-bottom:40px">' + head("03 · Timesheets as a timeline", "A day you can read at a glance.",
        "Timesheets went through the most rounds: around ten versions of the week view alone. The first filled every block with colour and printed the project, client and task inside each one. "
        "It was loud and hard to scan. Version by version, the blocks got quieter: a thin coloured edge for the kind of time, details on hover, weekends marked as week off, and daily totals for work and break hours under every column. "
        "The final timesheet opens by day, week or month, as a summary or in detail.")
        + '</div><div class="w"><div class="screens two rv">'
        + f'<figure>{img("hd/timesheet-day.webp", "Timesheets, team, detailed day. Names blurred.")}<figcaption>Team · detailed day</figcaption></figure><figure>{img("hd/timesheet-week.webp", "Timesheets, team, week. Names blurred.")}<figcaption>Team · week</figcaption></figure>'
        + '</div></div>'))
    S.append(sec(slug, "today", "Team", '<div class="w pad" style="padding-bottom:40px">' + head("04 · The team, live", "Who's in, measured against their own shift.",
        "Each person shows as on time, early or late for their own shift, and as online, offline, idle or logged in. "
        "Colour carries the status, and the word is always written next to it, so it reads without colour too.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/working-today.webp", "Who is working today. Names blurred.") + '<figcaption>Who is working today</figcaption></figure></div></div>'))
    S.append(sec(slug, "classify", "Classification", '<div class="w pad" style="padding-bottom:40px">' + head("The rule behind the numbers", "The company decides what counts as work.",
        "Productive and unproductive only mean something once someone defines them. Admins mark every app and website as productive, unproductive, neutral or unclassified, per business unit, with categories and a default. "
        "It has its own module, so the rules stay in plain sight.")
        + '</div><div class="w"><div class="screens rv"><figure>' + img("hd/classification.webp", "Productivity classification. Names blurred.") + '<figcaption>Applications and websites</figcaption></figure></div></div>'
        + '<div class="w" style="padding-top:28px;padding-bottom:90px"><p class="t" style="color:var(--mid);margin:0">Names in these screens are blurred. Client names are kept off this page.</p></div>'))
    return S
