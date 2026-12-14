"""Product case studies (v30). Built around the people who use each product and the path they take through it.
Overview (summary, facts, three highlights) → the problem and who it's for → the journey, end to end →
key moments on that journey (a big composed shot of the real UI, what the person needs there, what the design does,
why it works) → outcome (what changed, for whom) → how it got there."""

from cases import img
from art import wsize


def _sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="cs-s {cls}" id="{slug}-{sid}">{html}</section>')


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
    """A row of small pictures for the process: iterations, slides, options."""
    return (f'<div class="thm rv" style="--c:{cols}">' + "".join(
        f'<figure class="t-{tone}"><div class="thm-i">{img(s, t)}</div><figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>")


# ── sections ─────────────────────────────────────────────────────────────────

def overview(slug, lede, rows, highlights, tone):
    meta = '<dl class="gl-meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"
    hl = '<div class="hl">' + "".join(
        f'<a class="hl-i rv" href="#{slug}" data-to="#{slug}-{fid}"><span class="hl-im t-{tone}">{img(s, t)}</span><span class="hl-t"><b>{t}</b><span>{d}</span></span></a>'
        for s, t, d, fid in highlights) + "</div>"
    return _sec(slug, "overview", "Overview",
        f'<div class="w gl"><p class="gl-lede rv">{lede}</p><div class="rv">{meta}</div></div>'
        f'<div class="w"><p class="k hl-k rv">Highlights</p>{hl}</div>')


def problem(slug, title, text, who):
    w = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in who)
    return _sec(slug, "problem", "Problem",
        f'<div class="w chl"><div class="rv"><span class="lbl">The problem</span><h3>{title}</h3></div>'
        f'<div class="chl-b rv"><p>{text}</p><div><span class="k">Who it\'s for</span><ul class="chl-w">{w}</ul></div></div></div>')


def journey(slug, slug_tone, title, intro, lanes):
    """The whole path through the product. lanes: (lane name, [(stage, does, needs, design, thumb|None, feature id|None)])"""
    n = 0; L = ""
    for lane, stages in lanes:
        cards = ""; any_th = any(st[4] for st in stages)
        for name, does, needs, design, th, fid in stages:
            n += 1
            t = f'<span class="jr-th t-{slug_tone}">{img(th, name)}</span>' if th else (f'<span class="jr-th none t-{slug_tone}" aria-hidden="true"></span>' if any_th else "")
            go = f'<a class="jr-go" href="#{slug}" data-to="#{slug}-{fid}">See this moment ↓</a>' if fid else ""
            cards += (f'<li class="jr-s rv">{t}<span class="jr-n">{n:02d}</span><b class="jr-h">{name}</b>'
                      f'<p class="jr-d">{does}</p><p class="jr-x"><i>Needs</i>{needs}</p><p class="jr-y"><i>Design</i>{design}</p>{go}</li>')
        more = f'<p class="jr-more">Scroll sideways for all {len(stages)} stages →</p>' if len(stages) > 5 else ""
        L += f'<div class="jr-l"><p class="k jr-k rv">{lane}</p><ol class="jr-row" style="--n:{len(stages)}">{cards}</ol>{more}</div>'
    return _sec(slug, "journey", "Journey",
        f'<div class="w jr"><div class="rv"><span class="lbl">The journey</span><h3>{title}</h3><p class="t">{intro}</p></div>{L}</div>')


def moment(slug, fid, n, stage_name, title, need, did, why, visual, split=False):
    tx = (f'<div class="cf-h"><span class="cf-n">{n:02d} · {stage_name}</span><h3>{title}</h3></div>'
          f'<div class="cf-p"><p><b class="cf-l">What they need</b>{need}</p><p><b class="cf-l">What the design does</b>{did}</p><p class="cf-why"><b>Why it works</b>{why}</p></div>')
    if split:
        return f'<article class="cf sp" id="{slug}-{fid}"><div class="w cf-sp"><div class="cf-tx rv">{tx}</div><div class="cf-v rv">{visual}</div></div></article>'
    return f'<article class="cf" id="{slug}-{fid}"><div class="w cf-tx rv">{tx}</div><div class="w cf-v rv">{visual}</div></article>'


def moments(slug, title, items):
    return _sec(slug, "moments", "Key moments", f'<div class="w ds-h rv"><span class="lbl">Key moments</span><h3>{title}</h3></div>{"".join(items)}')


def outcome(slug, title, text, changed=(), nums=(), extra=""):
    ch = ('<ul class="oc-c rv">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in changed) + "</ul>") if changed else ""
    nr = ('<div class="oc-n rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>") if nums else ""
    return _sec(slug, "outcome", "Outcome", f'<div class="w oc"><div class="rv"><span class="lbl">Outcome</span><h3>{title}</h3><p class="t">{text}</p></div>{nr}{ch}{extra}</div>')


def process(slug, title, blocks):
    b = "".join(f'<div class="pr-b"><div class="pr-h rv"><b>{h}</b><p>{t}</p></div>{x}</div>' for h, t, x in blocks)
    return _sec(slug, "process", "Process", f'<div class="w pr"><div class="rv"><span class="lbl">How it got there</span><h3>{title}</h3></div>{b}</div>')


# ───────────────────────── PAYDAY ─────────────────────────

def payday(slug):
    t = "lt"
    M = [
        moment(slug, "data", 1, "Setting up", "Bring the client's data in, then check it.",
            "A client's employees, grades, jobs, job families and locations already live in its HRMS. Nobody should type them again, and the admin has to see what arrived and fix what's different.",
            "Every setup module puts Import beside Add New, and anything that isn't in the HRMS is created here. Each module uses the same list and the same add, edit and view, so checking imported data works the same way everywhere. "
            "Every record keeps its effective dates and whether it applies to all business units or specific ones.",
            "Data enters once, checking it is predictable, and history survives when pay rules change on a date.",
            stage([("cs-pd/nav.webp", "PayDay sidebar, grouped into Overview, Management and Service", 3, 4, 15, "nr"),
                   ("cs-pd/grades.webp", "Grades with Import, Add New, effective dates and status", 21, 8, 60),
                   ("cs-pd/add-grade.webp", "Add New Grade: dates, business units and status", 71, 22, 26)], t)),
        moment(slug, "run", 2, "Every month", "A monthly run that can't go out of order.",
            "Payroll is strictly sequential: back pay from earlier months is settled first, the run is calculated, the money is checked, and it's signed off before anyone is paid.",
            "The dashboard opens on what's due: a card per run, regular, final settlement or off-cycle, with gross, deductions, net pay and headcount, and the next payday pinned above the calendar. "
            "Inside, the run is a stepper: pick the legislation, retro pay, pay run, pre-payment, approval. Pre-payment shows how the money will leave, by bank transfer, cheque or cash, with Rollback beside Request Authorization.",
            "A stepper makes the order impossible to skip, and the money is seen, and can be pulled back, before it moves.",
            stage([("cs-pd/run-cards.webp", "Pay run cards: run type, status, money and headcount", 6, 6, 54),
                   ("cs-pd/payday-side.webp", "Recent actions and the next payday", 64, 4, 30)], t)),
        moment(slug, "safe", 3, "Keeping it right", "Records that protect payroll.",
            "Grades, jobs and locations are referenced by hundreds of employees. Deleting one by mistake would break their pay.",
            "A record that's in use can't be deleted. The dialog says why, in plain words, and offers Take Me There to fix it where it's used. When a record is free, a second dialog confirms and says it can't be undone.",
            "The error is prevented, not just reported, and there's a way forward instead of a dead end.",
            stage([("cs-pd/delete-blocked.webp", "Grade cannot be deleted as it is in use, with Take Me There", 8, 7, 46),
                   ("cs-pd/delete-confirm.webp", "Delete Grade confirmation", 48, 40, 44)], t)),
        moment(slug, "tables", 4, "Day to day", "Hundreds of rows, still readable.",
            "Loans, advances, attendance and holds change all month. Admins hunt for the exceptions: what's pending, what was rejected, who's on hold.",
            "Status tabs show their counts. Columns can be hidden, filters sit beside search, long values open on hover, row actions live in each row's menu, and a toast confirms every change.",
            "The exceptions are one tap away, and the admin always knows what just happened.",
            stage([("cs-pd/table-controls.webp", "Table with column picker, filters, hover list, row menu and a toast", 4, 5, 70),
                   ("cs-pd/status-tabs.webp", "Loans and advances with status tabs and counts", 40, 46, 56)], t)),
    ]
    return [
        overview(slug,
            "PayDay is white-label payroll for companies that already run an HR system. The client's people data comes in from that HRMS, PayDay runs payroll on top of it every month, and the product carries the client's own brand. "
            "I was the senior designer at 4iApps and led a small design team across research, naming, the flows, the pay run and the setup modules.",
            [("Role", "Senior UI/UX designer · led a small design team"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"),
             ("Platform", "Web app, white-label"), ("Status", "Live for B2B clients, in a customised format")],
            [("cs-pd/grades.webp", "Bring the data in, then check it", "Import from the HRMS, or create new.", "data"),
             ("cs-pd/run-cards.webp", "A run that can't go out of order", "Retro pay, run, check the money, approve.", "run"),
             ("cs-pd/delete-blocked.webp", "Records that protect payroll", "Data in use can't disappear.", "safe")], t),
        problem(slug, "Payroll runs on someone else's data, and a mistake costs a salary.",
            "A client's employees, grades, jobs and locations already live in its HRMS. PayDay has to take that data in, add each country's payroll rules, and then run payroll every month in a strict order, with sign-offs. "
            "If a record is wrong or a step is skipped, someone is paid the wrong amount, and nobody notices until payday.",
            [("Payroll admin", "Brings the data in, keeps it current, runs payroll every month."), ("Finance manager", "Checks the money before it moves, and authorises."),
             ("Analyst", "Reads payroll data and reports."), ("Super admin", "Gives each person the right role and access.")]),
        journey(slug, t, "From a new client to payday, every month.",
            "Setting up a client happens once. The run happens every month. The design had to make both feel predictable.",
            [("Setting up a client · once", [
                ("Bring the data in", "Imports employees and master data from the HRMS, or creates what's new.", "Nothing typed twice; see what arrived.", "Import beside Add New in every module, one list to check it.", "cs-pd/grades.webp", "data"),
                ("Set the rules", "Adds legislations, payroll definitions, elements and tables.", "Each country's rules right from the start.", "Dated records, for all or specific business units.", "cs-pd/add-grade.webp", "data"),
                ("Give access", "The super admin gives each person a role.", "People see only what they should.", "Roles built from menus, each entry with its own access level, plus a security PIN.", None, None)]),
             ("Every month", [
                ("See what's due", "Opens the dashboard.", "Which runs, how much money, who changed.", "A card per run with money and headcount; next payday pinned.", "cs-pd/run-cards.webp", "run"),
                ("Run it in order", "Picks the legislation, settles retro pay, runs payroll.", "No step skipped.", "A stepper that moves forward only when a step is done.", None, "run"),
                ("Check the money", "Reviews the split: bank transfer, cheque, cash.", "A way back if something's off.", "Rollback right beside Request Authorization.", None, "run"),
                ("Approve and pay", "Authorisers sign off.", "Nothing paid without approval.", "Several authorisations before it's submitted; results as cards.", None, None)])]),
        moments(slug, "Where the design does its work.", M),
        outcome(slug, "Live, white-label, and growing into a suite.",
            "PayDay's payroll is live for B2B clients in a customised format. I named it PayDay, drew its logo and designed a four-page sales brochure. "
            'It has since grown into a bigger HR suite at <a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>; this page covers my work up to May 2025.',
            changed=[("For payroll admins", "Setup is import and check, not typing everything again, and the monthly run can't be done out of order."),
                     ("For finance", "The money is seen, and can be rolled back, before it's authorised."),
                     ("For the business", "A white-label payroll that's live for B2B clients and grew into a larger HR suite.")],
            extra=thumbs([(f"pd/brochure-{i}.webp", n) for i, n in enumerate(["Brochure cover", "What PayDay does", "Modules", "Back cover"], 1)], 4, "dk")),
        process(slug, "Research, workflows, then screens.", [
            ("Research before screens.", "I studied Darwinbox's app, 4iApps' own Oracle-based systems and other competitors, and mapped Darwinbox's whole menu before drawing ours. Every workflow and task flow was mapped in FigJam first.", ""),
            ("A stepper, after an accordion.", "On 14 October 2024 I drew the pay run both ways. The model is strictly sequential, so the stepper won. Version 2.4 was approved on 12 November 2024 with its task flow.", ""),
            ("The sign-in sells the product.", "PayDay is white-label, so the sign-in is the first thing a client's staff see. I drew nine options; the later ones show pieces of the real product beside the form, with one line on HRMS integration or compliance.",
             thumbs([("cs-pd/login-1.webp", "Early: a card on shapes"), ("cs-pd/login-5.webp", "An illustration and one benefit"),
                     ("cs-pd/login-9a.webp", "Pieces of the real product"), ("cs-pd/login-9c.webp", "The same frame for sign-up")], 4, "dk"))]),
    ]


# ───────────────────────── HANDDY ─────────────────────────

def handdy(slug):
    t = "lt"
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    smap = '<div class="smap hd-map rv">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    M = [
        moment(slug, "answer", 1, "Employee and manager", "The answer first, for you or your team.",
            "An employee wants to know how their day and week went. A manager wants the same answer for the whole team. The old app gave them separate pages and small, scattered numbers.",
            "Every module has one Me / Team switch at the top, so the same screen answers both. Insights opens on four big numbers, time worked, productive hours, unproductive hours and productivity, each with its change from last week; the charts underneath explain them.",
            "One place to learn, and the answer arrives before the detail.",
            stage([("cs-hd/switch.webp", "Insights with the Me / Team switch", 4, 7, 46), ("cs-hd/kpi.webp", "The four headline numbers", 4, 24, 92)], t)),
        moment(slug, "timesheet", 2, "Reviewing the week", "A timesheet you read like a timeline.",
            "People check where their time went, and managers scan a week across a team. Dense blocks of colour and text made that slow.",
            "About ten versions of the week view. The final one uses a thin coloured edge for the kind of time, marks weekends Week Off and totals work and break hours under every day. It opens by day, week or month.",
            "Colour and position carry the type of time, so a week reads at a glance.",
            compare(("cs-hd/ts-v1.webp", "first version"), ("cs-hd/ts-final.webp", "final"), t, 900)),
        moment(slug, "shift", 3, "The morning check", "Late for whom?",
            "A manager's first question is who's working. Teams work day, evening and noon shifts, so judging everyone against nine o'clock would be wrong.",
            "Who is working today measures each person against their own shift: on time, early or late, then online, offline, idle or logged in. Colour carries the status and the word is always written beside it.",
            "It's fair to every shift, and it reads without colour too (WCAG 1.4.1).",
            stage([("cs-hd/working-status.webp", "Who is working today: on time, shift, start and status", 6, 6, 88)], t)),
        moment(slug, "rules", 4, "Setting the rules", "The company decides what counts as work.",
            "Productivity numbers only mean something once someone defines productive. A chat app can be work for one team and a distraction for another.",
            "Admins mark every app and website as productive, unproductive, neutral or unclassified, per business unit. Settings fall into four plain groups, and individual settings override global ones.",
            "The rule behind every number is in plain sight, and each team can be measured fairly.",
            stage([("cs-hd/classification.webp", "Classifying apps and websites", 4, 6, 56), ("cs-hd/settings-ia.webp", "The four settings groups", 30, 37, 66)], t)),
    ]
    return [
        overview(slug,
            "Handdy records how a company's working day is spent. A desktop tracker and a mobile app capture hours, attendance, apps and websites; the web app is where employees, managers and admins read it and act on it. "
            "I redesigned the web app from top to bottom.",
            [("Role", "UI/UX designer · full redesign of the web app"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app"), ("Status", "Live, with small updates since")],
            [("cs-hd/switch.webp", "Me or Team, one switch", "One screen, two points of view.", "answer"),
             ("cs-hd/working-status.webp", "Late for whom?", "Measured against your own shift.", "shift"),
             ("cs-hd/ts-final.webp", "A timesheet like a timeline", "Ten rounds to make it quiet.", "timesheet")], t),
        problem(slug, "Three kinds of people, one sprawl of pages.",
            "The old app had grown page by page with no order to it. Each person came with one question, how did my week go, who's in today, are the rules right, and had to hunt for the answer. The data was dense and shown small, so nothing stood out.",
            [("Employee", "Checks their own day and week, and takes leave."), ("Team manager", "Who's in, where the hours went, what's planned."), ("Admin", "Sets up the company, the rules and what counts as work.")]),
        journey(slug, t, "Three people, three daily paths.",
            "The tracker runs on its own. The web app is where each person comes with a question.",
            [("Employee", [
                ("Start work", "The desktop tracker or mobile app records the day.", "No extra steps.", "Tracking happens in the background; the web app shows it.", None, None),
                ("Check my day", "Opens Insights, on Me.", "Am I on track?", "Four big numbers with the change from last week.", "cs-hd/switch.webp", "answer"),
                ("Review my week", "Opens the timesheet.", "Where did my time go?", "Timeline blocks with daily work and break totals.", "cs-hd/ts-final.webp", "timesheet"),
                ("Take leave", "Applies for leave.", "Know the policy and the balance.", "Leave policies, types and approvals in one module.", None, None)]),
             ("Team manager", [
                ("Morning check", "Opens Who is working today.", "Who's in, and is anyone late?", "Status against each person's own shift, in words and colour.", "cs-hd/working-status.webp", "shift"),
                ("Team week", "Switches Insights to Team.", "Where the team's hours went.", "The same screens, now for the whole team.", None, "answer"),
                ("Plan", "Sets projects, tasks, shifts and schedules.", "Everything in one place.", "One Manage module, pages as tabs.", None, None)]),
             ("Admin", [
                ("Set up the company", "Adds business units, departments, users, roles and teams.", "A clear place for each setting.", "Four settings groups; individual settings override global ones.", "cs-hd/settings-ia.webp", "rules"),
                ("Decide what counts", "Classifies apps and websites per business unit.", "Fair numbers for each team.", "Its own module, with categories and a default.", "cs-hd/classification.webp", "rules")])]),
        moments(slug, "Get to the answer, then the detail.", M),
        outcome(slug, "Live, on this design.", "Handdy runs on this redesign today, with small updates since. Names and client names are kept off this page.",
            changed=[("For employees", "Their own day and week, answered first."), ("For managers", "Who's in, judged fairly against each shift, and the team on the same screens."),
                     ("For admins", "Eight clear modules and the rules behind every number in plain sight.")]),
        process(slug, "Order first, then about ten timesheets.", [
            ("Eight modules in one sidebar.", "Every feature got a place. Inside a module, its pages sit as tabs with one filter bar for team, person, time zone and dates.", smap),
            ("The timesheet, round by round.", "Each round took something away.",
             thumbs([("cs-hd/ts-v1.webp", "Every block filled"), ("cs-hd/ts-v2.webp", "A coloured edge, Week Off, totals"), ("cs-hd/ts-v3.webp", "A lighter grid"), ("cs-hd/ts-final.webp", "Final")], 4, t)),
            ("The month at a glance.", "The same blocks, folded into a month.", f'<div class="rv">{stage([("cs-hd/ts-month.webp", "Timesheet month view", 4, 5, 92)], t)}</div>')]),
    ]


# ───────────────────────── BREAKTHROUGHS ─────────────────────────

def breakthroughs(slug):
    t = "dk"
    M = [
        moment(slug, "before", 1, "Every stage", "A home built around where you are.",
            "Someone a month away from an event needs different things from someone queueing on the day, or practising months later.",
            "In the earlier home the mode was a button in the corner of a feed. In v3 the mode lives in the header, a walk-in clinic chip appears when you need it, and the top of the home changes with your stage.",
            "The app says where you are and what's next without being asked.",
            compare(("cs-bt/v1-home.webp", "earlier home"), ("cs-bt/v3-home.webp", "v3, live"), t, 380)),
        moment(slug, "rsvp", 2, "Before the event", "Answer once, change your mind later.",
            "Programmes run in several cities on different dates. Participants hesitate to commit to dates that might move, and the team needs a head count.",
            "Upcoming programmes sit on the home as cards, each asking one question: are you coming? Cities are listed with their dates, plus Not attending any. Once answered, the card says so and offers Revert choice. A note says dates may still move.",
            "One question at a time, and nothing is final, so people answer.",
            stage([("cs-bt/rsvp.webp", "Plan Your Journey Ahead cards", 24, 4, 52, "ph")], t), split=True),
        moment(slug, "queue", 3, "On the day", "Your place in the queue, on your phone.",
            "Diagnostics days mean a long wait for a consultation, and a crowd around the desk helps nobody.",
            "The stage card turns into a token and a queue position. A notification the evening before says when sessions start and to come rested. If you miss your turn, you stay at the top of the queue.",
            "People can wait anywhere and still know exactly where they stand.",
            stage([("cs-bt/queue.webp", "Ready For Consultation with queue position 12", 6, 8, 50), ("cs-bt/lock-notify.webp", "The notification", 44, 44, 52)], t)),
        moment(slug, "post", 4, "After the event", "A post with a shape.",
            "Practice fades after an event. Sharing small changes keeps people going, but writing about yourself in a blank box is hard.",
            "The app is named after its main post. A breakthrough has two parts, the old pattern and the new behaviour, so every post is a small before and after in the participant's own words.",
            "The prompt does half the writing, so more people share, and the feed fills with real change.",
            stage([("cs-bt/post-pattern.webp", "A breakthrough post: old pattern, new behaviour", 8, 8, 84)], t), split=True),
    ]
    modes = [("Locked", "Access is paused.", "Know why, and who to call.", "An alert and the support number, nothing else.", "locked"),
             ("Journey Support", "About to join.", "A first step.", "A card to book the journey call, and programmes to RSVP for.", "support"),
             ("Preparation", "Getting ready.", "The right content.", "Learning by theme and the programme's video.", "preparation"),
             ("Installation Event", "Arriving at the event.", "Feel welcome, know the rules.", "A welcome to the arena and live snippets.", "installation"),
             ("Event", "On the day.", "Today's schedule and what's next.", "The day's timing, RSVP cards and the queue.", "event"),
             ("Integration", "Just after the event.", "Keep it going.", "Congratulations and a curated playlist.", "integration"),
             ("Investment", "Next stage.", "Clarity on payments.", "A message that the journey payments are scheduled.", "investment"),
             ("Performance", "Practising.", "See progress.", "Streaks, goals and how far to the next level.", "performance"),
             ("Defaulted", "Access limited.", "Know what to do.", "An alert and the support number.", "defaulted")]
    return [
        overview(slug,
            "Breakthroughs is the app for people on Antano &amp; Harini's programmes: a feed where participants share what changed for them, and a guide through each programme, before, during and after the event. "
            "Version 3 is my redesign, and it's the app that's live today.",
            [("Role", "UI/UX designer · v3 redesign and prototypes"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"), ("Status", "Live, with small updates since")],
            [("cs-bt/m-event.webp", "The home follows your stage", "Nine modes, one next step.", "journey"),
             ("cs-bt/rsvp.webp", "Answer once, change your mind", "RSVP cards with Revert choice.", "rsvp"),
             ("cs-bt/queue.webp", "Your place in the queue", "Wait anywhere, not at the desk.", "queue")], "lt"),
        problem(slug, "The same person needs different things a month apart.",
            "A month before an event, a participant chooses a city and prepares. On the day, they need their stage and their place in the queue. Afterwards, they keep practising and share what changed. "
            "One static home couldn't serve all of that, so today's task got lost in the feed.",
            [("Participant", "Before, during and after a programme."), ("Event team", "Queue admins and specialists on the day."), ("Community", "Everyone on the programme, sharing in one feed.")]),
        journey(slug, "lt", "One participant, nine modes.",
            "I mapped a participant's whole programme into modes. The home changes with each one, so the next step is always at the top.",
            [("A participant's programme", [(n, d, ne, de, f"cs-bt/m-{k}.webp", None) for n, d, ne, de, k in modes])]),
        moments(slug, "One next thing, whatever the stage.", M),
        outcome(slug, "v3 is the live app.", "Breakthroughs runs on this redesign today, with small updates since. Participants' photos and names are blurred or cropped out.",
            changed=[("For participants", "The next step for their stage is always at the top of the home."), ("For the event team", "The queue lives on people's phones, not at the desk."),
                     ("For the community", "Posts with a shape, so sharing a change is easy.")]),
        process(slug, "Thinking out loud on the wireframe.", [
            ("Performance mode, annotated.", "I wrote on the wireframe what each part was for: how much of the stage is left, a prompt when someone hasn't posted for a while, what's next to spark curiosity, and four metrics in one place.",
             f'<div class="rv">{stage([("cs-bt/tracker-wire.webp", "Annotated Performance mode wireframe", 20, 4, 60)], t)}</div>')]),
    ]


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def osai(slug):
    t = "dk"
    M = [
        moment(slug, "card", 1, "Unboxing", "The card is the manual.",
            "When someone is ready to mint, they're holding the record, not reading a website. And they need somewhere safe to keep their recovery phrase.",
            "The steps are printed inside the card, next to that copy's own key, with a picture of each screen. The facing page has space to write down the recovery phrase, so the card becomes the safe place to keep it.",
            "Help sits exactly where the task happens, on paper the buyer already has.",
            stage([("cs-ok/card-outside.webp", "Outside of the card, line art", 50, 33, 46), ("cs-ok/card-inside.webp", "Inside of the card: five steps, the key and the recovery phrase", 4, 5, 64)], t)),
        moment(slug, "portal", 2, "Getting in", "Two ways in, one honest warning.",
            "Most buyers have never used a wallet. Seed phrases lose them at step one, and a camera that won't scan shouldn't stop them.",
            "The portal asks for the card's QR code first and offers the 6-digit key as an equal second way. Sign-in uses a passkey through Internet Identity, so there's no wallet app to install. "
            "The flow stops once to say what's at stake, save your recovery phrase, then offers one button: Mint your digital imprint.",
            "Every buyer gets in, and the one real risk is said once, plainly.",
            stage([("cs-ok/portal-key.webp", "Scan the QR code or enter the 6-digit key", 5, 6, 30), ("cs-ok/mint-state.webp", "Mint your digital imprint, with the recovery phrase warning", 38, 12, 58)], t)),
        moment(slug, "player", 3, "Listening", "It still plays like a record.",
            "After all that, the reward has to feel like the thing they bought, and ownership has to be visible.",
            "The player is a disc, the album art in motion, with a pause button and a scrubber. The record's page reads like a sleeve: token ID, soulbound token, full credits, with Play under the art.",
            "The physical and the digital record feel like one object.",
            stage([("cs-ok/player.webp", "The Osai Kekkudho player", 6, 5, 32), ("cs-ok/credits.webp", "Record details and credits", 40, 14, 56)], t)),
    ]
    return [
        overview(slug,
            "Osai Kekkudho is Pradeep Kumar's album on vinyl. Every copy has a card that mints its owner a digital imprint: a personal listening licence, so the record plays on their phone too. "
            "I worked on the album art, the packaging, the minting experience and the website.",
            [("Role", "Product, packaging &amp; web"), ("For", "Pradeep Kumar · Poorvaa"), ("When", "2025–26"), ("Built with", "Zaytrics (development)"), ("Status", "Live")],
            [("cs-ok/card-inside.webp", "The card is the manual", "Steps, key and recovery phrase on paper.", "card"),
             ("cs-ok/portal-key.webp", "Two ways in", "Scan the card, or type six digits.", "portal"),
             ("cs-ok/player.webp", "It plays like a record", "The reward feels like the vinyl.", "player")], t),
        problem(slug, "Web3 asks for things most music fans have never done.",
            "Owning something on a blockchain usually means a wallet app, a seed phrase and a lot of new words. Most people buying a vinyl have done none of that, and they're holding a record, not a phone. "
            "Behind one purchase sit two systems: Shopify sells and ships the record, and the Internet Computer site handles the licence.",
            [("The listener", "At home, record in hand, new to crypto."), ("Session guests", "Buying and minting at listening sessions."), ("The label", "Numbered editions it can trust.")]),
        journey(slug, t, "From a post on Instagram to the album on your phone.",
            "The physical and the digital had to read as one path, even though they run on two systems.",
            [("A listener's path", [
                ("Discover", "Sees it on Instagram or YouTube, or hears from friends.", "A reason to care.", "Campaign art and listening sessions.", None, None),
                ("Buy", "Orders online, or buys at a listening session.", "A normal checkout.", "Shopify for the sale; the card links to the licence.", None, None),
                ("Unbox", "Opens the vinyl and finds the card.", "To know what to do next.", "The steps and this copy's key, printed inside.", "cs-ok/card-outside.webp", "card"),
                ("Get in", "Scans the QR code, or types the key.", "No wallet app.", "QR first, 6-digit key as an equal second way.", "cs-ok/portal-key.webp", "portal"),
                ("Mint", "Signs in with a passkey and mints the imprint.", "Not to lose access later.", "One warning: save your recovery phrase. Then one button.", "cs-ok/mint-state.webp", "portal"),
                ("Listen and keep", "Plays the album on any device.", "To feel they own it.", "A disc player, and a page like a sleeve with the token.", "cs-ok/player.webp", "player")])]),
        moments(slug, "Make it feel like scanning a ticket.", M),
        outcome(slug, "Edition 1 found its owners.",
            "By 25 September 2025, Edition 1 had sold 273 copies online and 167 at listening sessions. The sessions began on 12 July 2025 in Chennai, then Bengaluru and Auroville, with more in Chennai through April 2026.",
            nums=[("273", "copies online"), ("167", "at listening sessions"), ("12 Jul 2025", "first session, Chennai")],
            changed=[("For listeners", "Minting needs a card, a camera and a passkey, not a wallet or a seed phrase."), ("For the label", "One key per copy ties every vinyl to its owner, online or at a session.")],
            extra=thumbs([("ok/album-art.webp", "Album art"), ("ok/art-1.webp", "Campaign art"), ("ok/sessions.webp", "Listening sessions")], 3, t)),
        process(slug, "Mapped, printed, explained, checked.", [
            ("Two roads to one website.", "People arrive from social media or from friends and family. Online buyers go to the website; vinyl buyers scan the card and land on the portal.",
             f'<div class="rv">{stage([("cs-ok/flow.webp", "User flow", 3, 4, 94)], t)}</div>'),
            ("Eleven rounds of the card.", "From a dense one-sided sheet to a fold-out with the steps on one side and the identity and recovery phrase on the other.",
             thumbs([(f"cs-ok/letter-{i}.webp", f"Round {i}") for i in (2, 4, 6, 8, 10, 11)], 6, "lt")),
            ("A walkthrough for social media.", "Ten slides, one action each, in the same words as the buttons.",
             thumbs([("cs-ok/mint-1.webp", "The title"), ("cs-ok/mint-3.webp", "Connect wallet"), ("cs-ok/mint-5.webp", "Save your identity"),
                     ("cs-ok/mint-8.webp", "Minted"), ("cs-ok/mint-9.webp", "Identity settings"), ("cs-ok/mint-10.webp", "Recovery phrase")], 6, t)),
            ("Design against build.", "Pages in the file put the design beside the built site, dated 7 and 16 May 2025, so every difference was caught.",
             thumbs([("cs-ok/bug-design.webp", "Designed"), ("cs-ok/bug-output.webp", "Built, as checked")], 2, t))]),
    ]


# ───────────────────────── BEACON ─────────────────────────

def beacon(slug):
    t = "lt"
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    smap = '<div class="smap rv">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"
    M = [
        moment(slug, "name", 1, "Naming the company", "The name and its ending, together.",
            "A company name needs a legal ending, and founders rarely know which ones exist.",
            "The name field has the designator right beside it, as a list to pick from: CORP., INC., LTD. and the rest. Entity type and state sit just above.",
            "A constraint up front instead of a rejected filing later.",
            stage([("cs-bc/designator.webp", "Company name with the designator list open", 10, 6, 80)], t)),
        moment(slug, "agent", 2, "The legal step", "Explain it where it's asked.",
            "“Registered agent” stops people. Sending them to a help page mid-checkout loses them.",
            "The step says what it is in one line, lists what to know in three ticks, then asks you to choose: Beacon, or another agent.",
            "Help in context, in plain words, so the decision gets made right there.",
            stage([("cs-bc/agent.webp", "Appoint your state-required Registered Agent", 6, 6, 88)], t)),
        moment(slug, "reuse", 3, "Finishing", "Reuse what they gave, keep the cost in view.",
            "By now the founder has typed a lot. They worry about typing it again, and about the final price.",
            "The address on record is a choice of three, two already filled in. Add-ons are a short list with one Add each, and the order summary with its running total sits beside every step.",
            "Less typing, fewer mistakes, and no surprise at the end.",
            stage([("cs-bc/address-record.webp", "Address you want on record with the state", 4, 6, 64), ("cs-bc/addons.webp", "Additional offers and the order summary", 58, 22, 38)], t)),
    ]
    return [
        overview(slug,
            "Beacon helps people in the US form a company online. Starting from a website template, I made it their own, mapped the whole site and designed the formation module: the steps people go through to set up their company.",
            [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "May – June 2025"), ("Scope", "Website UI · information architecture · formation module"),
             ("Delivered", "Figma file, design-decisions PDF, handoff notes")],
            [("cs-bc/designator.webp", "Name and ending together", "Pick the legal ending, don't guess it.", "name"),
             ("cs-bc/agent.webp", "Explained where it's asked", "No help page mid-checkout.", "agent"),
             ("cs-bc/address-record.webp", "Reuse what they gave", "Three choices, two already filled.", "reuse")], t),
        problem(slug, "Legal vocabulary, right at the moment of paying.",
            "Forming a company asks for things most founders have never heard of: a designator, a registered agent, an address on record with the state. The first version of the checkout put all of it into four steps on one card, with a long list of offers beside it.",
            [("First-time founder", "Needs each choice explained without leaving the form."), ("Busy owner", "Knows what they want and wants to finish fast.")]),
        journey(slug, t, "From the first screen to a company being filed.",
            "Each step asks one thing, explains it in place, and keeps the price in view.",
            [("A founder's path", [
                ("Start", "Picks an entity type and a state on the home page.", "To begin right away.", "The real first step is in the hero.", "cs-bc/hero-4.webp", None),
                ("Choose a package", "Compares Standard, Premium and All-inclusive.", "See what each includes.", "Packages side by side, with ticks.", "cs-bc/packages.webp", None),
                ("Name the company", "Types the name and picks its ending.", "Not to get it wrong.", "The designator list beside the name.", "cs-bc/designator.webp", "name"),
                ("Appoint an agent", "Chooses a registered agent.", "Understand what it is.", "One line, three ticks, then the choice.", "cs-bc/agent.webp", "agent"),
                ("Address and extras", "Picks the address on record, adds extras.", "No retyping, no surprises.", "Two of three addresses prefilled; total always visible.", "cs-bc/address-record.webp", "reuse"),
                ("Pay and file", "Pays.", "Confidence it's handled.", "The order summary carries every choice to the end.", None, None)])]),
        moments(slug, "One legal question at a time.", M),
        outcome(slug, "Handed over, page by page.", "Beacon got a Figma file for every page, a PDF explaining the design decisions, and handoff notes for development. The project ran in four phases over 2–3 weeks.",
            changed=[("For founders", "Each legal step asked one at a time and explained where it's asked, with the total always in view."),
                     ("For Beacon", "A template turned into their own system of 30-plus pages, ready to build.")]),
        process(slug, "Map, palette, then the forms.", [
            ("The checkout, before and after.", "Version 1 put four steps on one card. Version 2 asks one thing per step and keeps the summary beside it.",
             thumbs([("cs-bc/v1-checkout.webp", "Before: four steps on one card"), ("cs-bc/address-record.webp", "After: one question per step")], 2, t)),
            ("Every page, mapped first.", "Thirty-plus pages in four menu sections. Guides are grouped by where the founder is: planning, growing or running the business.", smap),
            ("A palette of their own.", "The hero in five colours, with entity type, state and Start My Business right in it.",
             thumbs([(f"cs-bc/hero-{i}.webp", f"Option {i+1}") for i in range(5)], 5, t))]),
    ]


# ───────────────────────── SHOW CALLER ─────────────────────────

def show_caller(slug):
    t = "dk"
    M = [
        moment(slug, "glance", 1, "Live", "Now, next, who.",
            "The spotter glances at the screen for about a second while listening to the band. In that second they need what's happening now, what's next and who to frame.",
            "The top of the screen shows only the current cue, the sound to listen for and the players to frame, at display size, with the next cue beside it. "
            "Below, the cue list keeps every song, and the director's notes open only on the live cue.",
            "The one thing that matters is readable in about a second.",
            stage([("cs-sc/live-head.webp", "Caller view: the live cue, timer, next cue and GO", 3, 5, 94), ("cs-sc/rows.webp", "The cue list with song headers and director notes", 10, 24, 80)], t)),
        moment(slug, "hold", 2, "Off-script", "Hold is a state, not a note.",
            "Bands loop sections. The spotter has to tell the director to hold the shot, and remember to let go.",
            "One key turns the cue yellow and puts the instruction across the screen. It clears itself when the cue moves on, so a stale hold can't exist.",
            "The mode is impossible to miss, and impossible to forget to undo.",
            compare(("cs-sc/live-head.webp", "running"), ("cs-sc/vamp-head.webp", "holding"), t)),
        moment(slug, "plot", 3, "Live", "Point at the person.",
            "Names are slow to read, and the director thinks in positions on the stage.",
            "The stage plot lights the players the current cue calls and outlines the ones the next cue will call. It can pop out onto a second screen the director can see.",
            "Show where, instead of making people translate a name.",
            stage([("cs-sc/plot.webp", "Stage plot with the called and on-deck players", 6, 5, 88)], t), split=True),
        moment(slug, "safe", 4, "Throughout", "One wrong keypress is a missed shot.",
            "Live input under pressure is where tools fail.",
            "Space is GO and can't fire twice. Keys stand down while you're typing. L locks the show so nothing can be edited mid-set, and ? shows every shortcut. Close the laptop and the playhead, timers and hold all come back.",
            "The safe thing is the default, under pressure.",
            stage([("cs-sc/standby-head.webp", "Standby: press Space to take the first cue", 3, 6, 68), ("cs-sc/locked-bar.webp", "Show mode, editing locked", 3, 30, 68), ("cs-sc/shortcuts.webp", "Every keyboard shortcut", 74, 4, 23)], t)),
    ]
    return [
        overview(slug,
            "When a concert is filmed, a spotter beside the camera director calls shots from the music: a fill, a solo, a vocal entry. I designed and built Show Caller for our camera desk at Pradeep Kumar's shows. "
            "It runs on one laptop, with no network.",
            [("Role", "Product design · front-end"), ("For", "Pradeep Kumar Live broadcasts"), ("When", "Sep – Oct 2026"), ("Stack", "React · TypeScript · Vite · Tailwind · Zustand"),
             ("Used at", "The Ireland show: 38 songs, 285 cues")],
            [("cs-sc/live-head.webp", "Now, next, who", "Read in about a second.", "glance"),
             ("cs-sc/vamp-head.webp", "Hold is a state", "One key, and it clears itself.", "hold"),
             ("cs-sc/plot.webp", "Point at the person", "The stage lights who to frame.", "plot")], t),
        problem(slug, "About a second to read, while listening.",
            "The spotter listens to the band and watches the director, and glances at the screen for about a second. Songs don't always go to plan, and a wrong keypress is a shot nobody gets back.",
            [("Spotter", "Calls the shots, eyes mostly off the screen."), ("Camera director", "Needs the call early, with the right player named."), ("Show writer", "Writes hundreds of cues and fixes them between songs.")]),
        journey(slug, t, "From writing the show to the last song.",
            "The same tool serves the writer before the show and the spotter during it.",
            [("A show", [
                ("Write the show", "Writes cues per song, sets columns, places players on the stage plot.", "Speed, and nothing lost.", "Columns are data; the plot is at real scale.", "cs-sc/rows.webp", None),
                ("Standby", "Opens the show before the first song.", "To know what to press.", "Press Space to take the first cue; ? for shortcuts.", "cs-sc/standby-head.webp", "safe"),
                ("Go", "Presses Space on each cue.", "Now, next and who, at a glance.", "The live cue at display size, next beside it.", "cs-sc/live-head.webp", "glance"),
                ("Off-script", "The band loops a section.", "Tell the director to hold.", "V turns the cue yellow; it clears itself.", "cs-sc/vamp-head.webp", "hold"),
                ("Between songs", "Fixes a cue, or locks the show.", "No accidental edits mid-set.", "L locks editing; the transport still works.", "cs-sc/locked-bar.webp", "safe"),
                ("After", "Exports the show.", "Reuse it next time.", "Shows live in a library, exported as files.", None, None)])]),
        moments(slug, "Read it in a second, drive it with one key.", M),
        outcome(slug, "The Ireland show ran on it.", "We built and ran the Ireland show in Show Caller.",
            nums=[("285", "cues"), ("38", "songs"), ("8", "players"), ("0", "network needed")],
            changed=[("For the spotter", "One key, one glance, and no way to double-fire."), ("For the director", "The call arrives with a position on the stage, not just a name.")]),
        process(slug, "A cue list you can shape.", [
            ("Your own columns.", "Section, ear trigger and targets are built in, because the transport reads them. Camera, shot, lighting and hold are columns you can add, rename, reorder or hide.", ""),
            ("One operator, by design.", "With no network there's no sync between devices. That's deliberate, for reliability: two spotters would need two show files.", "")]),
    ]


# ───────────────────────── OUTREACH ─────────────────────────

def outreach(slug):
    t = "dk"
    M = [
        moment(slug, "home", 1, "In an emergency", "Every emergency action, two taps from home.",
            "In a disaster nobody browses. People need the news, what to do and who to call, even on a weak signal.",
            "Four round buttons hold the whole app: home, news, volunteer and donate, and the menu. The home puts current news, emergency numbers and preventive tips on one screen, and each number is one tap to call.",
            "Big, close targets for a stressful moment, and calls work when data doesn't.",
            stage([("cs-or/home.webp", "OutReach home", 8, 5, 26, "ph"), ("cs-or/dock.webp", "The dock", 42, 10, 40), ("cs-or/numbers.webp", "Emergency numbers", 42, 28, 52)], t)),
        moment(slug, "help", 2, "Giving help", "Wanting to help becomes a place and a time.",
            "People want to help, but help is vague until it has a place, a time and one thing to do.",
            "Live support shows relief drives near you as cards with one button, Volunteer. Donation campaigns sit underneath, and a map shows where each drive is, with Volunteer and Donate on its card.",
            "One clear action turns good intentions into showing up.",
            stage([("cs-or/live.webp", "Volunteer: live support and donation campaigns", 10, 5, 28, "ph"), ("cs-or/map.webp", "Relief points on a map", 46, 9, 24, "ph")], t)),
    ]
    return [
        overview(slug,
            "When a flood hits, help usually exists. Volunteers, NGOs and doctors are ready, but the people who need them can't find them. OutReach is my app concept that connects the two.",
            [("Type", "UX study · mobile app concept"), ("My part", "Research · structure · wireframes · UI"), ("For", "Anyone aged 16–65 who needs help or wants to give it"),
             ("Started from", "The Chennai floods and the Turkey–Syria earthquake appeal")],
            [("cs-or/home.webp", "Two taps from home", "News, S-O-S and numbers up front.", "home"),
             ("cs-or/numbers.webp", "Numbers without data", "One tap to call.", "home"),
             ("cs-or/live.webp", "Help, made concrete", "A place, a time, one button.", "help")], t),
        problem(slug, "Help exists. Finding it is the hard part.",
            "In a disaster, risk information spreads slowly, and many people don't know what a disaster can do until it happens. Relief plans exist, and local people could add a faster channel if someone helped organise them. "
            "Apps like 112 India, Shakthi and the Red Cross tools each serve one group well.",
            [("People who need help", "Report it, find relief nearby, get clear instructions."), ("People who want to help", "Volunteer, donate or join a drive."), ("Everyone", "Often on a weak signal.")]),
        journey(slug, t, "Two paths through one app.",
            "The same app serves someone in trouble and someone who wants to help.",
            [("Needing help", [
                ("Stay informed", "Reads current news and forecasts.", "To know what's coming.", "Current news first on the home.", "cs-or/home.webp", "home"),
                ("Prepare", "Reads preventive tips.", "What to do before it hits.", "Preventives on the home screen.", None, None),
                ("Emergency", "Calls for help or reports it.", "Speed, on a weak signal.", "One-tap numbers; S-O-S in the menu.", "cs-or/numbers.webp", "home")]),
             ("Giving help", [
                ("See what's happening", "Opens volunteer and donate.", "Where help is needed.", "Live relief drives near you.", "cs-or/live.webp", "help"),
                ("Show up", "Finds the drive on the map, volunteers or donates.", "A place, a time, one action.", "Volunteer and Donate on the map card.", "cs-or/map.webp", "help")])]),
        moments(slug, "Both sides of a disaster, in one place.", M),
        outcome(slug, "A concept, end to end.", "OutReach is a study: research, structure, wireframes and UI for a disaster-response app.",
            changed=[("For people in trouble", "News, what to do and who to call, on one screen."), ("For helpers", "A drive with a place, a time and one button.")]),
        process(slug, "Research, structure, then screens.", [
            ("What I set out to do.", "Core functions: news and updates, tips to get through it, a way to report and seek help through NGOs. Design goals: get people through safely, be there anytime, work without cellular data, keep information clear.", ""),
            ("Site map.", "Home branches into News, Seek Help and Volunteer / Donate.", f'<div class="rv">{stage([("or/sitemap.webp", "OutReach site map", 3, 4, 94)], t)}</div>'),
            ("Wireframes.", "Request, support and service, then news, articles, donate and maps.", f'<div class="rv">{stage([("or/wireframes.webp", "OutReach wireframes", 8, 4, 84)], t)}</div>')]),
    ]
