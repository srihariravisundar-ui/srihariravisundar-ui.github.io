"""Yaali portfolio v18 — black, app-like.  python3 build.py <out_dir>
Writes index.html (GitHub Pages) and page.html (claude.ai preview body)."""
import sys, os, re

OUT = sys.argv[1]
EMAIL = "srihariravisundar@gmail.com"

def gal(*items):
    out = '<div class="gal rv">'
    for src, cap, cls in items:
        out += f'<figure class="{cls}"><img loading="lazy" src="assets/img/{src}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'
    return out + "</div>"

def dg(t): return f'<div class="dg rv"><pre>{t}</pre></div>'

P = []

def project(slug, title, kind, year, acc, cover, one, facts, users, chals, cavs, nums, team, gallery="", extra_sections=()):
    """facts: [(k,v)], users: [(who, need)], chals: [(problem, solution)], cavs: [(title, text)], nums: [(n, label)], team: [(name, role)]"""
    P.append(dict(slug=slug, title=title, kind=kind, year=year, acc=acc, cover=cover, one=one))
    secs = []
    secs.append(("glance", "At a glance", '<dl class="facts rv">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts) + "</dl>"))
    for sid, name, html in extra_sections[:1] if extra_sections and extra_sections[0][0] == "play" else []:
        secs.append((sid, name, html))
    if users:
        secs.append(("users", "Who it's for", '<div class="users rv">' + "".join(f'<div class="user"><div class="who"><i>{i+1}</i>{w}</div><p>{n}</p></div>' for i, (w, n) in enumerate(users)) + "</div>"))
    if chals:
        secs.append(("challenges", "Challenges", '<div class="chal">' + "".join(f'<div class="ch rv"><div class="p"><b>Challenge {i+1:02d}</b><p>{p}</p></div><div class="ar">→</div><div class="s"><b>How</b><p>{s}</p></div></div>' for i, (p, s) in enumerate(chals)) + "</div>"))
    for sid, name, html in extra_sections:
        if sid != "play": secs.append((sid, name, html))
    if cavs:
        secs.append(("caveats", "Caveats", '<ul class="cav rv">' + "".join(f"<li><div><b>{a}</b><span>{b}</span></div></li>" for a, b in cavs) + "</ul>"))
    if nums:
        secs.append(("results", "Results", '<div class="nums rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>"))
    if team:
        secs.append(("team", "Worked with", '<div class="team rv">' + "".join(f"<span>{n}<i>{r}</i></span>" for n, r in team) + "</div>"))
    if gallery:
        secs.append(("gallery", "Gallery", gallery))
    nav = "".join(f'<a href="#{slug}" data-to="#{slug}-{sid}">{name}</a>' for sid, name, _ in secs)
    body = "".join(f'<section class="c-sec wrap" id="{slug}-{sid}"><div class="k">{name}</div>{html}</section>' for sid, name, html in secs)
    cov = f'<img src="assets/img/{cover}" alt="">' if cover else ""
    return f'''<article class="case" id="{slug}" data-title="{title}" data-acc="{acc}" aria-label="{title} case study">
<header class="c-cover{'' if cover else ' gen'}">{cov}<div class="wrap"><span class="k">{kind} · {year}</span><h1>{title}</h1><p class="one">{one}</p></div></header>
<nav class="c-nav" aria-label="Sections"><div class="wrap">{nav}</div><div class="prog"></div></nav>
{body}
{{NEXT}}
</article>'''

from cases import *
from live import osai2, outreach2
C = []
DEMO = """<div class="pkf rv" data-pkfinal data-atlas="assets/img/rig/atlas.webp">
  <div class="scr"><canvas aria-label="Generative glyph visuals"></canvas><span class="live"><i></i>LIVE</span></div>
  <div class="pad">
    <div><p class="k">Looks</p><div class="grid" data-looks></div></div>
    <div><p class="k">Colour</p><div class="pals" data-pals></div><p class="pname" data-pname></p></div>
    <div><p class="k">Faders</p><div class="faders">
      <label class="fd"><input type="range" min="0" max="100" data-f="energy" aria-label="Energy"><span>ENERGY</span></label>
      <label class="fd"><input type="range" min="0" max="100" data-f="density" aria-label="Density"><span>DENSITY</span></label>
      <label class="fd"><input type="range" min="0" max="100" data-f="speed" aria-label="Speed"><span>SPEED</span></label>
      <label class="fd"><input type="range" min="0" max="100" data-f="size" aria-label="Size"><span>SIZE</span></label>
      <label class="fd"><input type="range" min="0" max="100" data-f="trails" aria-label="Trails"><span>TRAILS</span></label>
      <label class="fd"><input type="range" min="0" max="100" data-f="glow" aria-label="Glow"><span>GLOW</span></label>
    </div></div>
    <div class="acts"><button type="button" data-tap>TAP</button><button type="button" data-burst>BURST</button><button type="button" class="bo" data-bo aria-pressed="false">BLACKOUT</button></div>
    <p class="note">Look and palette names match the show. Colours and motion are a close approximation of the stage version.</p>
  </div>
</div>"""

def shell(slug, title, kind, year, acc, cover, one, sections):
    P.append(dict(slug=slug, title=title, kind=kind, year=year, acc=acc, cover=cover, one=one))
    nav = "".join(f'<a href="#{slug}" data-to="#{slug}-{sid}">{label}</a>' for sid, label, _ in sections)
    body = "".join(h for _, _, h in sections)
    cov = f'<img src="assets/img/{cover}" alt="">' if cover else ""
    return f'''<article class="case cz" id="{slug}" data-title="{title}" data-acc="{acc}" aria-label="{title} case study">
<header class="c-cover{'' if cover else ' gen'}">{cov}<div class="wrap"><span class="k">{kind} · {year}</span><h1>{title}</h1><p class="one">{one}</p></div></header>
<nav class="c-nav" aria-label="Sections"><div class="wrap">{nav}</div><div class="prog"></div></nav>
{body}
{{NEXT}}
</article>'''

C.append(shell("pk-live", "Pradeep Kumar Live", "Stage system", "2025–26", "#e8742c", "pk/blr-red.webp", "Live visuals and a new stage for every show, from Bengaluru to a tour across Europe.", pk_live("pk-live")))
C.append(shell("pk-final", "PK Final", "Live visual instrument", "2025–26", "#19a7ce", "rig/demo-1.webp", "Visuals behind a band, written in code and played live from an iPad.", pk_final("pk-final", DEMO)))
C.append(shell("show-caller", "Show Caller", "Cue software", "2026", "#ff3d00", "sc/go.webp", "A cue screen I built so our camera team always knows what's next.", show_caller("show-caller")))
C.append(shell("osai-kekkudho", "Osai Kekkudho", "Album · edition · platform", "2025–26", "#8fae1b", "ok/album-art.webp", "A vinyl edition where every copy carries its owner's listening licence.", osai2("osai-kekkudho")))
C.append(shell("payday", "PayDay", "Product · SaaS", "2024–25", "#2f6bff", "pd/cover.webp", "White-label payroll for companies that already have an HR system.", payday("payday")))
C.append(shell("outreach", "OutReach", "UX study · app concept", "Study", "#d9e59a", "or/cover.webp", "An emergency-response app that connects people in a disaster with people who can help.", outreach2("outreach")))
C.append(shell("handdy", "Handdy", "Product · SaaS", "2024", "#ff8a00", "hd/cover.webp", "A redesign of time and productivity tracking software, for people and the teams they work in.", handdy("handdy")))
C.append(shell("breakthroughs", "Breakthroughs", "Mobile app · UI redesign", "2022–24", "#e0408f", "bt/cover.webp", "Antano &amp; Harini's coaching app, redesigned around each participant's next step.", breakthroughs("breakthroughs")))
C.append(shell("antano-harini", "Antano &amp; Harini", "Web · app · live events", "2022–", "#ff5fa2", "ah/ctd-march-23.webp", "Funnel websites, an app prototype and live-event collateral across several coaching programmes.", antano_harini("antano-harini")))
C.append(shell("beacon", "Beacon Inc", "Website · UX", "2025", "#2fbf8a", "bc/cover.webp", "A company-formation website, from site map to the form people fill in after they pay.", beacon("beacon")))
C.append(shell("architecture", "Architecture", "Buildings · interiors", "Before UX", "#c9a46a", "arch/wcc-aerial.webp", "Masterplans, a school extension, a reading café and home interiors, from my years as an architect.", architecture("architecture")))
C.append(shell("identities", "Identities", "Identity · print", "2024–26", "#e0a100", "id/ttn.webp", "Marks and print for musicians, sport and travel.",
    [sec("identities", "brief", "Brief", intro("Each mark starts from something the client already has, <em>a sound, a place or a team,</em> and draws it.", [("Role", "Design · illustration"), ("When", "2024 – 2026"), ("Clients", "Skratlabs · TTN Music · Bangalore Maharanis · Wandermile · Indian Choral Ensemble · Maalavika Sundar · 8 Ounces · Blink Fitness · Supernuts")])),
     sec("identities", "work", "Work", mosaic([("id/ttn.webp", "TTN Music · 2026", "w"), ("id/skratlabs.webp", "Skratlabs · 2026", "t fit"), ("id/maharanis.webp", "Bangalore Maharanis · 2025", "fit"), ("id/wandermile.webp", "Monsoon in Malabar · Wandermile · 2026", "t"), ("id/poti-poster.webp", "Poti · key art · 2024", ""), ("id/chinnanjiru.webp", "Chinnanjiru Kiliye · scorebook · 2025", ""), ("id/poti-credits.webp", "Poti · end credits", "f"), ("id/8-ounces.webp", "8 Ounces", ""), ("id/blink.webp", "Blink Fitness · Manipal", "fit"), ("id/van-to-nirvana.webp", "Van to Nirvana", ""), ("id/design-quotient.webp", "Design Quotient", ""), ("id/supernuts.webp", "Supernuts · packaging", "")]))]))
C.append(shell("covers", "Covers &amp; posters", "Album art · posters", "2020–", "#ff7a3d", "cov/mayamma.webp", "Album covers, release kits and poster series for musicians and events.", covers("covers")))
C.append(shell("photography", "Photography", "Bands · food · products", "2022–", "#f2c14e", "ph/kulam-sdim7822.webp", "Band shoots, workshops, food and fashion.", photography("photography")))
art = [("portal-2", "Portal II", "t"), ("forest", "Forest", "w"), ("frog-cafe", "Frog café", "w"), ("living-cities-2", "Living Cities", ""), ("beast-2", "Beast", ""), ("jellyfish", "Jellyfish", "t"),
       ("night-hills", "Night hills", "w"), ("portal-1", "Portal I", ""), ("eye", "Eye", "w"), ("living-cities-1", "Living Cities", ""), ("card", "Card back", "t"), ("beast-1", "Beast, teal", ""),
       ("hut", "Hut", "w"), ("maze", "Maze", "h"), ("sweep", "Sweep", "h"), ("pattern", "Pattern", "t"), ("moon", "Moon", ""), ("driftwood", "Driftwood", "")]
C.append(shell("drawings", "Drawings", "Sketchbook", "2021–26", "#2f8f5b", "art/forest.webp", "Most of the work starts as a drawing. This is the rest of the sketchbook.",
    [sec("drawings", "book", "Sketchbook", mosaic([(f"art/{s}.webp", c, k) for s, c, k in art]))]))


# ── v18 structure: Home → Work → case study / project. Playground and About are their own screens. ──
PRODUCT = ["payday", "osai-kekkudho", "show-caller", "handdy"]
STUDY = ["breakthroughs", "beacon", "outreach"]
CASE = ["payday", "osai-kekkudho", "breakthroughs", "handdy", "show-caller", "beacon", "outreach"]  # the featured group: products and case studies
PROJ = ["pk-live", "pk-final", "antano-harini", "identities", "covers", "photography", "architecture"]
WORK = CASE + PROJ
CAT = {"payday": "product", "breakthroughs": "product", "beacon": "product", "osai-kekkudho": "product live", "show-caller": "product live", "outreach": "product",
       "pk-live": "live", "pk-final": "live", "antano-harini": "product brand", "handdy": "product", "identities": "brand", "covers": "brand",
       "photography": "brand", "architecture": "spaces"}
LOGO = {"payday": "payday", "beacon": "beacon", "osai-kekkudho": "osai", "handdy": "handdy"}
FILTERS = [("all", "All"), ("product", "Product &amp; UX"), ("live", "Live &amp; real-time"), ("brand", "Brand &amp; visual"), ("spaces", "Spaces")]
ROLE = {"payday": "Senior UI/UX designer, 4iApps", "beacon": "UI/UX designer, freelance", "osai-kekkudho": "Product, packaging &amp; web",
        "show-caller": "Designed &amp; built", "outreach": "UX study, end to end", "handdy": "UI/UX designer, Handdy", "breakthroughs": "UI/UX designer, Antano &amp; Harini", "antano-harini": "UX designer &amp; creative director",
        "pk-live": "Live visuals &amp; stage design", "pk-final": "Designed &amp; coded", "identities": "Designer &amp; illustrator", "covers": "Art direction",
        "photography": "Photographer", "architecture": "Architect &amp; visualiser"}
SHORT = {"payday": "Payroll for companies that already have HR software.", "beacon": "A company-formation website, from site map to sign-up.",
         "osai-kekkudho": "Getting music fans who've never used crypto to mint and play a vinyl's digital twin.", "show-caller": "A cue screen a camera crew reads in one glance, live.",
         "outreach": "Helping people in a disaster find the people who can help.", "pk-live": "A new stage and new visuals for every show, Bengaluru to Europe.",
         "pk-final": "Live visuals written in code, played from an iPad.", "handdy": "Time and productivity tracking, redesigned.", "breakthroughs": "A coaching app that always shows your next step.", "antano-harini": "Funnel sites, an app and live-event collateral.",
         "identities": "Logos and print for musicians, sport and travel.", "covers": "Album art, release kits and poster series.", "photography": "Bands, workshops, food and fashion.",
         "architecture": "Masterplans, a school, a café, home interiors.", "drawings": "Where most of the work starts."}

BY = {p["slug"]: p for p in P}
art_by = dict(zip([p["slug"] for p in P], C))
ORDER = WORK + ["drawings"]
P[:] = [BY[s] for s in ORDER]; C[:] = [art_by[s] for s in ORDER]
is_case = lambda s: s in CASE
label = lambda s: "Product" if s in PRODUCT else ("Case study" if s in STUDY else "Project")

IG = "https://www.instagram.com/prjkt_yaali16/"
LI = "https://www.linkedin.com/in/srihari-ravisundar-73bb29268/"
def foot(fid=""):
    return (f'<footer class="ft wrap"{f" id={chr(34)}{fid}{chr(34)}" if fid else ""}><span class="k">Let\'s make something together</span><div class="ft-m"><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>'
            f'<button type="button" class="copy" data-copy="{EMAIL}">Copy</button></div>'
            f'<div class="ft-s"><a href="mailto:{EMAIL}">Email<i>↗</i></a><a href="{IG}" target="_blank" rel="noopener">Instagram<i>@prjkt_yaali16 ↗</i></a><a href="{LI}" target="_blank" rel="noopener">LinkedIn<i>Srihari Ravisundar ↗</i></a></div>'
            f'<span class="ft-c">© Srihari Ravisundar · Yaali</span></footer>')

# next links: case study → next case study; project → next project
for i, s in enumerate(ORDER):
    grp = CASE if s in CASE else [x for x in ORDER if x not in CASE]
    n = BY[grp[(grp.index(s) + 1) % len(grp)]]
    im = f'<img src="assets/img/{n["cover"]}" alt="">' if n["cover"] else ""
    nx = (f'<a class="c-next{"" if n["cover"] else " gen"}" href="#{n["slug"]}" style="--nacc:{n["acc"]}">{im}<div class="wrap"><span class="k">Next {label(n["slug"]).lower()}</span><b>{n["title"]}</b></div></a>'
          f'<div class="wrap c-more"><a href="#work">All work</a><a href="assets/Srihari-Ravisundar-Resume.pdf" download>Résumé <i>PDF</i></a></div>' + foot())
    C[i] = C[i].replace("{NEXT}", nx)
    if s in LOGO: C[i] = C[i].replace("<h1>", f'<img class="c-logo" src="assets/img/logo/{LOGO[s]}.png" alt="{BY[s]["title"]} logo"><h1>', 1)
    C[i] = C[i].replace('<span class="k">', f'<span class="k"><em class="lb{" cs" if is_case(s) else ""}">{label(s)}</em> ', 1)

def cover(p, cls="cv"):
    return f'<div class="{cls}"><img src="assets/img/{p["cover"]}" alt="" loading="lazy"></div>' if p["cover"] else f'<div class="{cls} gen"></div>'

def card(s, big=False, sm=False, hide=False):
    p = BY[s]
    lg = f'<img class="lg" src="assets/img/logo/{LOGO[s]}.png" alt="{p["title"]} logo">' if s in LOGO and s not in ("handdy", "payday") else ""
    if sm or hide:
        hd = ' aria-hidden="true" tabindex="-1"' if hide else ""
        return (f'<a class="card{" sm" if sm else ""} rv" href="#{s}"{hd} style="--acc:{p["acc"]}">{cover(p).replace("</div>", lg + "</div>", 1)}'
                f'<span class="no{" cs" if is_case(s) else ""}">{label(s)}</span><span class="k">{p["kind"]} · {p["year"]}</span><b>{p["title"]}</b>'
                f'<span class="ln">{SHORT[s]}</span><span class="rl">{ROLE.get(s, "")}</span></a>')
    return (f'<a class="card wk-c{" big" if big else ""} rv" href="#{s}" data-cat="{CAT.get(s, "")}" data-case="{1 if is_case(s) else 0}" style="--acc:{p["acc"]}">{cover(p).replace("</div>", lg + "</div>", 1)}'
            f'<span class="no{" cs" if is_case(s) else ""}">{label(s)}</span><span class="k">{p["kind"]} · {p["year"]}</span><b>{p["title"]}</b>'
            f'<span class="ln">{SHORT[s]}</span><span class="rl">{ROLE.get(s, "")}</span></a>')

def fx(name, cls="fx", res=.5, fps=30):
    return f'<canvas class="{cls}" data-isf="assets/isf/{name}" data-res="{res}" data-fps="{fps}" aria-hidden="true"></canvas>'

RES = '<a class="btn" href="assets/Srihari-Ravisundar-Resume.pdf" download>Download résumé <i>PDF</i></a>'

# ── Work screen ──
chips = "".join(f'<button type="button" class="chip{" on" if k == "all" else ""}" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}<i>{len(WORK) if k == "all" else sum(1 for s in WORK if k in CAT[s].split())}</i></button>' for k, n in FILTERS)
work = f'''<article class="case view" id="work" data-title="Work" data-acc="#ffffff" aria-label="Work">
<header class="pg-h wrap"><span class="k">{len(PRODUCT)} products · {len(STUDY)} case studies · {len(PROJ)} projects</span><h1>Work</h1><p class="one">Products that shipped and websites first, then live shows, identities and the rest. Products and case studies walk through the thinking; projects are quick to look through.</p></header>
<div class="wrap filt" role="toolbar" aria-label="Filter work">{chips}<label class="only"><input type="checkbox" id="only-cases"> Products &amp; case studies only</label></div>
<div class="wrap cards wk-grid">{"".join(card(s) for s in WORK)}</div>
<p class="wrap empty" hidden>Nothing here with that filter.</p>
{foot()}
</article>'''

# ── Playground ──
import glob, json as _json, re as _re
SH = []
for f in sorted(glob.glob(os.path.join(OUT, "assets/isf/*.fs"))):
    t = open(f, encoding="utf-8", errors="ignore").read(); m = _re.search(r"/\*\s*(\{.*?\})\s*\*/", t, _re.S)
    try: meta = _json.loads(m.group(1))
    except Exception: continue
    base = os.path.basename(f)
    nice = {"lightrefractions.fs": "Light Refractions", "i23.fs": "Anemone", "untitled-shader.fs": "Starry Night", "triangle_vj_shader.fs": "Triangle VJ", "movingwave1.fs": "Moving Wave", "metry-blobs.fs": "Metry Blobs"}.get(base, base[:-3].replace("-", " ").replace("_", " ").title())
    d = (meta.get("DESCRIPTION") or "").split(".")[0][:90]
    SH.append((base, nice, d, len(meta.get("INPUTS", [])), ", ".join(meta.get("CATEGORIES", [])[:2])))
FEAT = ["lightrefractions.fs", "more-waves.fs", "movingwave1.fs", "melty-boi.fs", "triangle_vj_shader.fs", "ember-drift.fs"]
SH.sort(key=lambda x: (FEAT.index(x[0]) if x[0] in FEAT else 99, x[1]))
gal = "".join(f'<button class="sh rv" data-sh="assets/isf/{b}" data-name="{n}">{fx(b, "fx", .4, 24)}<span class="sh-c"><b>{n}</b><span>{d or c}</span><em>{k} controls</em></span></button>' for b, n, d, k, c in SH)
MOB = [("pg/or-home.webp", "outreach", "Home"), ("pg/or-volunteer.webp", "outreach", "Volunteer and donate"), ("pg/or-news.webp", "outreach", "News article"), ("pg/or-menu.webp", "outreach", "Menu"),
       ("ok2/site-1.webp", "osai-kekkudho", "osaikekkudho.com · enter"), ("ok2/site-3.webp", "osai-kekkudho", "Sleeve contents"), ("ok2/site-4.webp", "osai-kekkudho", "About the vinyl"),
       ("ok2/site-6.webp", "osai-kekkudho", "Journey, with video"), ("ok2/site-7.webp", "osai-kekkudho", "Digital imprint"), ("ok2/site-2.webp", "osai-kekkudho", "Portal"),
       ("bt/home.webp", "breakthroughs", "Home, Event Mode"), ("bt/stages.webp", "breakthroughs", "Programme stages"), ("bt/queue.webp", "breakthroughs", "Queue position"), ("bt/clinic.webp", "breakthroughs", "Walk-in clinic booking"),
       ("rig/ipad-layout.webp", "pk-final", "iPad controller layout")]
WEB = [("pd/payday-2.webp", "payday", "Dashboard"), ("pd/payday-3.webp", "payday", "Loans and advances"), ("pd/payday-1.webp", "payday", "Attendance"),
       ("hd/insights.webp", "handdy", "Insights"), ("hd/timesheet-day.webp", "handdy", "Timesheets, detailed day"), ("hd/working-today.webp", "handdy", "Who is working today"),
       ("bc/cover.webp", "beacon", "Home · hero"), ("pg/beacon-process.webp", "beacon", "Process and reviews"),
       ("sc/standby.webp", "show-caller", "Standby"), ("sc/go.webp", "show-caller", "Go"), ("sc/vamp.webp", "show-caller", "Vamp"),
       ("pg/ah-antano-harini-com.webp", "antano-harini", "antanoharini.com"), ("pg/ah-ctd-march-23.webp", "antano-harini", "Event funnel"),
       ("pg/ah-fastrack-legacy.webp", "antano-harini", "Fastrack Legacy funnel"), ("pg/ah-antano-solar.webp", "antano-harini", "Solar funnel")]
LIVE = [("rig/demo-1.webp", "pk-final", "Glyph look"), ("rig/demo-2.webp", "pk-final", "Palette change"), ("rig/demo-3.webp", "pk-final", "Burst"), ("rig/demo-4.webp", "pk-final", "Trails"),
        ("pk/sg-art-1.webp", "pk-live", "Singapore · panel art"), ("pk/sg-art-3.webp", "pk-live", "Singapore · panel art"), ("pk/eu-panelart.webp", "pk-live", "Europe tour · panels"),
        ("pk/kul-titles.webp", "pk-live", "Kuala Lumpur · titles"), ("pk/cbe-lit.webp", "pk-live", "Coimbatore · lit stage"), ("pk/blr-stage-blue.webp", "pk-live", "Bengaluru · stage")]
def tile(src, s, cap, cls):
    return (f'<a class="pt {cls} rv" href="#{s}"><span class="pi"><img src="assets/img/{src}" alt="{BY[s]["title"]}: {cap}" loading="lazy"></span>'
            f'<span class="pc"><b>{BY[s]["title"]}</b><span>{cap}</span></span></a>')
PGS = [("pg-mobile", "Mobile UI", "Apps and sites on a phone, and one iPad controller.", "".join(tile(a, b, c, "m") for a, b, c in MOB), "mob"),
       ("pg-web", "Web", "Products, websites and a desktop tool, in the browser.", "".join(tile(a, b, c, "w") for a, b, c in WEB), "web"),
       ("pg-live", "Live visuals", "Shaders you can play below, then the visuals and stages from the shows.", f'<div class="sh-grid">{gal}</div><div class="pg-sub k">From the shows</div><div class="pg-g live">' + "".join(tile(a, b, c, "w") for a, b, c in LIVE) + "</div>", "live")]
pgnav = "".join(f'<a href="#playground" data-to="#{i}">{n}<i>{len(MOB) if i == "pg-mobile" else len(WEB) if i == "pg-web" else len(SH) + len(LIVE)}</i></a>' for i, n, _, _, _ in PGS)
pgsec = "".join(f'<section class="pg-sec" id="{i}"><div class="wrap sec-h rv"><h2>{n}</h2><span class="k">{d}</span></div><div class="wrap">' + (h if k == "live" else f'<div class="pg-g {k}">{h}</div>') + '</div></section>' for i, n, d, h, k in PGS)
play = f'''<article class="case view" id="playground" data-title="Playground" data-acc="#ffffff" aria-label="Playground">
<header class="v-head">{fx("melty-boi.fs", "fx", .5, 40)}<div class="wrap"><span class="k">{len(MOB) + len(WEB) + len(LIVE)} screens · {len(SH)} shaders</span><h1>Playground</h1><p class="one">Screens from my work, sorted by where they live: on a phone, in a browser, or on a stage. Tap any of them to open the full project.</p></div></header>
<nav class="pg-nav c-nav" aria-label="Playground sections"><div class="wrap">{pgnav}</div><div class="prog"></div></nav>
{pgsec}
<div class="wrap sec-h"><h2>Also here</h2></div>
<div class="wrap cards two pg-more"><a class="card rv" href="#drawings" style="--acc:#2f8f5b"><div class="cv"><img src="assets/img/art/living-cities-1.webp" alt="" loading="lazy"></div><span class="no">Sketchbook</span><span class="k">Illustration · 2021–26</span><b>Drawings &amp; Living Cities</b><span class="ln">Where most of the work starts.</span></a></div>
{foot()}
</article>'''

# ── About ──
about = f'''<article class="case view" id="about" data-title="About" data-acc="#ffffff" aria-label="About">
<header class="pg-h wrap"><span class="k">About</span><h1>Hi, I'm Srihari.</h1><p class="one">I also go by Yaali.</p></header>
<div class="wrap about ab">
  <div><p class="big">I started out in architecture, and I still design like one. <span>Form follows function. A good building is easy to live in long before anyone calls it beautiful, and I think good software works the same way.</span></p>
    <p class="big sm"><span>So I begin by listening. How do people work, where do they get stuck, what do they need to trust what's on the screen? Then I keep it simple, and let the art in where it helps.</span></p>
    <p class="big sm"><span>That's taken me through payroll at 4iApps, time tracking for Handdy, a coaching app for Antano &amp; Harini, and a vinyl edition with its own platform for Pradeep Kumar. Away from the screen, I design the stages and live visuals for his shows, and I draw a lot.</span></p></div>
  <div><span class="k">Experience</span><ul class="log">
    <li><span>2025 —</span><span>UI/UX &amp; experience designer, freelance · Pradeep Kumar, Poorvaa</span></li>
    <li><span>2024–25</span><span>Senior UI/UX designer, 4iApps · PayDay</span></li>
    <li><span>2024</span><span>UI/UX designer, Handdy</span></li>
    <li><span>2022–24</span><span>UI/UX designer &amp; associate creative director, Antano &amp; Harini · Breakthroughs</span></li>
    <li><span>2020–22</span><span>3D visualiser &amp; graphic designer, self-employed</span></li>
    <li><span>2021–22</span><span>Junior architect, Forum Architects</span></li>
    <li><span>2016–21</span><span>B.Arch, MSAP · Manipal University</span></li></ul>
    <span class="k" style="display:block;margin-top:36px">Tools</span><p class="tools">Figma · FigJam · Adobe Photoshop, Illustrator, InDesign, After Effects, Premiere · Resolume · TouchOSC · GLSL / ISF · HTML, CSS, JS · SketchUp · Blender</p>
    <div class="dl">{RES}</div></div>
</div>
{foot()}
</article>'''

# ── Timeline: roles as bars, with the work done in each role inside its bar ──
T0, T1 = 2016.0, 2027.0
NOW = 2026.9
ROLES = [  # (row, start, end, title, where, works)
    (0, 2016.6, 2021.3, "B.Arch", "MSAP, Manipal University", ["architecture"]),
    (1, 2021.2, 2022.55, "Junior architect", "Forum Architects", ["architecture"]),
    (1, 2024.25, 2024.45, "UI/UX designer", "Handdy", ["handdy"]),
    (2, 2020.25, 2022.55, "3D visualiser &amp; designer", "Self-employed", ["covers", "photography"]),
    (2, 2022.55, 2024.35, "UI/UX designer &amp; assoc. creative director", "Antano &amp; Harini", ["breakthroughs", "antano-harini"]),
    (2, 2024.35, 2025.35, "Senior UI/UX designer", "4iApps", ["payday"]),
    (2, 2025.35, NOW, "UI/UX &amp; experience designer", "Freelance", ["osai-kekkudho", "show-caller", "pk-live", "pk-final", "identities"]),
]
X = lambda y: (y - T0) / (T1 - T0) * 100
yrs = "".join(f'<span style="left:{X(y):.3f}%">{y}</span>' for y in range(2016, 2027))
def wl(ws): return "".join(f'<a href="#{x}"{" class=pr" if x in PRODUCT or x in STUDY else ""} style="--acc:{BY[x]["acc"]}">{BY[x]["title"]}</a>' for x in ws)
def tl_row(r):
    items, cols, cells, t = sorted([x for x in ROLES if x[0] == r], key=lambda x: x[1]), [], [], T0
    for _, a, e, ti, wh, ws in items:
        if a > t + 1e-6: cols.append(a - t); cells.append("<span></span>")
        thin = (e - a) < .6
        cols.append(e - a); cells.append(f'<div class="tl-bar{" thin" if thin else ""}{" now" if e >= NOW else ""}{" ed" if r < 2 and not thin else ""}"><div class="in"><b>{ti}</b><span class="wh">{wh}</span><span class="ws">{wl(ws)}</span></div></div>'); t = e
    if t < T1 - 1e-6: cols.append(T1 - t); cells.append("<span></span>")
    return f'<div class="tl-row" style="grid-template-columns:{" ".join(f"minmax(0,{c:.3f}fr)" for c in cols)}">{"".join(cells)}</div>'
def span(a, e): return f'{int(a)}–{"now" if e >= NOW else int(e)}' if int(a) != int(e) else f"{int(a)}"
tl_list = "".join(f'<li><span class="y">{span(a, e)}</span><div><b>{t}</b><span class="tl-wh">{w}</span><span class="ws">' + "".join(f'<a href="#{x}">{BY[x]["title"]}</a>' for x in ws) + '</span></div></li>' for r, a, e, t, w, ws in sorted(ROLES, key=lambda x: -x[1]))
timeline = f"""<section id="timeline"><div class="wrap sec-h rv"><h2>Timeline</h2><span class="k">2016 – now · tap a project</span></div>
<div class="wrap"><div class="tl rv" aria-label="Career timeline">
  <div class="tl-axis">{yrs}</div>
  <div class="tl-rows">{"".join(tl_row(r) for r in (2, 1, 0))}</div>
</div></div>
<ol class="wrap tl-list rv">{tl_list}</ol>
</section>"""

# ── Home ──
team = [("4iApps", "product"), ("Handdy", "product"), ("Antano &amp; Harini", "coaching"), ("Pradeep Kumar", "artist"), ("Poorvaa Productions", "label"), ("Zaytrics", "development"),
        ("Phase Four Architects", "stage"), ("Forum Architects", "architecture"), ("Skratlabs", "brand"), ("TTN Music", "brand"), ("Wandermile", "travel"), ("Bangalore Maharanis", "sport"),
        ("Indian Choral Ensemble", "choir")]
MLOGO = {"Poorvaa Productions": "poorvaa", "Zaytrics": "zaytrics", "TTN Music": "ttn"}
marq = "".join((f'<span class="ml"><img src="assets/img/logo/{MLOGO[n]}.png" alt="{n}"><i>{r}</i></span>' if n in MLOGO else f"<span>{n}<i>{r}</i></span>") for n, r in team)
ICON = {  # line icons, drawn on a 32 grid
    "product": '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2.5" y="5.5" width="20" height="15"/><path d="M2.5 9.5h20M6 13.5h8M6 16.5h5"/><rect class="f" x="19.5" y="11.5" width="10" height="17"/><path d="M23 25.5h3"/></svg>',
    "live": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M2 17h4l2.5-6 4 13 4-17 3.5 12 2.5-5 2 3h5.5"/><circle cx="29" cy="17" r="1.2"/></svg>',
    "brand": '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="12" cy="13" r="8.5"/><path class="f" d="M15 28.5 22.5 13 30 28.5z"/></svg>'}
DO = [("product", "Product UI/UX", "Research, flows, wireframes, interfaces and design systems for web apps and mobile.", ["payday", "breakthroughs", "handdy"]),
      ("live", "Live &amp; real-time", "Stages, live visuals and the software a crew runs a show on.", ["show-caller", "pk-live", "pk-final"]),
      ("brand", "Brand &amp; visual", "Identities, covers, posters and photography.", ["identities", "covers", "photography"])]
ncat = lambda k: sum(1 for s in WORK if k in CAT[s].split())
do = "".join(f'<a class="do rv" href="#work" data-filter="{k}"><span class="ic">{ICON[k]}</span><span class="k">{i+1:02d}</span><b>{n}</b><span class="d">{d}</span>'
             f'<em>{" · ".join(BY[s]["title"] for s in ss)}</em><span class="go"><span>See {ncat(k)} projects</span><i>→</i></span></a>' for i, (k, n, d, ss) in enumerate(DO))
FEATURED = ["payday", "osai-kekkudho", "breakthroughs", "handdy"]
MORE = ["show-caller", "pk-live", "pk-final", "outreach", "antano-harini", "identities", "covers", "photography", "architecture"]
car = "".join(card(s, sm=True) for s in MORE) + "".join(card(s, sm=True, hide=True) for s in MORE)
home = f'''<div class="home">
<section class="hero" id="top" data-spy>
  <canvas id="logo" width="865" height="1041" data-src="assets/img/yaali-logo.webp" aria-hidden="true"></canvas>
  <div class="hi">
    <div class="logo-slot" role="img" aria-label="Yaali logo. Move, tap or drag to play with it."></div>
    <h1 class="nm">Srihari Ravisundar<span>UI/UX &amp; Experience Designer</span></h1>
    <p class="ph">Art that works.</p>
    <div class="cta"><a class="btn" href="#work">See work</a><a class="btn ghost" href="assets/Srihari-Ravisundar-Resume.pdf" download>Résumé <i>PDF</i></a></div>
  </div>
</section>
<section id="do"><div class="wrap sec-h rv"><h2>What I do</h2><span class="k">Pick one to see the work</span></div><div class="wrap dos">{do}</div></section>
<section id="selected">
  <div class="wrap sec-h rv"><h2>Selected work</h2></div>
  <div class="wrap cards sel">{"".join(card(s, sm=True) for s in FEATURED)}</div>
</section>
<section id="more" class="car" data-car><div class="wrap sec-h rv"><h2>More work</h2><div class="car-b"><a class="car-all" href="#work">All work<i>{len(WORK)}</i><span>→</span></a><button type="button" class="prev" aria-label="Previous">←</button><button type="button" class="next" aria-label="Next">→</button></div></div>
  <div class="car-t" tabindex="0" aria-label="More work, moving. Hover or touch to stop it.">{car}</div></section>
{timeline}
<section class="with" id="with"><div class="wrap sec-h rv" style="padding-top:0"><h2>Worked with</h2><span class="k">companies · artists · clients</span></div>
  <div class="marq"><div class="t">{marq}{marq}</div></div></section>
<section id="hi"><div class="wrap hi2 rv">
  <span class="k">About</span>
  <p class="big">Hi, I'm Srihari. I also go by Yaali. <span>I trained as an architect, and I still design like one. Form follows function, so I start with how people work, keep things simple and honest, and let the art in where it helps. Art that works.</span></p>
  <div class="dl">{RES}<a class="btn ghost" href="#about">More about me</a></div>
</div></section>
{foot("contact")}
</div>'''

stage = '''<div class="stage" id="stage" hidden><canvas class="st-cv"></canvas><div class="st-ui"><div class="st-top"><b class="st-name"></b><span class="st-desc"></span><button class="st-x" aria-label="Close">×</button></div><div class="st-ctl"></div></div></div>'''

body = f'''<a class="mark" href="#top">YAALI</a><span class="avail"><i></i>Taking on work</span>
{home}
{work}{play}{about}
{"".join(C)}
{stage}
<button type="button" class="c-close" aria-label="Back" hidden>×</button>
<nav class="tabs" aria-label="Main"><span class="pill"></span><a href="#top">Home</a><a href="#work">Work</a><a href="#playground">Playground</a><a href="#about">About</a><a class="rz" href="assets/Srihari-Ravisundar-Resume.pdf" download aria-label="Download résumé PDF">CV<i>↓</i></a><button type="button" class="theme" aria-label="Switch black and white"><i></i></button></nav>

<script src="assets/js/isf.js"></script>
<script src="assets/js/pkfinal.js"></script>
<script src="assets/js/live.js"></script>
<script src="assets/js/logo-grid.js"></script>
<script src="assets/js/app.js"></script>
<script src="assets/js/home.js"></script>
<script src="assets/js/site.js"></script>
'''

HEAD = '''<title>Srihari Ravisundar (Yaali) · UI/UX &amp; Experience Designer</title>
<meta name="description" content="Srihari Ravisundar (Yaali) is a UI/UX and experience designer. Case studies in product design for payroll SaaS, time tracking, a coaching app and music platforms, plus real-time tools, stages and live visuals.">
<meta name="keywords" content="UI/UX designer, UX designer, product designer, experience designer, user experience, UX case study, design systems, real-time UI, live visuals, Srihari Ravisundar, Yaali">
<meta name="author" content="Srihari Ravisundar">
<meta name="claude:viewport-fit-sides" content="cover">
<meta property="og:type" content="website">
<meta property="og:title" content="Srihari Ravisundar (Yaali) · UI/UX &amp; Experience Designer">
<meta property="og:description" content="Product and UX case studies, live experiences, and art that works.">
<meta property="og:image" content="assets/img/pd/payday-2.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Srihari Ravisundar","alternateName":"Yaali","jobTitle":"UI/UX & Experience Designer","email":"mailto:srihariravisundar@gmail.com","alumniOf":"Manipal University","sameAs":["https://www.linkedin.com/in/srihari-ravisundar-73bb29268/","https://www.instagram.com/prjkt_yaali16/"],"knowsAbout":["UI/UX design","Product design","User research","Information architecture","Design systems","Experience design","Real-time UI","Live visuals","Architecture"]}</script>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600&family=Raleway:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/app.css">
<link rel="stylesheet" href="assets/css/case.css">
<link rel="stylesheet" href="assets/css/live.css">
<link rel="stylesheet" href="assets/css/home.css">
<link rel="stylesheet" href="assets/css/site.css">
<script>try{if(localStorage.getItem("yaali-theme")==="light")document.documentElement.dataset.theme="light"}catch(e){}</script>
'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + HEAD + "</head>\n<body>\n" + body + "</body>\n</html>\n")
open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(HEAD + body)
print("built", len(P))
