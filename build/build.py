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
import cs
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

def pfg(acc):
    r, g, b = (int(acc[i:i+2], 16) / 255 for i in (1, 3, 5))
    lum = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return "#000" if .2126 * lum(r) + .7152 * lum(g) + .0722 * lum(b) > .3 else "#fff"

def shell(slug, title, kind, year, acc, cover, one, sections, v=False):
    P.append(dict(slug=slug, title=title, kind=kind, year=year, acc=acc, cover=cover, one=one))
    nav = "".join(f'<a href="#{slug}" data-to="#{slug}-{sid}">{label}</a>' for sid, label, _ in sections)
    body = "".join(h for _, _, h in sections)
    cov = f'<img src="assets/img/{cover}" alt="">' if cover else ""
    return f'''<article class="case cz{' v31 pg-' + slug if v else ''}" id="{slug}" data-title="{title}" data-acc="{acc}" style="--pfg:{pfg(acc)}" aria-label="{title} case study">
<header class="c-cover{'' if cover else ' gen'}">{cov}<div class="wrap"><span class="k">{kind} · {year}</span><h1>{title}</h1><p class="one">{one}</p></div></header>
<nav class="c-nav" aria-label="Sections"><div class="wrap">{nav}</div><div class="prog"></div></nav>
{body}
{{NEXT}}
</article>'''

import v31
C.append(shell("pk-live", "Pradeep Kumar Live", "Stage design · live visuals", "2025–26", "#e8742c", "pk/blr-red.webp", "Stages built from painted panels and light, so the music and the musicians stay in front.", v31.pk_live("pk-live", show, sec, intro, head, credits, band, split, mosaic), True))
C.append(shell("atlas", "Atlas", "Live visual instrument", "2025–26", "#19a7ce", "v31/at/atlas-dark.webp", "A live visual instrument: load a sheet of drawings, connect an iPad, and play visuals with the band.", v31.atlas("atlas"), True))
C.append(shell("standby", "Standby", "Live show software", "2026", "#ff3d00", "sc/go.webp", "Modular cue software for live shows: one key runs the show, every screen gets the view it needs.", v31.standby("standby"), True))
C.append(shell("osai-kekkudho", "Osai Kekkudho", "Album · vinyl · on-chain platform", "2025–26", "#8fae1b", "ok/album-art.webp", "Pradeep Kumar's first original album, on vinyl, with a digital imprint for every copy.", v31.osai("osai-kekkudho"), True))
C.append(shell("payday", "PayDay", "Payroll platform", "2024–25", "#2f6bff", "pd/cover.webp", "Payroll for companies of any size, ready to plug into the HR system they already run.", v31.payday("payday"), True))
C.append(shell("outreach", "OutReach", "UX case study · mobile app", "Study", "#d9e59a", "or/cover.webp", "An app that connects people in a disaster with the people who can help.", v31.outreach("outreach"), True))
C.append(shell("handdy", "Handdy", "Employee monitoring system · redesign", "2024", "#ffad00", "hd/cover.webp", "A new architecture for an employee monitoring system, so each person finds their part of it first.", v31.handdy("handdy"), True))
C.append(shell("breakthroughs", "Breakthroughs", "Mobile app · programme companion", "2022–24", "#e0408f", "bt/cover.webp", "One app that guides each participant through Antano &amp; Harini's programmes, from the first purchase to the next level.", v31.breakthroughs("breakthroughs"), True))
C.append(shell("antano-harini", "Antano &amp; Harini", "Funnel websites", "2022–24", "#ff5fa2", "ah/ctd-march-23.webp", "Single-page funnels that bring people into Antano &amp; Harini's programmes, one audience and one next step at a time.", v31.antano_harini("antano-harini"), True))
C.append(shell("beacon", "Beacon Inc", "Website · UX", "2025", "#2fbf8a", "bc/cover.webp", "A website that takes a founder from first visit to a registered company in as few steps as possible.", v31.beacon("beacon"), True))
C.append(shell("architecture", "Architecture", "Buildings · interiors", "Before UX", "#c9a46a", "arch/wcc-aerial.webp", "Masterplans, a school extension, a reading café and home interiors, from my years as an architect.", architecture("architecture")))

# ── v18 structure: Home → Work → case study / project. Playground and About are their own screens. ──
PRODUCT = ["payday", "osai-kekkudho", "breakthroughs", "handdy", "standby"]
STUDY = ["beacon", "outreach"]
CASE = ["payday", "osai-kekkudho", "breakthroughs", "handdy", "standby", "beacon", "outreach"]  # the featured group: products and case studies
PROJ = ["pk-live", "atlas", "antano-harini", "architecture"]
WORK = CASE + PROJ
CAT = {"payday": "product", "breakthroughs": "product", "beacon": "product", "osai-kekkudho": "product live", "standby": "product live", "outreach": "product",
       "pk-live": "live", "atlas": "live", "antano-harini": "product", "handdy": "product", "architecture": "spaces"}
LOGO = {"payday": "payday", "beacon": "beacon", "osai-kekkudho": "osai", "handdy": "handdy"}
FILTERS = [("all", "All"), ("product", "Product &amp; UX"), ("live", "Live &amp; real-time"), ("spaces", "Spaces")]
ROLE = {"payday": "Senior UI/UX designer, 4iApps", "beacon": "UI/UX designer, freelance", "osai-kekkudho": "Album art, digital imprint &amp; web",
        "standby": "Designed &amp; built", "outreach": "UX study, end to end", "handdy": "UI/UX designer, freelance", "breakthroughs": "UI/UX designer, Antano &amp; Harini", "antano-harini": "UI/UX designer &amp; assoc. creative director",
        "pk-live": "Live visuals &amp; stage design", "atlas": "Designed &amp; coded", "architecture": "Architect &amp; visualiser"}
SHORT = {"payday": "Payroll for any company, plugged into the HR system it already runs.", "beacon": "From first visit to a registered company, in as few steps as possible.",
         "osai-kekkudho": "Pradeep Kumar's first album on vinyl, with a digital imprint for every copy.", "standby": "Modular cue software: one key runs the show, every screen gets its view.",
         "outreach": "Helping people in a disaster find the people who can help.", "pk-live": "Stages of painted panels and light, from Bengaluru to Europe.",
         "atlas": "A live visual instrument: any show's drawings, played from an iPad.", "handdy": "An employee monitoring system, rebuilt so each user finds their part first.", "breakthroughs": "One app across every programme stage, from CTD to uP! to B!G.", "antano-harini": "Single-page funnels, each built for one audience and one next step.",
         "architecture": "Masterplans, a school, a café, home interiors."}

BY = {p["slug"]: p for p in P}
art_by = dict(zip([p["slug"] for p in P], C))
ORDER = WORK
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
<header class="pg-h wrap"><span class="k">{len(PRODUCT)} products · {len(STUDY)} case studies · {len(PROJ)} projects</span><h1>Work</h1><p class="one">Products that shipped come first, then case studies and projects. Each page is built around its own work: what it is, who it serves and how it was designed, shown on the real screens. Art, posters and identities live in <a href="#playground">Playground</a>.</p></header>
<div class="wrap filt" role="toolbar" aria-label="Filter work">{chips}<label class="only"><input type="checkbox" id="only-cases"> Products &amp; case studies only</label></div>
<div class="wrap cards wk-grid">{"".join(card(s) for s in WORK)}</div>
<p class="wrap empty" hidden>Nothing here with that filter.</p>
{foot()}
</article>'''

# ── Playground: things to play with first, then the art, every piece shown whole ──
import glob, json as _json, re as _re
from art import SECTIONS, SHADERS, section as art_section, count as art_count
SH = []
for f in sorted(glob.glob(os.path.join(OUT, "assets/isf/*.fs"))):
    t = open(f, encoding="utf-8", errors="ignore").read(); m = _re.search(r"/\*\s*(\{.*?\})\s*\*/", t, _re.S)
    try: meta = _json.loads(m.group(1))
    except Exception: continue
    base = os.path.basename(f)
    nice, line, tag = SHADERS.get(base, (base[:-3].replace("-", " ").replace("_", " ").title(), "", ""))
    SH.append((base, nice, line, len(meta.get("INPUTS", [])), tag))
FEAT = ["lightrefractions.fs", "ember-drift.fs", "more-waves.fs", "movingwave1.fs", "melty-boi.fs", "triangle_vj_shader.fs"]
SH.sort(key=lambda x: (FEAT.index(x[0]) if x[0] in FEAT else 99, x[1]))
gal = "".join(f'<button class="sh rv" data-sh="assets/isf/{b}" data-name="{n}">{fx(b, "fx", .4, 24)}<span class="sh-c"><b>{n}</b><span>{d}</span><em>{k} controls{" · " + tg if tg else ""}</em></span></button>' for b, n, d, k, tg in SH)
LIVE = [("rig/demo-1.webp", "atlas", "Atlas · glyph look"), ("rig/demo-3.webp", "atlas", "Atlas · burst"),
        ("pk/sg-art-1.webp", "pk-live", "Singapore · panel art"), ("pk/eu-panelart.webp", "pk-live", "Europe tour · panels"),
        ("pk/cbe-lit.webp", "pk-live", "Coimbatore · lit stage"), ("pk/blr-stage-blue.webp", "pk-live", "Bengaluru · stage")]
def tile(src, s, cap, cls):
    return (f'<a class="pt {cls} rv" href="#{s}"><span class="pi"><img src="assets/img/{src}" alt="{BY[s]["title"]}: {cap}" loading="lazy"></span>'
            f'<span class="pc"><b>{BY[s]["title"]}</b><span>{cap}</span></span></a>')
play_sec = (f'<section class="pg-sec" id="pg-play"><div class="wrap sec-h rv"><h2>Play</h2><span class="k">Shaders from my live sets. Tap one to play it full screen, with its controls.</span></div>'
            f'<div class="wrap"><div class="sh-grid">{gal}</div>'
            f'<div class="pg-sub sec-h rv"><h3>From the shows</h3><span class="k">Visuals and stages from Pradeep Kumar Live. Tap one to open the project.</span></div>'
            f'<div class="pg-g live">' + "".join(tile(a, b, c, "w") for a, b, c in LIVE) + "</div></div></section>")
ART = [art_section(*x) for x in SECTIONS]
pgnav = (f'<a href="#playground" data-to="#pg-play">Play<i>{len(SH)}</i></a>'
         + "".join(f'<a href="#playground" data-to="#{sid}">{t}<i>{n}</i></a>' for (sid, t, _, _), (_, n) in zip(SECTIONS, ART)))
play = f'''<article class="case view" id="playground" data-title="Playground" data-acc="#ffffff" aria-label="Playground">
<header class="v-head">{fx("melty-boi.fs", "fx", .5, 40)}<div class="wrap"><span class="k">{len(SH)} shaders · {art_count()} pieces</span><h1>Playground</h1><p class="one">Shaders you can play, then the art: illustration, posters, covers, identities and photography. Every piece is shown whole. Tap one to see it large.</p></div></header>
<nav class="pg-nav c-nav" aria-label="Playground sections"><div class="wrap">{pgnav}</div><div class="prog"></div></nav>
{play_sec}{"".join(h for h, _ in ART)}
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
    (2, 2020.25, 2022.55, "3D visualiser &amp; designer", "Self-employed", ["@covers", "@photo"]),
    (2, 2022.55, 2024.35, "UI/UX designer &amp; assoc. creative director", "Antano &amp; Harini", ["breakthroughs", "antano-harini"]),
    (2, 2024.35, 2025.35, "Senior UI/UX designer", "4iApps", ["payday"]),
    (2, 2025.35, NOW, "UI/UX &amp; experience designer", "Freelance", ["osai-kekkudho", "standby", "pk-live", "atlas", "@identity"]),
]
X = lambda y: (y - T0) / (T1 - T0) * 100
yrs = "".join(f'<span style="left:{X(y):.3f}%">{y}</span>' for y in range(2016, 2027))
ARTL = {"@covers": ("Covers", "pg-covers"), "@photo": ("Photography", "pg-photo"), "@identity": ("Identities", "pg-identity"), "@posters": ("Posters", "pg-posters")}
def wa(x, cls=True):
    if x in ARTL: return f'<a href="#{ARTL[x][1]}" style="--acc:#9a9a96">{ARTL[x][0]}</a>'
    return f'<a href="#{x}"{" class=pr" if cls and (x in PRODUCT or x in STUDY) else ""} style="--acc:{BY[x]["acc"]}">{BY[x]["title"]}</a>'
def wl(ws): return "".join(wa(x) for x in ws)
def tl_row(r):
    items, cols, cells, t = sorted([x for x in ROLES if x[0] == r], key=lambda x: x[1]), [], [], T0
    for _, a, e, ti, wh, ws in items:
        if a > t + 1e-6: cols.append(a - t); cells.append("<span></span>")
        thin = (e - a) < .6
        cols.append(e - a); cells.append(f'<div class="tl-bar{" thin" if thin else ""}{" now" if e >= NOW else ""}{" ed" if r < 2 and not thin else ""}"><div class="in"><b>{ti}</b><span class="wh">{wh}</span><span class="ws">{wl(ws)}</span></div></div>'); t = e
    if t < T1 - 1e-6: cols.append(T1 - t); cells.append("<span></span>")
    return f'<div class="tl-row" style="grid-template-columns:{" ".join(f"minmax(0,{c:.3f}fr)" for c in cols)}">{"".join(cells)}</div>'
def span(a, e): return f'{int(a)}–{"now" if e >= NOW else int(e)}' if int(a) != int(e) else f"{int(a)}"
tl_list = "".join(f'<li><span class="y">{span(a, e)}</span><div><b>{t}</b><span class="tl-wh">{w}</span><span class="ws">' + "".join(wa(x, False) for x in ws) + '</span></div></li>' for r, a, e, t, w, ws in sorted(ROLES, key=lambda x: -x[1]))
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
      ("live", "Live &amp; real-time", "Stages, live visuals and the software a crew runs a show on.", ["standby", "pk-live", "atlas"]),
      ("brand", "Art &amp; identity", "Illustration, posters, album covers, logos and photography.", [])]
ncat = lambda k: sum(1 for s in WORK if k in CAT[s].split())
def door(i, k, n, d, ss):
    if not ss:  # art lives in Playground
        return (f'<a class="do rv" href="#pg-illustration"><span class="ic">{ICON[k]}</span><span class="k">{i+1:02d}</span><b>{n}</b><span class="d">{d}</span>'
                f'<em>Illustration · Posters · Covers · Identities</em><span class="go"><span>See {art_count()} pieces</span><i>→</i></span></a>')
    return (f'<a class="do rv" href="#work" data-filter="{k}"><span class="ic">{ICON[k]}</span><span class="k">{i+1:02d}</span><b>{n}</b><span class="d">{d}</span>'
            f'<em>{" · ".join(BY[s]["title"] for s in ss)}</em><span class="go"><span>See {ncat(k)} projects</span><i>→</i></span></a>')
do = "".join(door(i, *x) for i, x in enumerate(DO))
FEATURED = ["payday", "osai-kekkudho", "breakthroughs", "handdy"]
MORE = ["standby", "beacon", "pk-live", "atlas", "outreach", "antano-harini", "architecture"]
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
<script src="assets/js/art.js"></script>
<script src="assets/js/cs.js"></script>
<script src="assets/js/v31.js"></script>
'''

HEAD = '''<title>Srihari Ravisundar (Yaali) · UI/UX &amp; Experience Designer</title>
<meta name="claude:search" content="A portfolio website for a UI/UX and experience designer. Visitors browse product case studies, live-show and stage work, and a playground of shaders and art. Black, minimal and app-like, with interactive pages for each project and keyboard shortcuts.">
<meta name="description" content="Srihari Ravisundar (Yaali) is a UI/UX and experience designer. Case studies in product design for payroll SaaS, time tracking, a coaching app and music platforms, plus real-time tools, stages and live visuals.">
<meta name="keywords" content="UI/UX designer, UX designer, product designer, experience designer, user experience, UX case study, design systems, real-time UI, live visuals, Srihari Ravisundar, Yaali">
<meta name="author" content="Srihari Ravisundar">
<link rel="canonical" href="https://srihariravisundar.com/">
<meta property="og:url" content="https://srihariravisundar.com/">
<meta name="claude:viewport-fit-sides" content="cover">
<meta property="og:type" content="website">
<meta property="og:title" content="Srihari Ravisundar (Yaali) · UI/UX &amp; Experience Designer">
<meta property="og:description" content="Product and UX case studies, live experiences, and art that works.">
<meta property="og:image" content="https://srihariravisundar.com/assets/img/pd/payday-2.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Srihari Ravisundar","alternateName":"Yaali","url":"https://srihariravisundar.com/","jobTitle":"UI/UX & Experience Designer","email":"mailto:srihariravisundar@gmail.com","alumniOf":"Manipal University","sameAs":["https://www.linkedin.com/in/srihari-ravisundar-73bb29268/","https://www.instagram.com/prjkt_yaali16/"],"knowsAbout":["UI/UX design","Product design","User research","Information architecture","Design systems","Experience design","Real-time UI","Live visuals","Architecture"]}</script>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600&family=Raleway:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/app.css">
<link rel="stylesheet" href="assets/css/case.css">
<link rel="stylesheet" href="assets/css/live.css">
<link rel="stylesheet" href="assets/css/home.css">
<link rel="stylesheet" href="assets/css/site.css">
<link rel="stylesheet" href="assets/css/cs.css">
<link rel="stylesheet" href="assets/css/v31.css">
<script>try{if(localStorage.getItem("yaali-theme")==="light")document.documentElement.dataset.theme="light"}catch(e){}</script>
'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + HEAD + "</head>\n<body>\n" + body + "</body>\n</html>\n")
open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(HEAD + body)
print("built", len(P))
