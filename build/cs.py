"""Product case studies (v31). Each product gets a shape that fits what it is, not one template:
PayDay is told as a system, Handdy as a redesign, Breakthroughs through its modes, Osai Kekkudho as a record
(side A, side B, liner notes), Beacon as a friction audit, Show Caller as a run sheet, OutReach as a concept study.
Every picture is a whole thing: a whole screen, a whole region of a screen, or one element with its own corners."""

from cases import img
from art import wsize


# ── pictures ─────────────────────────────────────────────────────────────────

def stage(layers, tone="lt", pad=5):
    """A composed shot: real UI pieces laid out on the product's colour.
    layers: (src, alt, x, y, w[, cls]) in units of a stage 100 wide; height follows each image's real ratio.
    On phones the pieces stack; very wide pieces get a sideways pan so their text stays readable."""
    L, H = [], 0
    for la in layers:
        src, alt, x, y, w = la[:5]; cls = la[5] if len(la) > 5 else ""
        iw, ih = wsize(src); h = w * ih / iw
        if iw / ih > 2.2 and iw >= 1200: cls += " pan"
        L.append((src, alt, x, y, w, cls)); H = max(H, y + h)
    H += pad
    out = "".join(f'<figure class="lyr {c}" style="left:{x}%;top:{y / H * 100:.3f}%;width:{w}%"><div class="lyr-i">{img(s, a)}</div></figure>' for s, a, x, y, w, c in L)
    return f'<div class="stg t-{tone}" style="--ar:{100 / H:.4f}">{out}</div>'


def compare(before, after, tone="lt", mw=None):
    """Drag to compare two versions of the same thing. Very wide pairs stack on phones instead."""
    (bs, bt), (as_, at) = before, after
    w, h = wsize(bs)
    st = f";--mw:{mw}px" if mw else ""
    wide = " wide" if w / h > 2.2 else ""
    return (f'<div class="stg cmpw t-{tone}{wide}"><div class="cmp" style="--ar:{w / h:.4f}{st}" data-cmp>'
            f'{img(bs, bt)}<div class="cmp-b">{img(as_, at)}</div><span class="cmp-h" aria-hidden="true"></span>'
            f'<span class="cmp-l">Before</span><span class="cmp-r">After</span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="Drag to compare {bt} and {at}"></div>'
            f'<p class="cmp-tip">Drag to compare · {bt} → {at}</p>'
            f'<div class="cmp-m"><figure>{img(bs, bt)}<figcaption>Before · {bt}</figcaption></figure><figure>{img(as_, at)}<figcaption>After · {at}</figcaption></figure></div></div>')


def thumbs(items, cols, tone="lt"):
    """A row of small pictures: iterations, slides, options."""
    return (f'<div class="thm rv" style="--c:{cols}">' + "".join(
        f'<figure class="t-{tone}"><div class="thm-i">{img(s, t)}</div><figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>")


# ── text pieces ──────────────────────────────────────────────────────────────

def _sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="cs-s {cls}" id="{slug}-{sid}">{html}</section>')


def head(kicker, title, text=""):
    t = f'<p class="t">{text}</p>' if text else ""
    return f'<div class="rv cs-h"><span class="lbl">{kicker}</span><h3>{title}</h3>{t}</div>'


def paras(items):
    return "".join(f'<p>{f"<b class=cf-l>{k}</b>" if k else ""}{v}</p>' for k, v in items)


def row(rid, tag, title, items, visual, split=False):
    """One idea, its words and its picture. tag is the small line above the title."""
    tx = f'<div class="cf-h"><span class="cf-n">{tag}</span><h3>{title}</h3></div><div class="cf-p">{paras(items)}</div>'
    i = f' id="{rid}"' if rid else ""
    if split:
        return f'<article class="cf sp"{i}><div class="w cf-sp"><div class="cf-tx rv">{tx}</div><div class="cf-v rv">{visual}</div></div></article>'
    return f'<article class="cf"{i}><div class="w cf-tx rv">{tx}</div><div class="w cf-v rv">{visual}</div></article>'


def impact(items, note=""):
    """The product's weight in a few real figures, first thing on the page."""
    n = f'<p class="im-n">{note}</p>' if note else ""
    return '<div class="w im-w rv"><div class="im">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items) + f"</div>{n}</div>"


def role(items):
    """What I did on this one, discipline by discipline."""
    return '<div class="w rl-w rv"><p class="k">My part</p><div class="rl">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items) + "</div></div>"


def explorer(items, start=0):
    """Click through the work: (tab, kicker, title, [(label, text)], visual)."""
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == start else "false"}" data-md="{i}"><i>{i+1:02d}</i>{it[0]}</button>' for i, it in enumerate(items))
    panes = "".join(f'<div class="xp-p{" on" if i == start else ""}" role="tabpanel" data-md="{i}"><div class="xp-tx"><span class="cf-n">{k}</span><h4>{ti}</h4>{paras(ps)}</div><div class="xp-v">{v}</div></div>'
                    for i, (tb, k, ti, ps, v) in enumerate(items))
    return f'<div class="xp rv" data-modes><div class="md-t" role="tablist">{tabs}</div><div class="xp-ps">{panes}</div></div>'


def hero(slug, statement, text, facts):
    """The design problem in one line, the product in two sentences, the facts in one row."""
    f = "".join(f"<span><i>{k}</i>{v}</span>" for k, v in facts)
    return _sec(slug, "overview", "Overview", f'<div class="w hx"><h2 class="hx-s rv">{statement}</h2><p class="hx-t rv">{text}</p><div class="hx-f rv">{f}</div></div>')


def beat(slug, bid, label, kicker, title, text, visual, split=False):
    """One design decision: what kind of design it is, the decision, one or two lines, and the work, big."""
    tx = f'<span class="bt-k">{kicker}</span><h3>{title}</h3><p>{text}</p>'
    if split:
        inner = f'<div class="w bt-sp"><div class="bt-tx rv">{tx}</div><div class="bt-v rv">{visual}</div></div>'
    else:
        inner = f'<div class="w bt-tx rv">{tx}</div><div class="bt-w rv">{visual}</div>'
    return _sec(slug, bid, label, f'<div class="bt">{inner}</div>')


def result(slug, title, text, extra=""):
    return _sec(slug, "result", "Result", f'<div class="w bt rs"><span class="bt-k">Result</span><h3>{title}</h3><p class="rs-t">{text}</p>{extra}</div>')


def intro(slug, lede, facts, band=""):
    meta = '<dl class="gl-meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts) + "</dl>"
    return _sec(slug, "overview", "Overview", f'<div class="w gl"><p class="gl-lede rv">{lede}</p><div class="rv">{meta}</div></div>{band}')


def cards(items, cls=""):
    """(title, text[, small]) as a grid of plain cards."""
    out = ""
    for it in items:
        sm = f"<i>{it[2]}</i>" if len(it) > 2 and it[2] else ""
        out += f"<li>{sm}<b>{it[0]}</b><span>{it[1]}</span></li>"
    return f'<ul class="cd rv {cls}">{out}</ul>'


def flowmap(groups, cls=""):
    """A left-to-right chain: (name, [items], note)."""
    out = []
    for name, items, note in groups:
        li = "".join(f"<span>{x}</span>" for x in items)
        nt = f"<em>{note}</em>" if note else ""
        out.append(f'<div class="fm-n"><b>{name}</b>{li}{nt}</div>')
    return f'<div class="fm rv {cls}">' + '<i class="fm-a" aria-hidden="true">→</i>'.join(out) + "</div>"


def log(items):
    """A dated decision log: (date, what, why)."""
    return '<ol class="lg rv">' + "".join(f"<li><time>{d}</time><b>{a}</b><span>{b}</span></li>" for d, a, b in items) + "</ol>"


def table(heads, rows):
    th = "".join(f"<th>{h}</th>" for h in heads)
    tr = "".join("<tr>" + "".join(f'<td data-l="{h}">{c}</td>' for h, c in zip(heads, r)) + "</tr>" for r in rows)
    return f'<div class="tb rv"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def smap(tree, cls=""):
    return f'<div class="smap rv {cls}">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"


def outcome_block(nums=(), changed=()):
    nr = ('<div class="oc-n rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>") if nums else ""
    ch = ('<ul class="oc-c rv">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in changed) + "</ul>") if changed else ""
    return nr + ch


# ───────────────────────── PAYDAY ─────────────────────────

def payday(slug):
    t = "lt"
    system = flowmap([
        ("The client's HRMS", ["Employees", "Grades and jobs", "Locations"], "Already exists"),
        ("Set up · once", ["Import, or create", "Legislations", "Payroll rules"], "Dated records"),
        ("Run · every month", ["Retro pay", "Pay run", "Pre-payment", "Approval"], "In this order"),
        ("Pay out", ["Bank transfer", "Cheque", "Cash"], "Seen before it moves"),
    ])
    return [
        hero(slug, "Payroll that runs on someone else&rsquo;s data.",
             "PayDay is white-label payroll that sits beside the HR system a company already has. It is now the payroll core of Payday Suite, an HR platform for the UAE, the GCC and India. I led its design at 4iApps, from the name to the screens.",
             [("Role", "Senior UI/UX designer, led the design team"), ("Company", "4iApps"), ("When", "2024–25"), ("Platform", "Web, white-label"), ("Status", "Live")]),
        beat(slug, "system", "System", "Product thinking", "Set up once. Run every month.",
             "People data arrives from the client&rsquo;s HRMS, or is created where it&rsquo;s missing. Payroll then runs on top of it in a fixed order, with sign-offs. Every screen follows that flow.",
             system),
        beat(slug, "setup", "Setup", "UX · setup", "One pattern for every module.",
             "Import sits beside Add New, and every module lists, adds and edits the same way. Checking what arrived from the HRMS feels identical everywhere.",
             stage([("cs-pd/nav.webp", "PayDay sidebar", 2, 4, 15, "nr"),
                    ("cs-pd/grades.webp", "Grades with Import, Add New, effective dates and status", 20, 8, 58, "pan"),
                    ("cs-pd/add-grade.webp", "Add New Grade", 70, 20, 27)], t)),
        beat(slug, "run", "The run", "UX · the monthly run", "An order that can&rsquo;t be broken.",
             "The dashboard opens on what&rsquo;s due. Inside, a stepper runs retro pay, pay run, pre-payment and approval, and the money is seen by bank, cheque and cash, with Rollback, before it moves.",
             stage([("cs-pd/run-cards.webp", "Run cards: type, status, money and headcount", 5, 6, 56),
                    ("cs-pd/payday-side.webp", "Recent actions and the next payday", 65, 4, 30)], t)),
        beat(slug, "safe", "Safeguards", "Usability", "Mistakes stopped before payday.",
             "A record that employees depend on can&rsquo;t be deleted. The dialog says why, in plain words, and Take Me There goes straight to the cause.",
             stage([("cs-pd/delete-blocked.webp", "Grade cannot be deleted as it is in use", 8, 6, 46),
                    ("cs-pd/delete-confirm.webp", "Delete Grade confirmation", 50, 42, 42)], t), split=True),
        beat(slug, "tables", "Tables", "UI", "Dense data, still calm.",
             "Status tabs carry their counts, columns hide, filters sit beside search, long values open on hover and actions live in each row.",
             stage([("cs-pd/table-controls.webp", "Column picker, filters, hover list, row menu and a toast", 3, 5, 62, "pan"),
                    ("cs-pd/status-tabs.webp", "Loans and advances with status tabs", 44, 40, 53, "pan")], t)),
        beat(slug, "brand", "Brand", "Brand", "A name, a logo, a face.",
             "I named it PayDay, drew the logo and designed the sales brochure. White-label means the sign-in carries the client&rsquo;s brand, next to pieces of the real product.",
             thumbs([(f"pd/brochure-{i}.webp", n) for i, n in enumerate(["Brochure cover", "What PayDay does", "Modules", "Back cover"], 1)], 4, "dk")
             + thumbs([("cs-pd/login-9a.webp", "Sign-in"), ("cs-pd/login-9c.webp", "Sign-up")], 2, "dk")),
        result(slug, "Live, and grown into a suite.",
               'PayDay&rsquo;s payroll is live for B2B clients and has grown into a full HR suite at <a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>. This page covers my work up to May 2025.'),
    ]


# ───────────────────────── HANDDY ─────────────────────────

def handdy(slug):
    t = "lt"
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    sm = '<div class="smap hd-map">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    people = explorer([
        ("Employee", "Employee", "“How did my week go?”",
            [("", "Four big numbers answer it, each with its change from last week. One Me / Team switch gives a manager the same answer for the whole team.")],
            stage([("cs-hd/switch.webp", "Insights with the Me / Team switch", 4, 7, 46), ("cs-hd/kpi.webp", "The four headline numbers", 4, 17, 92)], t)),
        ("Manager", "Team manager", "“Who&rsquo;s in, and is anyone late?”",
            [("", "Everyone is measured against their own shift, so nobody is judged against nine o&rsquo;clock. Status is colour and a word, readable without colour.")],
            stage([("cs-hd/working-status.webp", "Who is working today (names blurred)", 5, 6, 90, "pan")], t)),
        ("Admin", "Admin", "“What counts as work here?”",
            [("", "Every app and website is marked productive, unproductive, neutral or unclassified, per business unit. Settings fall into four plain groups.")],
            stage([("cs-hd/classification.webp", "Classifying apps and websites (names blurred)", 3, 5, 62, "pan"), ("cs-hd/settings-ia.webp", "The four settings groups", 32, 40, 64)], t)),
    ])
    return [
        hero(slug, "The answer, before the detail.",
             "Handdy tracks the working day: a desktop tracker, a mobile app that clocks people in by geofence, and a web app where it&rsquo;s all read. That web app had grown page by page. I redesigned it from top to bottom.",
             [("Role", "UI/UX designer, full redesign"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app"), ("Status", "Live")]),
        beat(slug, "map", "Structure", "Information architecture", "Eight modules. Every page has a home.",
             "Every feature got one place in one sidebar. Inside a module, pages sit as tabs under one filter bar for team, person, time zone and dates.",
             sm),
        beat(slug, "people", "Three people", "UX", "Three people, three questions.",
             "Each screen is built around the question one person brings to it. Switch between them.",
             people),
        beat(slug, "timesheet", "Timesheet", "UI", "Time as a timeline.",
             "A thin coloured edge carries the kind of time, weekends read Week Off, and every day is totalled underneath. The same blocks fold into a month.",
             stage([("cs-hd/ts-final.webp", "Timesheet week view", 4, 5, 50), ("cs-hd/ts-month.webp", "Timesheet month view", 40, 22, 56)], t)),
        result(slug, "Live, on this design.", "Handdy runs on this redesign today. Names in the tables are blurred and client names are kept off this page."),
    ]


# ───────────────────────── BREAKTHROUGHS ─────────────────────────

def breakthroughs(slug):
    t = "dk"
    modes = [("Locked", "Access is paused.", "Know why, and who to call.", "An alert and the support number, nothing else.", "locked"),
             ("Journey Support", "About to join.", "A first step.", "A card to book the journey call, and programmes to RSVP for.", "support"),
             ("Preparation", "Getting ready.", "The right content.", "Learning by theme and the programme's video.", "preparation"),
             ("Installation Event", "Arriving at the event.", "Feel welcome, know the rules.", "A welcome to the arena and live snippets.", "installation"),
             ("Event", "On the day.", "Today's schedule and what's next.", "The day's timing, RSVP cards and the queue.", "event"),
             ("Integration", "Just after the event.", "Keep it going.", "Congratulations and a curated playlist.", "integration"),
             ("Investment", "Next stage.", "Clarity on payments.", "A message that the journey payments are scheduled.", "investment"),
             ("Performance", "Practising.", "See progress.", "Streaks, goals and how far to the next level.", "performance"),
             ("Defaulted", "Access limited.", "Know what to do.", "An alert and the support number.", "defaulted")]
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 4 else "false"}" data-md="{i}"><i>{i+1:02d}</i>{n}</button>' for i, (n, *_r) in enumerate(modes))
    panes = "".join(
        f'<div class="md-p{" on" if i == 4 else ""}" role="tabpanel" data-md="{i}"><div class="md-ph">{img(f"cs-bt/m-{k}.webp", n + " mode")}</div>'
        f'<div class="md-tx"><span class="cf-n">Mode {i+1:02d} of 09</span><h4>{n}</h4><p>{w} They need: {ne.lower()}</p><p class="md-d">{de}</p></div></div>'
        for i, (n, w, ne, de, k) in enumerate(modes))
    switcher = f'<div class="md" data-modes><div class="md-t" role="tablist" aria-label="Modes">{tabs}</div><div class="md-ps">{panes}</div></div>'
    return [
        hero(slug, "A home that changes with you.",
             "Breakthroughs is Antano &amp; Harini&rsquo;s community app: participants share what changed for them, follow their programme and confirm events. My redesign is the app they use today, on iPhone, iPad and Mac.",
             [("Role", "UI/UX designer, app redesign"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"), ("Status", "Live")]),
        beat(slug, "modes", "Nine modes", "Product thinking", "Nine modes, one next step.",
             "The same person needs different things a month apart, so the home follows their stage in the programme. Pick a mode.",
             switcher),
        beat(slug, "day", "Event day", "UX", "The waiting moves onto the phone.",
             "Answer once and change your mind later, get a token and your place in the queue, and a reminder the evening before.",
             stage([("cs-bt/rsvp.webp", "RSVP cards", 5, 4, 21, "ph"), ("cs-bt/queue.webp", "Ready For Consultation, queue position 12", 31, 12, 38), ("cs-bt/lock-notify.webp", "The reminder", 74, 6, 21, "ph")], t)),
        beat(slug, "post", "The post", "UI", "A post with a shape.",
             "A breakthrough is two parts, the old pattern and the new behaviour. Two prompts do half the writing, so more people share.",
             stage([("cs-bt/post-pattern.webp", "A breakthrough post", 8, 8, 84)], t), split=True),
        beat(slug, "before", "Before / after", "Before and after", "From a feed with a button to a home that knows you.",
             "The mode used to be a button in the corner of a feed. Now it lives in the header and the top of the home follows it.",
             compare(("cs-bt/v1-home.webp", "before"), ("cs-bt/v3-home.webp", "now, live"), t, 380), split=True),
        result(slug, "The redesign is the live app.", "Participants&rsquo; photos and names are blurred or cropped out."),
    ]


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def osai(slug):
    t = "dk"
    return [
        hero(slug, "A record you own twice.",
             "Osai Kekkudho is Pradeep Kumar&rsquo;s album on vinyl. Each copy mints its owner a digital imprint, so the record plays on their phone too. Most buyers had never touched a crypto wallet, so it had to feel as simple as the vinyl.",
             [("Role", "Experience, UX, web, packaging and art"), ("For", "Pradeep Kumar · Poorvaa"), ("When", "2025–26"), ("Development", "Zaytrics"), ("Status", "Live")]),
        beat(slug, "card", "Side A", "Side A · print", "The card is the manual.",
             "The steps are printed inside the card, beside that copy&rsquo;s own key, and the facing page holds the recovery phrase. Help sits where the task happens.",
             stage([("cs-ok/card-outside.webp", "Outside of the card", 50, 33, 46), ("cs-ok/card-inside.webp", "Inside: the steps, the key and the recovery phrase", 4, 5, 64)], t)),
        beat(slug, "portal", "Side B", "Side B · UX", "Scan it, or type six digits.",
             "The QR code comes first and the 6-digit key is an equal second way. A passkey signs people in: no wallet app, no seed phrase.",
             stage([("cs-ok/portal-key.webp", "Scan the QR code, or enter the 6-digit key", 4, 5, 92)], t)),
        beat(slug, "mint", "Mint", "Usability", "One warning, one button.",
             "The flow stops once, to say the only thing that can really go wrong: keep your recovery phrase. Then, Mint your digital imprint.",
             stage([("cs-ok/mint-state.webp", "Mint your digital imprint", 4, 5, 92)], t)),
        beat(slug, "player", "Player", "UI", "It still plays like a record.",
             "The player is a disc, the album art in motion. The record&rsquo;s page reads like a sleeve, with the token and full credits.",
             stage([("cs-ok/player.webp", "The player", 4, 4, 60), ("cs-ok/credits.webp", "The record's page, like a sleeve", 38, 36, 58)], t)),
        beat(slug, "teach", "Walkthrough", "Content", "Taught on Instagram.",
             "One action per slide, in the same words as the buttons, so every screen looks familiar when people reach it.",
             thumbs([("cs-ok/mint-1.webp", "The title"), ("cs-ok/mint-3.webp", "Connect wallet"), ("cs-ok/mint-5.webp", "Save your identity"),
                     ("cs-ok/mint-8.webp", "Minted"), ("cs-ok/mint-9.webp", "Identity settings"), ("cs-ok/mint-10.webp", "Recovery phrase")], 6, t)),
        result(slug, "Edition 1 found its owners.",
               "Sold online and at listening sessions in Chennai, Bengaluru and Auroville from July 2025.",
               thumbs([("ok/album-art.webp", "Album art"), ("ok/art-1.webp", "Campaign art"), ("ok/sessions.webp", "Listening sessions")], 3, t)),
    ]


# ───────────────────────── BEACON ─────────────────────────

def beacon(slug):
    t = "lt"
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    walk = explorer([
        ("Name", "Name the company", "The name and its ending, together.",
            [("", "Founders rarely know the legal endings, so the designator is a list right beside the name.")],
            stage([("cs-bc/designator.webp", "Company name with the designator list open", 12, 6, 76)], t)),
        ("Agent", "Appoint an agent", "Explained where it&rsquo;s asked.",
            [("", "One line on what a registered agent is, three ticks on what to know, then the choice.")],
            stage([("cs-bc/agent.webp", "Appoint your state-required Registered Agent", 5, 5, 90, "pan")], t)),
        ("Address", "Address on record", "Reuse what they already gave.",
            [("", "A choice of three addresses, two already filled in.")],
            stage([("cs-bc/address-record.webp", "Address you want on record with the state", 5, 5, 90, "pan")], t)),
        ("Extras", "Extras and the total", "No surprise at the end.",
            [("", "A short list with one Add each, and a running total beside every step.")],
            stage([("cs-bc/addons.webp", "Additional offers and the order summary", 5, 5, 90, "pan")], t)),
    ])
    ba = (f'<div class="ba"><figure><div class="ba-i">{img("cs-bc/v1-checkout.webp", "Before: four steps on one card")}</div><figcaption><b>Before</b>Four steps on one card</figcaption></figure>'
          f'<figure><div class="ba-i">{img("cs-bc/address-record.webp", "After: one question per step")}</div><figcaption><b>After</b>One question per step, the total beside it</figcaption></figure></div>')
    return [
        hero(slug, "One legal question at a time.",
             "Beacon helps people in the US form a company online, and the hard part is legal words asked at the moment of paying. I made a website template their own, mapped the whole site and designed the formation flow.",
             [("Role", "UI/UX designer, freelance"), ("Client", "Beacon Inc"), ("When", "2025"), ("Scope", "Website, IA, formation flow")]),
        beat(slug, "before", "Before / after", "UX", "Four steps on one card, or one question at a time.",
             "The checkout now asks one thing per step, and the order summary stays beside every step.", ba),
        beat(slug, "checkout", "The checkout", "UX · step by step", "Where founders stall, and what the design does.",
             "Step through it.", walk),
        beat(slug, "site", "The site", "Information architecture", "Thirty-plus pages, mapped first.",
             "Four menu sections, and guides grouped by where the founder is: planning, growing or running the business.", smap(tree)),
        beat(slug, "packages", "Packages", "UI", "Packages, side by side.",
             "Three packages with ticks, so the difference reads in a glance.",
             stage([("cs-bc/packages.webp", "Standard, Premium and All-inclusive compared", 22, 4, 56)], t), split=True),
        result(slug, "Handed over, ready to build.", "A Figma file for every page, a design-decisions PDF and notes for development."),
    ]


# ───────────────────────── SHOW CALLER ─────────────────────────

def show_caller(slug):
    t = "dk"
    def kc(*k):
        return "".join(f"<kbd>{x}</kbd>" for x in k)
    keymap = [("Transport", [(kc("Space"), "Go: next cue"), (kc("Shift", "Space"), "Back"), (kc("]"), "Next song"), (kc("V"), "Hold"), (kc("Esc"), "Standby")]),
              ("Views", [(kc("1"), "Caller view"), (kc("2"), "Cue list"), (kc("3"), "Stage plot"), (kc("P"), "Plot in its own window")]),
              ("Safety", [(kc("L"), "Lock the show"), (kc("Ctrl", "Z"), "Undo"), (kc("Ctrl", "S"), "Export the show"), (kc("?"), "Every shortcut")])]
    keys = '<div class="kb kb3">' + "".join(f'<div><p class="k">{g}</p><ul>' + "".join(f"<li><span>{k}</span>{a}</li>" for k, a in it) + "</ul></div>" for g, it in keymap) + "</div>"
    return [
        hero(slug, "Read it in a second. Drive it with one key.",
             "When a concert is filmed, a spotter beside the camera director calls shots from the music. I designed and built Show Caller for our camera desk at Pradeep Kumar&rsquo;s shows. It runs on one laptop, with no network.",
             [("Role", "Product design and front-end"), ("For", "Pradeep Kumar Live broadcasts"), ("When", "2026"), ("Stack", "React, TypeScript"), ("Used at", "The Ireland show")]),
        beat(slug, "glance", "Now, next, who", "UX", "Now, next, who.",
             "The spotter glances for about a second while listening to the band. The top of the screen shows only the live cue, the sound to listen for and who to frame, with the next cue beside it.",
             stage([("cs-sc/full-live.webp", "The caller view during a song", 3, 4, 94, "pan")], t)),
        beat(slug, "hold", "Hold", "Interaction", "Hold is a state, not a note.",
             "When the band loops, one key turns the cue yellow. It clears itself when the cue moves on, so a stale hold can&rsquo;t exist.",
             compare(("cs-sc/live-head.webp", "running"), ("cs-sc/vamp-head.webp", "holding"), t)),
        beat(slug, "plot", "Stage plot", "UI", "Point at the person.",
             "The plot lights who the current cue calls and outlines who&rsquo;s next. It can pop out onto a screen the director sees.",
             stage([("cs-sc/plot.webp", "Stage plot with the called and on-deck players", 14, 4, 72)], t), split=True),
        beat(slug, "safe", "Safety", "Usability", "The safe thing is the default.",
             "Space can&rsquo;t fire twice, keys stand down while typing, L locks the show, and closing the laptop loses nothing.",
             keys),
        result(slug, "The Ireland show ran on it.", "285 cues across 38 songs, called live from one laptop."),
    ]


# ───────────────────────── OUTREACH ─────────────────────────

def outreach(slug):
    t = "dk"
    tree = [("News", ["Current disaster updates", "News articles", "Bookmark / share", "Upcoming / forecast"]),
            ("Seek help", ["Report emergency", "Emergency contact", "Preventive measures", "Reach out to a source"]),
            ("Volunteer / donate", ["Relief funds", "Various NGOs", "Volunteer", "Donation links"])]
    sides = explorer([
        ("Needing help", "Someone in trouble", "News, what to do and who to call, on one screen.",
            [("", "Emergency numbers call in one tap and work without mobile data.")],
            stage([("cs-or/home.webp", "OutReach home", 36, 3, 28, "ph")], t, 3)),
        ("Giving help", "Someone who wants to help", "A place, a time and one button.",
            [("", "Live relief drives nearby, each with Volunteer, and every drive on a map.")],
            stage([("cs-or/live.webp", "Volunteer: live support and donations", 18, 3, 30, "ph"), ("cs-or/map.webp", "A relief drive on the map", 54, 12, 26, "ph")], t, 3)),
    ])
    return [
        hero(slug, "Help exists. Finding it is the hard part.",
             "OutReach is my concept for disaster response, started from the Chennai floods and the Turkey–Syria earthquake appeal. One app connects people who need help with people ready to give it.",
             [("Type", "UX study, app concept"), ("Scope", "Research, structure, wireframes, UI"), ("For", "Anyone aged 16–65")]),
        beat(slug, "sides", "Two sides", "UX", "One app, two people.",
             "Someone in trouble and someone who wants to help use the same four buttons.",
             f'<div class="dk-pill">{img("cs-or/dock.webp", "The dock")}</div>' + sides),
        beat(slug, "map", "Structure", "Information architecture", "Home branches three ways.",
             "News, seek help, and volunteer or donate. Each branch holds four things.",
             f'<p class="smh">Home screen</p>{smap(tree, "c3")}'),
        beat(slug, "wire", "Wireframes", "UX", "Asking for help, one question per screen.",
             "Short steps instead of one long form, then the outcome as a list or on a map.",
             stage([("cs-or/wf-request.webp", "Request flow wireframes", 3, 5, 94)], t) + stage([("cs-or/wf-browse.webp", "Browse wireframes", 12, 5, 76)], t)),
        result(slug, "A concept, end to end.", "Research, structure, wireframes and UI. It hasn&rsquo;t been built."),
    ]
