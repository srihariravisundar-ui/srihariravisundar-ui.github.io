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


# ───────────────────────── PAYDAY: a system, not screens ─────────────────────────

def payday(slug):
    t = "lt"
    system = flowmap([
        ("The client's HRMS", ["Employees", "Grades and jobs", "Locations"], "Already exists. PayDay doesn't replace it."),
        ("Set up · once", ["Import, or create what's new", "Legislations", "Payroll definitions, elements, tables"], "Every record dated, for all or some business units."),
        ("Run · every month", ["Retro pay", "Pay run", "Pre-payment", "Approval"], "In this order, and only this order."),
        ("Pay out", ["Bank transfer", "Cheque", "Cash"], "Seen, and reversible, before it moves."),
    ])
    roles = cards([
        ("Super admin", "Full control of the system, user accounts and settings.", "Role"),
        ("Admin", "Employee records, payroll processing, compliance.", "Role"),
        ("Finance manager", "Financial transactions and payroll accuracy.", "Role"),
        ("Analyst", "Payroll data, reports and insights.", "Role"),
    ], "c4")
    access = flowmap([
        ("Application", [], ""), ("Functions", [], ""),
        ("Menu entries", ["Full access", "Create", "Edit", "Delete", "Read only"], ""),
        ("Menus", [], ""), ("Roles", ["Request group", "Business group"], ""),
        ("Users", ["Effective dates", "Security PIN", "More than one role"], ""),
    ], "sm")
    patterns = explorer([
        ("Import, then check", "Every setup module", "Import beside Add New.",
            [("What it does", "Data that already lives in the HRMS is imported; anything missing is created here. Grades, jobs, job families, enterprises, legislations and locations all use the same list and the same add, edit and view, so checking what arrived works the same way everywhere."),
             ("Why", "Nothing is typed twice, and learning one module teaches all of them.")],
            stage([("cs-pd/nav.webp", "PayDay sidebar: Overview, Management, Service", 2, 4, 15, "nr"),
                   ("cs-pd/grades.webp", "Grades with Import, Add New, effective dates and status", 20, 8, 58, "pan"),
                   ("cs-pd/add-grade.webp", "Add New Grade: dates, business units and status", 70, 20, 27)], "lt")),
        ("The monthly run", "Dashboard and Flows &amp; Processes", "A run that can't go out of order.",
            [("What it does", "A card per run, regular, final settlement or off-cycle, with gross, deductions, net pay and headcount, and the next payday pinned above the calendar. Inside, a stepper: legislation, retro pay, pay run, pre-payment, approval. Pre-payment shows the split by bank transfer, cheque and cash, with Rollback beside Request Authorization."),
             ("Why", "The order can't be skipped, and the money is seen before it moves.")],
            stage([("cs-pd/run-cards.webp", "Run cards: type, status, money and headcount", 5, 6, 56),
                   ("cs-pd/payday-side.webp", "Recent actions and the next payday", 65, 4, 30)], "lt")),
        ("Safe deletes", "Any record in use", "Data in use can't disappear.",
            [("What it does", "Deleting a grade that's in use is blocked, with the reason in plain words and Take Me There to fix it where it's used. A free record gets a second dialog that says it can't be undone."),
             ("Why", "The mistake is prevented instead of discovered on payday, and there's always a way forward.")],
            stage([("cs-pd/delete-blocked.webp", "Grade cannot be deleted as it is in use, with Take Me There", 8, 6, 46),
                   ("cs-pd/delete-confirm.webp", "Delete Grade confirmation", 50, 42, 42)], "lt")),
        ("Finding exceptions", "Every list", "Tables built for the exceptions.",
            [("What it does", "Status tabs carry their counts. Columns can be hidden, filters sit beside search, long values open on hover, row actions live in each row's menu, and a toast confirms each change."),
             ("Why", "Admins come looking for what's pending, rejected or on hold; that's one tap away.")],
            stage([("cs-pd/table-controls.webp", "Column picker, filters, hover list, row menu and a toast", 3, 5, 62, "pan"),
                   ("cs-pd/status-tabs.webp", "Loans and advances with status tabs and counts", 44, 40, 53, "pan")], "lt")),
    ])
    why = table(["The payroll problem", "What PayDay does about it"], [
        ["Data errors from manual entry and outdated records", "Real-time validations and proactive alerts, on data that's imported, not retyped"],
        ["Compliance gaps in statutory rules such as GOSI, PF/ESI and WPS", "Statutory rules built in, and kept up to date per country"],
        ["Security risks from weak access control", "Role-based access down to each menu entry, with audit trails"],
        ["Delays between HR, attendance and payroll", "API-based integration with HR, finance and WPS"],
    ])
    OC = ('PayDay&rsquo;s payroll is live for B2B clients in a customised format. It has since grown into a bigger HR suite at '
          '<a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>; this page covers my work up to May 2025.')
    return [
        intro(slug,
            "PayDay is the payroll core of what is now Payday Suite, a hire-to-retire HR platform for the UAE, the GCC and India. It sits beside the HR system a company already has: people data comes in from that HRMS, PayDay runs payroll on top of it every month, under the client's own brand. "
            "I was the senior designer at 4iApps and led a small design team.",
            [("Role", "Senior UI/UX designer · led a small design team"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"),
             ("Platform", "Web app, white-label"), ("Status", "Live for B2B clients, in a customised format")],
            role([("Product &amp; brand", "Named it PayDay, drew the logo and designed the sales brochure."),
                  ("UX", "Mapped every workflow, then designed the setup modules, roles and access, and the monthly pay run."),
                  ("UI", "Screens built on Minimal UI, an MUI kit, with our own components, so one set of patterns served every module."),
                  ("Usability", "Guardrails where a mistake costs a salary: data in use can't be deleted, the run can't go out of order, money can be rolled back.")])),
        _sec(slug, "why", "The problem",
            f'<div class="w sx">{head("The problem", "Payroll is where a mistake costs someone their salary.", "Companies across the GCC and India run payroll against strict statutory rules, on people data that lives in another system. PayDay was built to close the gaps that cause wrong pay and failed compliance.")}{why}</div>'),
        _sec(slug, "system", "The system",
            f'<div class="w sx">{head("The system", "Payroll runs on someone else&rsquo;s data.", "A client&rsquo;s employees, grades, jobs and locations already live in its HRMS. PayDay takes them in once, adds each country&rsquo;s rules, then runs payroll every month in a fixed order with sign-offs. If a record is wrong or a step is skipped, someone is paid the wrong amount. The design follows the data, left to right.")}{system}</div>'),
        _sec(slug, "roles", "Roles",
            f'<div class="w sx">{head("Who does what", "Four roles, and access down to each menu entry.", "Payroll touches salaries, so access is designed, not assumed. The super admin builds roles from menus, and every menu entry has its own access level.")}{roles}'
            f'<p class="k sx-k rv">How access is built</p>{access}</div>'),
        _sec(slug, "patterns", "Patterns",
            f'<div class="w sx">{head("Four patterns", "The same moves, in every module.", "Payroll has dozens of setup modules. Instead of designing each one, we designed four patterns and used them everywhere. Pick one to see it on the real screens.")}{patterns}</div>'),
        _sec(slug, "brand", "Brand",
            f'<div class="w sx">{head("Brand", "A name, a logo and a sales story.", "I named it PayDay, drew the logo and designed the sales brochure. Because it&rsquo;s white-label, the sign-in carries the client&rsquo;s brand next to pieces of the real product.")}'
            + thumbs([(f"pd/brochure-{i}.webp", n) for i, n in enumerate(["Brochure cover", "What PayDay does", "Modules", "Back cover"], 1)], 4, "dk")
            + thumbs([("cs-pd/login-9a.webp", "Sign-in"), ("cs-pd/login-9c.webp", "Sign-up")], 2, "dk") + "</div>"),
        _sec(slug, "outcome", "Outcome",
            f'<div class="w oc">{head("Outcome", "Live, white-label, and grown into a suite.", OC)}'
            + outcome_block(changed=[("For payroll admins", "Setup is import and check, and the monthly run can't be done out of order."),
                                     ("For finance", "The money is seen, and can be rolled back, before it's authorised."),
                                     ("For the business", "A white-label payroll that's live and grew into a larger HR suite.")]) + "</div>"),
    ]


# ───────────────────────── HANDDY: a redesign ─────────────────────────

def handdy(slug):
    t = "lt"
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    sm = '<div class="smap hd-map rv">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    principles = cards([
        ("Everything has one place.", "Eight modules in one sidebar. Inside a module, its pages sit as tabs with one filter bar for team, person, time zone and dates.", "01"),
        ("The essentials first.", "Each screen leads with the few things that answer the question. The detail sits underneath, for when it's needed.", "02"),
        ("Bigger and bolder.", "Fewer things on screen, and the numbers that matter set large.", "03"),
        ("Time as a timeline.", "Timesheets as timeline sheets and blocks people can read, instead of rows of figures.", "04"),
    ], "c4 big")
    qs = explorer([
        ("Employee", "Employee · and, one switch later, a manager", "“How did my week go?”",
            [("The answer", "Insights opens on four big numbers, time worked, productive hours, unproductive hours and productivity, each with its change from last week. The charts underneath explain them."),
             ("For a manager", "Every module has the same Me / Team switch at the top, so the same screen answers the question for the whole team.")],
            stage([("cs-hd/switch.webp", "Insights with the Me / Team switch", 4, 7, 46), ("cs-hd/kpi.webp", "The four headline numbers", 4, 17, 92)], t)),
        ("Team manager", "Team manager · every morning", "“Who's in, and is anyone late?”",
            [("The answer", "Who is working today measures each person against their own shift: on time, early or late, then online, offline, idle or logged in."),
             ("Why it's fair", "Teams work day, evening and noon shifts, so nobody is judged against nine o'clock. Colour carries the status and the word is always written beside it (WCAG 1.4.1).")],
            stage([("cs-hd/working-status.webp", "Who is working today (names blurred)", 5, 6, 90, "pan")], t)),
        ("Admin", "Admin · setting up", "“What counts as work here?”",
            [("The answer", "Admins mark every app and website as productive, unproductive, neutral or unclassified, per business unit, in its own module."),
             ("The settings", "Four plain groups: general, user management, application and leave. Individual settings override global ones.")],
            stage([("cs-hd/classification.webp", "Classifying apps and websites (names blurred)", 3, 5, 62, "pan"), ("cs-hd/settings-ia.webp", "The four settings groups", 32, 40, 64)], t)),
    ])
    rounds = ""
    return [
        intro(slug,
            "Handdy is employee monitoring and time-tracking software. A desktop tracker records the working day, a mobile app clocks people in and out by geofence and GPS, and the web app is where employees, managers and admins read it all and act on it. "
            "That web app had grown page by page, with no order to it. I redesigned it from top to bottom.",
            [("Role", "UI/UX designer · full redesign of the web app"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app"), ("Status", "Live, with small updates since")],
            role([("Information architecture", "A sprawl of pages reorganised into eight modules, pages as tabs, one filter bar."),
                  ("UX", "Every screen built around one person's question: employee, manager or admin."),
                  ("UI", "Bigger, bolder numbers, timesheets as timeline blocks, status as colour plus words."),
                  ("Usability", "Lateness judged against each person's own shift, and status readable without colour.")])),
        _sec(slug, "principles", "Principles",
            f'<div class="w sx">{head("Why redesign", "A plethora of pages, and nothing stood out.", "Each person came to the app with one question and had to hunt for the answer, through dense data shown small. The redesign was about the outlook: make it easy to get to what you want, and keep only the essentials in front of you. Four rules came out of that.")}{principles}</div>'),
        _sec(slug, "map", "The map",
            f'<div class="w sx">{head("The new map", "Eight modules. Every page has a home.", "Every feature got a place in one sidebar, grouped by the job it does. This is the structure the whole redesign hangs on.")}{sm}</div>'),
        _sec(slug, "questions", "Three questions",
            f'<div class="w sx">{head("Three people, three questions", "Each person gets the answer before the detail.", "Switch between them to see the question each one brings, and the screen that answers it.")}{qs}</div>'),
        _sec(slug, "timesheet", "The timesheet",
            row(f"{slug}-ts", "Everyone · every week", "A week you read like a timeline.",
                [("", "A thin coloured edge carries the kind of time, weekends read Week Off, and work and break hours are totalled under every day. The same blocks fold into a month, and the view opens by day, week or month."),
                 ("Why", "Colour and position carry the meaning, so a week reads at a glance instead of being studied.")],
                stage([("cs-hd/ts-final.webp", "Timesheet week view", 4, 5, 50), ("cs-hd/ts-month.webp", "Timesheet month view", 40, 22, 56)], t))),
        _sec(slug, "outcome", "Outcome",
            f'<div class="w oc">{head("Outcome", "Live, on this design.", "Handdy runs on this redesign today, with small updates since. Names in the tables are blurred and client names are kept off this page.")}'
            + outcome_block(changed=[("For employees", "Their own day and week, answered first."), ("For managers", "Who's in, judged fairly against each shift, on the same screens as their own."),
                                     ("For admins", "Eight clear modules, and the rule behind every number in plain sight.")]) + "</div>"),
    ]


# ───────────────────────── BREAKTHROUGHS: an app that changes with you ─────────────────────────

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
        f'<div class="md-tx"><span class="cf-n">Mode {i+1:02d} of 09</span><h4>{n}</h4>{paras([("Where they are", w), ("What they need", ne), ("What the home shows", de)])}</div></div>'
        for i, (n, w, ne, de, k) in enumerate(modes))
    switcher = f'<div class="md rv" data-modes><div class="md-t" role="tablist" aria-label="Modes">{tabs}</div><div class="md-ps">{panes}</div></div>'
    day = cards([
        ("RSVP", "Upcoming programmes sit on the home as cards that ask one question: are you coming? Cities are listed with their dates, plus Not attending any. Answered cards say so and offer Revert choice; a note says dates may still move.", "Weeks before"),
        ("The evening before", "A notification says when the consultation sessions start and to come rested.", "Day −1"),
        ("Token and queue", "Confirming turns the stage card into a token and a place in the queue. If you miss your turn, you stay at the top.", "On the day"),
        ("Walk-in clinic", "A chip under your name when it's open. The consent form comes first, then an appointment, a date and a morning or evening slot; leaving midway warns that the pre-process restarts.", "On the day"),
    ], "c4")
    notes = [("18%", "A progress indicator: how much of the stage is left."),
             ("25%", "A prompt when someone hasn't posted a breakthrough for a while, with a button to post one."),
             ("34%", "A stage indicator: overall progress and what comes next, to spark curiosity."),
             ("48%", "All four metrics and the progress level in one place.")]
    annot = (f'<div class="an rv"><div class="an-im">{img("cs-bt/tracker-wire.webp", "Annotated Performance mode wireframe")}</div><ol class="an-n">'
             + "".join(f'<li style="--y:{y}"><b>{i+1}</b><span>{tx}</span></li>' for i, (y, tx) in enumerate(notes)) + "</ol></div>")
    return [
        intro(slug,
            "Breakthroughs is Antano &amp; Harini's community app, on the App Store for iPhone, iPad and Mac. Participants share what changed for them in a feed, follow their journey through a programme, confirm events and slots, and get playlists picked for them. "
            "My redesign is the app they use today.",
            [("Role", "UI/UX designer · app redesign"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"), ("Status", "Live, with small updates since")],
            role([("Product", "One static home became a home that changes with the participant's stage: nine modes."),
                  ("UX", "The event flows: RSVP by city and date, token and queue, the walk-in clinic."),
                  ("UI", "The post format, old pattern and new behaviour, and the app's dark, colourful look."),
                  ("Usability", "One next step at the top of the home, and every answer can be changed later.")])),
        _sec(slug, "post", "The post",
            row("", "The idea the app is named after", "A breakthrough is a before and after.",
                [("", "The app is named after its main post. A breakthrough has two parts, the old pattern and the new behaviour, in the participant's own words. Achievement posts and event photos share the same feed."),
                 ("Why a shape", "Writing about yourself in a blank box is hard. Two prompts do half the writing, so more people share, and the feed fills with real change.")],
                stage([("cs-bt/post-pattern.webp", "A breakthrough post: old pattern, new behaviour", 8, 8, 84)], t), split=True)),
        _sec(slug, "modes", "Nine modes",
            f'<div class="w sx">{head("The home changes with you", "Nine modes, one next step.", "The same person needs different things a month apart. I mapped a participant&rsquo;s whole programme into modes; the mode lives in the header, and the top of the home changes with it. Pick a mode to see its home.")}{switcher}</div>'),
        _sec(slug, "day", "Event day",
            f'<div class="w sx">{head("Event day", "A crowd at the desk helps nobody.", "Diagnostics days mean a long wait for a consultation. The app moves the waiting onto people&rsquo;s phones, one step at a time.")}{day}</div>'
            + f'<div class="w sx-x rv">{stage([("cs-bt/rsvp.webp", "Plan Your Journey Ahead: RSVP cards", 5, 4, 21, "ph"), ("cs-bt/queue.webp", "Ready For Consultation, queue position 12", 31, 12, 38), ("cs-bt/lock-notify.webp", "The notification the evening before", 74, 6, 21, "ph")], t)}</div>'),
        _sec(slug, "before", "Before / after",
            row("", "The home, before and after", "From a feed with a button to a home that knows your stage.",
                [("Before", "The mode was a button in the corner of a feed."),
                 ("Now", "The mode lives in the header, a walk-in clinic chip appears when you need it, and the top of the home follows your stage. Home, Explore, Solar Voice, EI Flix and Journal stay one tap away.")],
                compare(("cs-bt/v1-home.webp", "before"), ("cs-bt/v3-home.webp", "now, live"), t, 380))),
        _sec(slug, "outcome", "Outcome",
            f'<div class="w oc">{head("Outcome", "The redesign is the live app.", "Breakthroughs runs on this redesign today, with small updates since. Participants&rsquo; photos and names are blurred or cropped out.")}'
            + outcome_block(changed=[("For participants", "The next step for their stage is always at the top of the home."), ("For the event team", "The queue lives on people's phones, not at the desk."),
                                     ("For the community", "Posts with a shape, so sharing a change is easy.")]) + "</div>"),
    ]


# ───────────────────────── OSAI KEKKUDHO: told like a record ─────────────────────────

def osai(slug):
    t = "dk"
    def side(letter, name, text):
        return f'<div class="w sd rv"><span class="sd-l">Side {letter}</span><div><h3>{name}</h3><p class="t">{text}</p></div></div>'
    roads = flowmap([
        ("Hears about it", ["Instagram", "YouTube", "Friends and family", "A listening session"], ""),
        ("Online", ["osaikekkudho.com", "Buys on the shop"], "Shopify sells and ships the record."),
        ("With the vinyl", ["Opens the card", "Scans the QR code"], "Lands on the portal."),
        ("Owns it", ["Mints the imprint", "Plays it anywhere"], "The Internet Computer holds the licence."),
    ])
    return [
        intro(slug,
            "Osai Kekkudho is Pradeep Kumar's album on vinyl. Every copy has a card that mints its owner a digital imprint: a personal listening licence, so the record plays on their phone too. "
            "Most buyers had never touched a crypto wallet, and they'd be holding a record, not a phone. I worked on the album art, the packaging, the minting experience and the website.",
            [("Role", "Product, packaging &amp; web"), ("For", "Pradeep Kumar · Poorvaa"), ("When", "2025–26"), ("Development", "Zaytrics"), ("Status", "Live")],
            role([("Experience", "One path across a vinyl, a printed card and a website."),
                  ("UX", "The minting flow: QR code or 6-digit key, passkey sign-in, one warning, one button."),
                  ("UI &amp; web", "The website and portal screens, the player and the record's page."),
                  ("Print &amp; art", "Album art, packaging, and the card that is also the manual.")])),
        _sec(slug, "side-a", "Side A · the object",
            side("A", "The object in your hands.", "Before anything happens on a screen, the buyer is holding a record and a card. So the experience starts on paper.")
            + row("", "A1 · Unboxing", "The card is the manual.",
                  [("", "The steps are printed inside the card, next to that copy's own key, with a picture of each screen. The facing page has space to write down the recovery phrase, so the card becomes the safe place to keep it."),
                   ("Why", "Help sits exactly where the task happens, on paper the buyer already has.")],
                  stage([("cs-ok/card-outside.webp", "Outside of the card, line art", 50, 33, 46), ("cs-ok/card-inside.webp", "Inside: five steps, the key and the recovery phrase", 4, 5, 64)], t))
),
        _sec(slug, "side-b", "Side B · the screen",
            side("B", "The screen, made as simple as the card.", "Web3 usually means a wallet app, a seed phrase and a lot of new words. The portal asks for none of them up front.")
            + row("", "B1 · Getting in", "Scan the card, or type six digits.",
                  [("", "The portal asks for the card's QR code first and offers the 6-digit key as an equal second way, so a camera that won't scan doesn't stop anyone. Sign-in uses a passkey through Internet Identity: no wallet app, no seed phrase to start.")],
                  stage([("cs-ok/portal-key.webp", "Scan the QR code, or enter the 6-digit key", 4, 5, 92, "pan")], t))
            + row("", "B2 · The one warning", "Say the one real risk, once.",
                  [("", "Before minting, the flow stops once: save your recovery phrase, in the card, because without it the imprint can't be retrieved. Then there's one button, Mint your digital imprint."),
                   ("Why", "Every buyer gets in, and the only thing that can really go wrong is said plainly, at the moment it matters.")],
                  stage([("cs-ok/mint-state.webp", "Mint your digital imprint, with the recovery phrase warning", 4, 5, 92, "pan")], t))
            + row("", "B3 · Listening", "It still plays like a record.",
                  [("", "The player is a disc, the album art in motion, with a pause button and a scrubber. The record's page reads like a sleeve: token ID, soulbound token, full credits, with Play under the art.")],
                  stage([("cs-ok/player.webp", "The player", 4, 4, 60), ("cs-ok/credits.webp", "The record's page, like a sleeve", 38, 36, 58)], t))
            + row("", "B4 · Taught on Instagram", "One action per slide.",
                  [("", "A walkthrough for social media, in the same words as the buttons, so people recognise each screen when they reach it.")],
                  thumbs([("cs-ok/mint-1.webp", "The title"), ("cs-ok/mint-3.webp", "Connect wallet"), ("cs-ok/mint-5.webp", "Save your identity"),
                          ("cs-ok/mint-8.webp", "Minted"), ("cs-ok/mint-9.webp", "Identity settings"), ("cs-ok/mint-10.webp", "Recovery phrase")], 6, t))),
        _sec(slug, "roads", "Two roads",
            f'<div class="w sx">{head("Two systems, one path", "Two ways in, one record.", "Behind one purchase sit two systems: Shopify sells and ships the vinyl, and the Internet Computer site holds the licence. The path had to read as one.")}{roads}</div>'),
        _sec(slug, "notes", "Liner notes",
            f'<div class="w oc">{head("Liner notes", "Edition 1 found its owners.", "By 25 September 2025, Edition 1 had sold 273 copies online and 167 at listening sessions. The sessions began on 12 July 2025 in Chennai, then Bengaluru and Auroville, with more in Chennai through April 2026.")}'
            + f'<p class="k sx-k rv">Art</p>' + thumbs([("ok/album-art.webp", "Album art"), ("ok/art-1.webp", "Campaign art"), ("ok/sessions.webp", "Listening sessions")], 3, t) + "</div>"),
    ]


# ───────────────────────── BEACON: a checkout, question by question ─────────────────────────

def beacon(slug):
    t = "lt"
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    walk = explorer([
        ("Name", "Step · name the company", "The name and its ending, together.",
            [("What stops a founder", "A company name needs a legal ending, and founders rarely know which ones exist."),
             ("What the design does", "The designator sits beside the name as a list: CORP., INC., LTD. and the rest, with entity type and state just above. A constraint up front instead of a rejected filing later.")],
            stage([("cs-bc/designator.webp", "Company name with the designator list open", 12, 6, 76)], t)),
        ("Agent", "Step · appoint an agent", "Explain it where it's asked.",
            [("What stops a founder", "“Registered agent” stops people, and a help page mid-checkout loses them."),
             ("What the design does", "One line on what it is, three ticks on what to know, then the choice: Beacon, or another agent.")],
            stage([("cs-bc/agent.webp", "Appoint your state-required Registered Agent", 5, 5, 90, "pan")], t)),
        ("Address", "Step · address on record", "Reuse what they already gave.",
            [("What stops a founder", "Typing an address again, and getting it wrong."),
             ("What the design does", "A choice of three, two already filled in, with the order summary beside it.")],
            stage([("cs-bc/address-record.webp", "Address you want on record with the state", 5, 5, 90, "pan")], t)),
        ("Extras", "Step · extras and the total", "Short choices, no surprise at the end.",
            [("What stops a founder", "A long list of offers, and not knowing the total until the end."),
             ("What the design does", "A short list with one Add each, and a running total beside every step.")],
            stage([("cs-bc/addons.webp", "Additional offers and the order summary", 5, 5, 90, "pan")], t)),
    ])
    return [
        intro(slug,
            "Beacon helps people in the US form a company online. Starting from a website template, I made it their own, mapped the whole site and designed the formation module: the steps people go through to set up their company. "
            "The hard part is legal vocabulary, asked right at the moment of paying.",
            [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "May – June 2025"), ("Scope", "Website UI · information architecture · formation module"),
             ("Delivered", "Figma file, design-decisions PDF, handoff notes")],
            role([("Information architecture", "Thirty-plus pages in four menu sections; guides grouped by planning, growing and running a business."),
                  ("UX", "The formation flow: one legal question per step, help where it's asked, the total always in view."),
                  ("UI", "A website template made their own: palette, components and every page."),
                  ("Handoff", "A Figma file, a design-decisions PDF and notes for development.")])),
        _sec(slug, "before", "Before / after",
            f'<div class="w sx">{head("The checkout, before and after", "Four steps on one card, or one question at a time.", "The original checkout put four steps on one card, with a long list of offers beside it. The new one asks one thing per step and keeps the order summary beside every step.")}'
            f'<div class="ba rv"><figure class="t-{t}"><div class="ba-i">{img("cs-bc/v1-checkout.webp", "Before: four steps on one card")}</div><figcaption><b>Before</b>Four steps on one card</figcaption></figure>'
            f'<figure class="t-{t}"><div class="ba-i">{img("cs-bc/address-record.webp", "After: one question per step")}</div><figcaption><b>After</b>One question per step, the total beside it</figcaption></figure></div></div>'),
        _sec(slug, "friction", "The checkout",
            f'<div class="w sx">{head("The checkout, step by step", "Where founders stall, and what the design does about it.", "Forming a company asks for things most founders have never heard of. At every step I asked one question: what would make someone stop here? Step through it.")}{walk}</div>'),
        _sec(slug, "site", "The site",
            f'<div class="w sx">{head("The site, mapped first", "Thirty-plus pages in four menu sections.", "Before the forms, every page got a place. Guides are grouped by where the founder is: planning, growing or running the business.")}{smap(tree)}'
            f'<p class="k sx-k rv">Packages, side by side</p><div class="rv">{stage([("cs-bc/packages.webp", "Standard, Premium and All-inclusive compared", 22, 4, 56)], t)}</div></div>'),
        _sec(slug, "handoff", "Handoff",
            f'<div class="w oc">{head("Handoff", "Delivered, ready to build.", "")}'
            + cards([("A Figma file", "Every page, ready to build.", "Delivered"), ("A design-decisions PDF", "Why each step asks what it asks.", "Delivered"), ("Handoff notes", "For development.", "Delivered")], "c3")
            + outcome_block(changed=[("For founders", "Each legal step asked one at a time, explained where it's asked, with the total always in view."),
                                     ("For Beacon", "A template turned into their own system of 30-plus pages.")]) + "</div>"),
    ]


# ───────────────────────── SHOW CALLER: a run sheet ─────────────────────────

def show_caller(slug):
    t = "dk"
    def cue(code, name):
        return f'<p class="cue rv"><b>{code}</b><span>{name}</span></p>'
    def kc(*k):
        return "".join(f"<kbd>{x}</kbd>" for x in k)
    keymap = [("Transport", [(kc("Space"), "Go: take the next cue"), (kc("Shift", "Space"), "Back: previous cue"), (kc("]"), "Next song"), (kc("["), "Song start, or previous song"),
                             (kc("V"), "Vamp / hold on the active cue"), (kc("."), "Restart the section timer"), (kc("Esc"), "Standby: clear the playhead")]),
              ("Views", [(kc("1"), "Caller view"), (kc("2"), "Cue list only"), (kc("3"), "Stage plot only"), (kc("4"), "Dual, plot-weighted"), (kc("P"), "Pop the plot into its own window")]),
              ("Editing", [(kc("N"), "Insert a cue after the active one"), (kc("Ctrl", "Z"), "Undo"), (kc("Ctrl", "S"), "Export the show"), (kc("L"), "Lock show mode: no editing")]),
              ("Help", [(kc("?"), "Every shortcut")])]
    keys = '<div class="kb rv">' + "".join(f'<div><p class="k">{g}</p><ul>' + "".join(f"<li><span>{k}</span>{a}</li>" for k, a in it) + "</ul></div>" for g, it in keymap) + "</div>"
    return [
        _sec(slug, "standby", "Standby",
            f'<div class="w sc-st">{cue("STANDBY", "The brief")}</div>' + role([("Product &amp; build", "Defined, designed and built it for our camera desk, in React and TypeScript."),
                  ("UX", "Designed for a one-second glance while listening: now, next, who."),
                  ("UI", "A display-size caller view, a stage plot at real scale, a hold state you can't miss."),
                  ("Usability", "Space can't fire twice, keys stand down while typing, the show locks, and nothing is lost if the laptop closes.")])
            + 
            f'<div class="w gl"><p class="gl-lede rv">When a concert is filmed, a spotter beside the camera director calls shots from the music: a fill, a solo, a vocal entry. I designed and built Show Caller for our camera desk at Pradeep Kumar&rsquo;s shows. It runs on one laptop, with no network.</p>'
            f'<div class="rv"><dl class="gl-meta">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in [("Role", "Product design · front-end"), ("For", "Pradeep Kumar Live broadcasts"), ("When", "Sep – Oct 2026"),
                ("Stack", "React · TypeScript · Vite · Tailwind · Zustand"), ("Used at", "The Ireland show")]) + '</dl><p class="sc-tip">This page runs like the tool: press <kbd>Space</kbd> for the next cue.</p></div></div>'),
        _sec(slug, "constraints", "Constraints",
            f'<div class="w sx">{cue("PRESET", "Constraints")}{head("Designed for one second", "The screen gets a glance, not attention.", "")}'
            + cards([("About one second", "The spotter glances at the screen for about a second at a time.", "Time"),
                     ("Ears on the band", "They listen to the music and watch the director, not the laptop.", "Attention"),
                     ("Songs go off-script", "Bands loop sections, and the call has to change with them.", "Reality"),
                     ("One wrong key", "A double press or a stray key is a shot nobody gets back.", "Risk"),
                     ("No network", "One laptop, one operator. Two spotters would need two show files.", "Setup")], "c5") + "</div>"),
        _sec(slug, "go-1", "Go 1 · Now",
            f'<div class="w sx">{cue("GO 1", "Now, next, who")}</div>'
            + row("", "The caller view", "Only what matters at display size.",
                  [("", "The top of the screen shows only the current cue, the sound to listen for and the players to frame, with the next cue beside it. Below, the cue list keeps every song, and the director's notes open only on the live cue."),
                   ("Why", "The one thing that matters is readable in about a second.")],
                  stage([("cs-sc/full-live.webp", "The caller view during a song", 3, 4, 94, "pan")], t))),
        _sec(slug, "go-2", "Go 2 · Hold",
            f'<div class="w sx">{cue("GO 2", "Hold")}</div>'
            + row("", "Off-script", "Hold is a state, not a note.",
                  [("", "One key, V, turns the cue yellow and puts the instruction across the screen. It clears itself when the cue moves on, so a stale hold can't exist."),
                   ("Why", "The mode is impossible to miss, and impossible to forget to undo.")],
                  compare(("cs-sc/live-head.webp", "running"), ("cs-sc/vamp-head.webp", "holding"), t))),
        _sec(slug, "go-3", "Go 3 · Plot",
            f'<div class="w sx">{cue("GO 3", "The stage plot")}</div>'
            + row("", "Point at the person", "Show where, instead of a name.",
                  [("", "Names are slow to read, and the director thinks in positions on the stage. The plot lights the players the current cue calls and outlines the ones the next cue will call. It can pop out onto a second screen the director can see.")],
                  stage([("cs-sc/plot.webp", "Stage plot with the called and on-deck players", 14, 4, 72)], t), split=True)),
        _sec(slug, "go-4", "Go 4 · Safety",
            f'<div class="w sx">{cue("GO 4", "Safe by default")}{head("One wrong keypress is a missed shot", "The safe thing is the default.", "Space is GO and can&rsquo;t fire twice. Keys stand down while a field is open for editing. L locks the show so nothing can be edited mid-set, and the transport still works. Close the laptop and the playhead, timers and hold all come back.")}{keys}</div>'
            + f'<div class="w sx-x rv">{stage([("cs-sc/standby-head.webp", "Standby: press Space to take the first cue", 3, 5, 94), ("cs-sc/locked-bar.webp", "Show mode, editing locked", 3, 26, 94)], t)}</div>'),
        _sec(slug, "clear", "Clear",
            f'<div class="w oc">{cue("CLEAR", "After the show")}{head("Outcome", "The Ireland show ran on it.", "We built and ran the Ireland show in Show Caller. Before the show, the same tool is where the show is written: cues per song, columns you can add, rename, reorder or hide, and players placed on the plot at real scale.")}'
            + outcome_block(nums=[("285", "cues"), ("38", "songs"), ("8", "players"), ("0", "network needed")], changed=[("For the spotter", "One key, one glance, and no way to double-fire."), ("For the director", "The call arrives with a position on the stage, not just a name.")]) + "</div>"),
    ]


# ───────────────────────── OUTREACH: a concept study ─────────────────────────

def outreach(slug):
    t = "dk"
    tree = [("News", ["Current disaster updates", "News articles", "Bookmark / share", "Upcoming / forecast"]),
            ("Seek help", ["Report emergency", "Emergency contact", "Preventive measures", "Reach out to a source"]),
            ("Volunteer / donate", ["Relief funds", "Various NGOs", "Volunteer", "Donation links"])]
    sides = explorer([
        ("Needing help", "Someone in trouble", "News, what to do and who to call, on one screen.",
            [("Their path", "Reads current news and forecasts on the home, then what to do before it hits: preventives, on the same screen. A number calls in one tap, and S-O-S sits in the menu.")],
            stage([("cs-or/home.webp", "OutReach home: news, preventives, the dock", 36, 3, 28, "ph")], t, 3)),
        ("Giving help", "Someone who wants to help", "A drive with a place, a time and one button.",
            [("Their path", "Opens Volunteer: live relief drives nearby, each with one button. Donation campaigns and emergency numbers sit underneath. On the map, each drive's card has Volunteer and Donate.")],
            stage([("cs-or/live.webp", "Volunteer: live support, donations and numbers", 18, 3, 30, "ph"), ("cs-or/map.webp", "A relief drive on the map", 54, 12, 26, "ph")], t, 3)),
    ])
    return [
        intro(slug,
            "When a flood hits, help usually exists. Volunteers, NGOs and doctors are ready, but the people who need them can't find them. OutReach is my app concept that connects the two. "
            "It's a study, not a shipped product: research, structure, wireframes and UI.",
            [("Type", "UX study · mobile app concept"), ("My part", "Research · structure · wireframes · UI"), ("For", "Anyone aged 16–65 who needs help or wants to give it"),
             ("Started from", "The Chennai floods and the Turkey–Syria earthquake appeal")],
            role([("Research", "How help spreads in a disaster, and what 112 India, Shakthi and the Red Cross tools each cover."),
                  ("UX", "One app around two people: someone who needs help and someone who wants to give it."),
                  ("UI", "Four round buttons hold the whole app: big, close targets for a stressful moment."),
                  ("Usability", "Emergency numbers call in one tap and work without mobile data; asking for help is one question per screen.")])),
        _sec(slug, "gap", "The gap",
            f'<div class="w sx">{head("The gap", "Help exists. Finding it is the hard part.", "In a disaster, risk information spreads slowly, and many people don&rsquo;t know what a disaster can do until it happens. Relief plans exist, and local people could add a faster channel if someone helped organise them. Apps like 112 India, Shakthi and the Red Cross tools each serve one group well. OutReach puts both sides of a disaster in one app.")}'
            + cards([("Get people through safely", "The first job of every screen.", "Goal 01"), ("Be there anytime", "Day or night, before, during and after.", "Goal 02"),
                     ("Work without cellular data", "Calls work when data doesn't.", "Goal 03"), ("Keep information clear", "No browsing in a crisis.", "Goal 04")], "c4") + "</div>"),
        _sec(slug, "sides", "Two sides",
            f'<div class="w sx">{head("One app, two sides", "The same app serves someone in trouble and someone who wants to help.", "Four round buttons hold the whole app: home, news, volunteer and donate, and the menu. Big, close targets for a stressful moment.")}'
            f'<div class="rv dk-pill">{img("cs-or/dock.webp", "The dock: home, news, volunteer, donate")}</div>{sides}</div>'),
        _sec(slug, "map", "Structure",
            f'<div class="w sx">{head("Structure", "Home branches three ways.", "News, seek help, and volunteer or donate. Each branch holds four things, no deeper.")}<p class="smh rv">Home screen</p>{smap(tree, "c3")}</div>'),
        _sec(slug, "wireframes", "Wireframes",
            f'<div class="w sx">{head("Wireframes", "Asking for help, one question per screen.", "")}</div>'
            + row("", "Request · support · service", "Short steps instead of one long form.",
                  [("", "The person is asked for the specifics of their request one step at a time: a description, and a choice of categories such as food delivery, transportation or medications. Next and Back on every step.")],
                  stage([("cs-or/wf-request.webp", "Request flow wireframes", 3, 5, 94)], t))
            + row("", "News · articles · donate · maps", "Then, the outcome of the request.",
                  [("", "Next comes a browse screen where people see the outcomes as a list or on a map, and filter by category or location.")],
                  stage([("cs-or/wf-browse.webp", "Browse wireframes", 12, 5, 76)], t), split=True)),
        _sec(slug, "outcome", "Outcome",
            f'<div class="w oc">{head("Outcome", "A concept, end to end.", "OutReach is a study: research, structure, wireframes and UI for a disaster-response app. It hasn&rsquo;t been built.")}'
            + outcome_block(changed=[("For people in trouble", "News, what to do and who to call, on one screen."), ("For helpers", "A drive with a place, a time and one button.")]) + "</div>"),
    ]
