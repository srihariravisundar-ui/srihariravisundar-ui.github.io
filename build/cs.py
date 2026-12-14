"""UX case studies (v28). Every product page follows one structure:
overview and what makes it different → the problem → who uses it → decisions, each shown as an
element close-up with numbered notes and the principle behind it → how it got there → outcome.
Pictures are crops of real elements from the design files or the running app, not whole screens."""

from cases import img


def _sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="cs-s {cls}" id="{slug}-{sid}">{html}</section>')


def _meta(rows):
    return '<dl class="cs-meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def overview(slug, lede, usp, rows):
    return _sec(slug, "overview", "Overview",
        f'<div class="w cs-ov"><div class="cs-ov-l rv"><span class="lbl">Overview</span><p class="cs-lede">{lede}</p></div>'
        f'<div class="cs-ov-r rv"><div class="cs-usp"><span class="k">What makes it different</span><p>{usp}</p></div>{_meta(rows)}</div></div>')


def problem(slug, title, paras, hmw):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return _sec(slug, "problem", "Problem",
        f'<div class="w cs-pb"><div class="rv"><span class="lbl">The problem</span><h3>{title}</h3></div>'
        f'<div class="cs-pb-b rv"><div class="cs-pb-t">{ps}</div><blockquote class="cs-hmw"><span class="k">How might we</span>{hmw}</blockquote></div></div>')


def people(slug, title, rows, note=""):
    """rows: (who, when they use it, what they need from it)"""
    body = "".join(f'<li class="rv"><b>{w}</b><span class="c">{c}</span><span class="n">{n}</span></li>' for w, c, n in rows)
    nt = f'<p class="cs-note rv">{note}</p>' if note else ""
    return _sec(slug, "people", "People",
        f'<div class="w cs-pp"><div class="rv"><span class="lbl">Who uses it</span><h3>{title}</h3></div>'
        f'<ol class="cs-ppl"><li class="hd" aria-hidden="true"><b>Who</b><span class="c">When</span><span class="n">What they need</span></li>{body}</ol>{nt}</div>')


def _pins(pins, start=0):
    return "".join(f'<span class="pin" data-p="{start+i+1}" style="--x:{x}%;--y:{y}%" aria-hidden="true">{start+i+1}</span>' for i, (x, y, _) in enumerate(pins))


def _fig(src, alt, pins=(), tone="light", fit=None, cap="", v="", start=0):
    st = f' style="--fw:{fit}px"' if fit else ""
    vv = f'<span class="v">{v}</span>' if v else ""
    c = f"<figcaption>{vv}{cap}</figcaption>" if (cap or v) else ""
    return f'<figure class="spec t-{tone}"{st}><div class="st"><div class="pz">{img(src, alt)}{_pins(pins, start)}</div></div>{c}</figure>'


def specimen(src, alt, pins=(), tone="light", fit=None, cap="", start=0):
    """One element, cropped from the real design, with numbered pins over it."""
    return _fig(src, alt, pins, tone, fit, cap, "", start)


def decision(n, title, why, how, principle, figs, pins=(), wide=False, flip=False):
    """figs: html from specimen(); pins: the notes for the first specimen's pins, in order."""
    notes = "".join(f'<li data-p="{i+1}"><i>{i+1}</i><span>{t}</span></li>' for i, (_, _, t) in enumerate(pins)) if pins else ""
    ol = f'<ol class="dec-pins">{notes}</ol>' if notes else ""
    cls = "dec rv" + (" wide" if wide else "") + (" flip" if flip else "")
    return (f'<article class="{cls}"><div class="dec-fig">{figs}</div><div class="dec-tx"><span class="dec-n">{n:02d}</span><h4>{title}</h4>'
            f'<p class="dec-why"><b>Why</b>{why}</p><p class="dec-how"><b>What I did</b>{how}</p>{ol}'
            f'<p class="dec-pr"><span>Principle</span>{principle}</p></div></article>')


def decisions(slug, title, intro, items):
    return _sec(slug, "decisions", "Decisions",
        f'<div class="w cs-dh rv"><span class="lbl">Design decisions</span><h3>{title}</h3><p class="t">{intro}</p></div>'
        f'<div class="w cs-decs">{"".join(items)}</div>')


def evo(steps, cols=None, tone="light"):
    """steps: (src, version, what changed)"""
    n = cols or len(steps)
    return f'<div class="evo rv" style="--n:{n}">' + "".join(_fig(s, v, (), tone, None, t, v) for s, v, t in steps) + "</div>"


def pair(before, after, tone="light"):
    (bs, bt), (as_, at) = before, after
    return f'<div class="pair rv">{_fig(bs, bt, (), tone, None, bt, "Before")}{_fig(as_, at, (), tone, None, at, "After")}</div>'


def process(slug, title, intro, blocks):
    """blocks: (heading, text, html)"""
    b = "".join(f'<div class="cs-pr-b"><div class="cs-pr-h rv"><b>{h}</b><p>{t}</p></div>{x}</div>' for h, t, x in blocks)
    return _sec(slug, "process", "Process",
        f'<div class="w cs-pr"><div class="rv"><span class="lbl">How it got there</span><h3>{title}</h3><p class="t">{intro}</p></div>{b}</div>')


def outcome(slug, title, text, nums=(), extra=""):
    nr = ('<div class="cs-nums rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>") if nums else ""
    return _sec(slug, "outcome", "Outcome",
        f'<div class="w cs-out"><div class="rv"><span class="lbl">Outcome</span><h3>{title}</h3><p class="t">{text}</p></div>{nr}{extra}</div>')


def principles(slug, rows):
    """A short recap: each principle and where it shows up on this page."""
    return _sec(slug, "principles", "Principles",
        '<div class="w cs-pl"><div class="rv"><span class="lbl">Principles on this page</span></div><ul class="rv">'
        + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rows) + "</ul></div>")


# ───────────────────────── PAYDAY ─────────────────────────

def payday(slug):
    S = []
    S.append(overview(slug,
        "Companies that already kept their people in basic HR software still needed payroll, and didn't want a whole new platform to get it. "
        "PayDay is that payroll. I was the senior designer at 4iApps and led a small design team, from research and naming to the pay run and the setup screens.",
        "It sits beside the HR system a company already has, under that company's own brand. So it had to be predictable enough for experts who set it up once and run it every month.",
        [("Role", "Senior UI/UX designer · led a small design team"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"),
         ("Platform", "Web app, white-labelled"), ("Built on", '<a href="https://minimals.cc/" target="_blank" rel="noopener">Minimal UI</a> (MUI), with our own components'),
         ("Status", "Live for B2B clients in a customised format")]))
    S.append(problem(slug, "Payroll is unforgiving, and every client brings its own rules.",
        ["Before the first run, each client sets up its own world: legislations, grades, jobs, job families, locations, enterprises. "
         "That's fifteen setup modules full of records that other records depend on.",
         "Then the run itself is strictly in order. Back pay is settled first, the run is calculated, the money is checked, and it's signed off before anyone is paid. "
         "One wrong record or one skipped step means someone gets the wrong salary."],
        "make a dense, rule-heavy setup feel predictable, so an admin can't break payroll by accident?"))
    S.append(people(slug, "Four roles, each with its own keys.", [
        ("Payroll admin", "Sets up the master data once, then runs payroll every month.", "The same way of working in every module, and no surprises when a record is in use."),
        ("Finance manager", "Checks the money before it moves.", "The whole pay-out in one place, and a way back if it looks wrong."),
        ("Analyst", "Reads payroll data and reports.", "Read-only access to what they need, nothing they could change by mistake."),
        ("Super admin", "Sets up the client's users and access.", "Access built from roles, menus and menu entries, each with its own level: full, create, edit, delete or read only.")],
        "These are the four roles in the access model, each with a start date and its own security PIN. One person can hold more than one role."))
    D = []
    p1 = [(15.7, 8, "The module and page sit in the header, so you always know where you are."), (74.8, 17.5, "Add one record, or import many."),
          (78.6, 40.5, "Every record carries the dates it's valid for."), (92.5, 56, "Status reads as a coloured chip with its word inside."), (22.0, 92, "The list says when it was last changed.")]
    D.append(decision(1, "One pattern, fifteen modules.",
        "Admins spend their setup weeks moving between grades, jobs, locations and legislations. If each module worked differently, they'd relearn the screen every time.",
        "Every setup module uses the same list and the same eight states: the list, a selected row, add, add with options, edit, view, a blocked delete and a confirmed delete. "
        "Learn it once in Grades and you already know Jobs.",
        "Consistency and standards. Recognition rather than recall.",
        specimen("cs-pd/grades.webp", "The Grades list in PayDay VER 1.0, demo data", p1), p1, wide=True))
    p2 = [(90, 41, "Effective start and end dates on every record."), (58, 61, "Global or specific: which business units this grade belongs to."), (49, 80, "Active or inactive, set right here.")]
    D.append(decision(2, "Records that know their dates.",
        "Payroll changes take effect on a date, and old runs still need the old values. Overwriting a record would rewrite history.",
        "Each record has an effective start and end date, and a scope: global, or specific business units. Both are chosen at the moment of creating it, so nobody has to remember to come back and set them.",
        "Match the real world. Make the important choice at the point of decision.",
        specimen("cs-pd/add-grade.webp", "Add New Grade dialog", p2, fit=480), p2))
    p3 = [(8, 61, "It says why, in plain words."), (95, 76, "Take Me There opens the place it's used.")]
    D.append(decision(3, "A delete that explains itself.",
        "Deleting a grade that's still in use would break every record that points to it. A grey, disabled button wouldn't say why.",
        "Delete is always there, but when the record is in use it stops and says so, with a button that takes you to where it's used. When it's free to delete, a second dialog asks you to confirm and says it can't be undone.",
        "Error prevention. Help people recognise and recover from errors.",
        specimen("cs-pd/delete-blocked.webp", "Grade cannot be deleted as it is in use", p3, fit=440) + specimen("cs-pd/delete-confirm.webp", "Delete Grade confirmation", (), fit=440, cap="When it's safe: confirm, and it can't be undone"), p3, flip=True))
    p4 = [(51, 7, "A toast confirms what just happened: Created New Grade: 02."), (25, 25, "Pick the columns you need."), (41, 23, "Filters sit beside search."),
          (51, 81, "A grade used in several business units lists them on hover, instead of widening the column."), (87, 79, "Edit and Delete live in the row's own menu.")]
    D.append(decision(4, "Dense tables that stay readable.",
        "Setup lists get long, and admins scan them for one record among hundreds.",
        "The table stays narrow and quiet. Columns can be hidden, long values open on hover, row actions sit in the row's menu, and changes are confirmed with a toast. "
        "The same table pattern carried into the live app, with status tabs that show their counts.",
        "Aesthetic and minimalist design. Visibility of system status.",
        specimen("cs-pd/table-controls.webp", "Table controls: columns, filters, hover list, row menu and toast", p4)
        + specimen("cs-pd/status-tabs.webp", "Loans and advances header in the live app, demo data", (), cap="In the live app: status tabs with counts, filters and export"), p4, wide=True))
    p5 = [(44, 4.5, "Each run says what kind it is and where it stands: Yet to Process."), (68, 17, "Money first: total gross, deductions and net pay."),
          (91, 29, "Then people: employees, processed, hires, exits and holds."), (80, 5, "One arrow into the run.")]
    p5b = [(46, 5, "The six most common jobs, one click away."), (16, 47, "The date that matters is pinned above the calendar.")]
    D.append(decision(5, "Start with what's due.",
        "A payroll admin opens the app with three questions: which runs are due, how much money each one moves, and whose pay has changed.",
        "The dashboard answers them in that order. Each run gets a card: regular monthly, final settlement or off-cycle. The next payday is pinned above the calendar. "
        "The run itself is a stepper, because it can only happen in order.",
        "Visibility of system status. Progressive disclosure.",
        specimen("cs-pd/run-cards.webp", "Pay run cards on the dashboard, demo data", p5) + specimen("cs-pd/payday-side.webp", "Recent actions and next payday", p5b, fit=360, cap="Recent actions and the next payday", start=len(p5)), p5 + p5b, flip=True))
    p6 = [(32, 17, "Overview: the things you check."), (45, 41.5, "Management: the setup you maintain."), (34, 80, "Service: global settings, out of the way."), (75, 44, "A count on the module.")]
    D.append(decision(6, "A menu grouped by intent.",
        "Fifteen setup modules in a flat list would bury the screens people use every day.",
        "The sidebar is grouped by what you came to do: Overview for insights, payroll, pay runs and reports; Management for the setup modules, folded under Manage; Service for global settings. "
        "The country sits at the foot of the menu with its flag, because payroll rules change at the border.",
        "Information architecture by frequency of use. Match the real world.",
        specimen("cs-pd/nav.webp", "PayDay VER 1.0 sidebar", p6, fit=260), p6))
    S.append(decisions(slug, "Make it hard to get payroll wrong.", "Six decisions, each shown on the element where it lives. The setup pieces are from VER 1.0, when the product still carried a working name; the dashboard and loans pieces are from the live app. All data is made up.", D))
    S.append(process(slug, "Research, workflows, then screens.",
        "I mapped how payroll already works before drawing anything, and every module moved through the same review steps.", [
        ("Research before screens.", "I studied Darwinbox's app, 4iApps' own Oracle-based systems and other competitors, and mapped Darwinbox's whole menu structure before drawing ours. "
         "The payroll workflow, the product flow and a task flow for every input were mapped in FigJam, with their decision points.", ""),
        ("A stepper, after an accordion.", "On 14 October 2024 I drew the pay run both ways. An accordion lets you open any section in any order; a stepper shows the stages in a line and marks the ones that are done. "
         "The model is strictly sequential, so the stepper won. It went through daily rounds from 21 to 23 October, versions 2.2 and 2.3 on 11 November, and 2.4 was approved on 12 November with its task flow.", ""),
        ("The sign-in sells the product.", "PayDay is white-labelled, so the sign-in is the first thing a client's staff see. I drew nine sign-in options. The later ones show pieces of the real product beside the form, with one line each on what it does.",
         evo([("cs-pd/login-1.webp", "Early", "A card on shapes."), ("cs-pd/login-5.webp", "Middle", "Split screen, an illustration and one benefit."),
              ("cs-pd/login-9a.webp", "Later", "Pieces of the real product beside the form."), ("cs-pd/login-9c.webp", "Sign-up", "The same frame for creating an account.")], 4, "dark")),
        ("Rough work to approved.", "Every module moved through the same four Figma pages: rough work, work in progress, for approval, then approved and pushed, with a dated task flow for each approved module.", "")]))
    S.append(outcome(slug, "Live, white-labelled, and still growing.",
        "PayDay's payroll is live for B2B clients in a customised format. I named it PayDay, drew its logo and designed a four-page sales brochure. "
        'It has since grown into a bigger HR suite at <a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>; this page covers my work up to May 2025.',
        extra=evo([(f"pd/brochure-{i}.webp", "Brochure", t) for i, t in enumerate(["Cover", "What PayDay does", "Modules", "Back cover"], 1)], 4, "dark")))
    return S


# ───────────────────────── HANDDY ─────────────────────────

def handdy(slug):
    S = []
    S.append(overview(slug,
        "Handdy records how a company's working day is spent: hours, attendance, the apps and websites people use. Its desktop tracker and mobile app collect the data; the web app is where it's read. "
        "I redesigned the web app from top to bottom.",
        "One record of the working day, read two ways: by the person whose day it is, and by the manager looking across a team. And the company itself decides what counts as work.",
        [("Role", "UI/UX designer · full redesign of the web app"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app, fed by a desktop tracker and a mobile app"),
         ("Status", "Live. Handdy runs on this design, with small updates since.")]))
    S.append(problem(slug, "Too many pages, and the answer buried in each one.",
        ["The old app had grown page by page, with no order to it. People came for one thing, like this week's hours or who's late today, and had to hunt for it across a sprawl of separate pages.",
         "The data itself was dense: timesheets, attendance, apps, websites, screenshots, leave. Shown small and all at once, none of it stood out."],
        "help people get straight to the one thing they came for, and see the answer before the detail?"))
    S.append(people(slug, "The same screens, three kinds of people.", [
        ("Employee", "Checks their own day and week.", "My hours, my timesheet, my productivity, without wading through the team's."),
        ("Team manager", "Looks across a team, often first thing in the morning.", "Who's working, who's late against their own shift, and where the hours went."),
        ("Admin", "Sets the company's rules.", "One place for settings, leave policy and what counts as productive.")]))
    D = []
    p1 = [(35, 50, "Me: my own day and week."), (79, 50, "Team: everyone I manage, on the same screen.")]
    D.append(decision(1, "Me or Team, one switch.",
        "Employees and managers need the same modules from two angles. The old app answered that with separate pages.",
        "Every module got a single Me / Team switch at the top. The screen keeps its layout and swaps whose data it shows, so there's one place to learn instead of two.",
        "Consistency. Fewer places to look.",
        specimen("cs-hd/switch.webp", "Insights header with the Me / Team switch", p1, fit=520), p1))
    D.append(decision(2, "The answer first, in big numbers.",
        "People open Insights to know how their week went. In the old app that answer was small and scattered.",
        "Insights opens on four numbers set large and bold: time worked, productive hours, unproductive hours and productivity, each with its change from last week. Everything below explains them.",
        "Visual hierarchy. Glanceable status.",
        specimen("cs-hd/kpi.webp", "The four headline numbers in Insights", (), cap="Time worked, productive hours, unproductive hours and productivity, each with its change from last week"), wide=True))
    p3 = [(59.2, 33, "A thin coloured edge marks the kind of time: green for work, yellow for a break."), (14, 50, "Weekends read as Week Off."), (60, 92, "Daily totals for work and break hours under every column.")]
    D.append(decision(3, "Timesheets you read like a timeline.",
        "A week of work blocks is a lot of information. The first version filled every block with colour and printed the project, client and task inside each one.",
        "Version by version the blocks got quieter: a thin coloured edge for the kind of time, weekends marked Week Off and daily totals under every day. The timesheet opens by day, week or month.",
        "Aesthetic and minimalist design. Pre-attentive cues: colour and position carry the type of time.",
        specimen("cs-hd/ts-final.webp", "Final timesheet week view", p3), p3, flip=True))
    p4 = [(10.5, 43, "On time, early or late, against each person's own shift."), (29, 43, "Their shift, so the judgement is fair."), (93.5, 43, "Online, offline, idle or logged in, with an icon and the word.")]
    D.append(decision(4, "Late for whom?",
        "A team works different shifts: day, evening, noon. Judging everyone against 9 o'clock would mark half the team late.",
        "Who is working today measures each person against their own shift. Colour carries the status, and the word is always written beside it, so it reads without colour too. Names are left out here.",
        "Match the real world. Don't rely on colour alone (WCAG 1.4.1).",
        specimen("cs-hd/working-status.webp", "Who is working today, status columns only", p4), p4, wide=True))
    p5 = [(16.5, 50, "Productive, unproductive, neutral or unclassified, set per app or website."), (96, 11, "The hours behind each one.")]
    D.append(decision(5, "The company decides what counts as work.",
        "Productive and unproductive only mean something once someone defines them, and a chat app can be work for one team and a distraction for another.",
        "Classification got its own module. Admins mark every app and website, per business unit, with categories and a default, so the rule behind every productivity number is in plain sight.",
        "Transparency. User control.",
        specimen("cs-hd/classification.webp", "Productivity classification", p5), p5, flip=True))
    D.append(decision(6, "Settings with a shape.",
        "Company rules, user access, app behaviour and leave were spread across separate pages.",
        "Settings fall into four groups: General, User Management, Application and Leave. Each group lists its pages in plain words. Individual employee settings override the global ones, and the screens say so.",
        "Information architecture. Recognition rather than recall.",
        specimen("cs-hd/settings-ia.webp", "The four settings groups"), wide=True))
    S.append(decisions(slug, "Get to the answer, then the detail.", "Six decisions, each shown on the element itself. Names and client names are kept off this page.", D))
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    smap = '<div class="smap hd-map rv">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    S.append(process(slug, "Order first, then about ten timesheets.", "The structure came before the screens, and the timesheet went through the most rounds.", [
        ("Eight modules in one sidebar.", "I grouped every feature into eight modules. Inside a module, its pages sit as tabs along the top with one filter bar for team, person, time zone and dates. Two clicks reach any page.", smap),
        ("The timesheet, round by round.", "About ten versions of the week view alone. Each step took something away.", evo([
            ("cs-hd/ts-v1.webp", "Early", "Every block filled with colour, project, client and task inside."),
            ("cs-hd/ts-v2.webp", "Next", "Blank blocks with a coloured edge, Week Off, daily totals."),
            ("cs-hd/ts-v3.webp", "Later", "A lighter grid and type."),
            ("cs-hd/ts-final.webp", "Final", "Shorter times, clearer rows, the same rules.")], 4)),
        ("The month at a glance.", "The same blocks, folded into a month: hours worked and break per day, holidays marked.", f'<div class="rv">{specimen("cs-hd/ts-month.webp", "Timesheet month view")}</div>')]))
    S.append(outcome(slug, "Live, on this design.", "Handdy runs on this redesign today, with small updates since."))
    return S


# ───────────────────────── BREAKTHROUGHS ─────────────────────────

def breakthroughs(slug):
    S = []
    S.append(overview(slug,
        "Breakthroughs is the app for people on Antano &amp; Harini's programmes. A programme has a before, an event and an after. "
        "Version 3 is my redesign, and it's the app that's live today.",
        "The app changes with where you are in the programme. Its home rearranges itself around your current mode, so there's always one next thing to do.",
        [("Role", "UI/UX designer · v3 redesign and interactive prototypes"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"),
         ("Status", "Live. The app runs on v3, with small updates since.")]))
    S.append(problem(slug, "The same person needs different things a month apart.",
        ["A month before an event, a participant needs to decide which city to attend and prepare. On the day, they need their stage and their place in the queue. Afterwards, they need to keep practising and share what changed.",
         "In the earlier home, the mode was a small button in the corner of a feed, and today's task was somewhere inside it."],
        "make the app always show the one thing that matters at this point in the programme?"))
    S.append(people(slug, "Participants first, and the team that runs the event.", [
        ("Participant", "Before, during and after a programme.", "To know what's next, answer quickly, and not lose their place."),
        ("Event team", "Queue admins and specialists on the day.", "To call people in order and reach them without a crowd at the desk."),
        ("Community", "Everyone on the programme.", "To see each other's breakthroughs and the event's photos in one feed.")]))
    D = []
    mods = [("locked", "Locked"), ("support", "Journey Support"), ("preparation", "Preparation"), ("installation", "Installation Event"), ("event", "Event"),
            ("integration", "Integration"), ("investment", "Investment"), ("performance", "Performance"), ("defaulted", "Defaulted")]
    grid = '<div class="modes">' + "".join(_fig(f"cs-bt/m-{k}.webp", n + " mode", (), "light", None, n, f"{i+1:02d}") for i, (k, n) in enumerate(mods)) + "</div>"
    D.append(decision(1, "Nine modes, one home.",
        "A programme has distinct stages, and each one asks something different of the participant.",
        "I worked out nine modes that follow a participant through a programme, from Locked to Performance. A chip under the header names the current mode, and the top of the home changes with it: "
        "a support call to book, the next event to RSVP for, a welcome to the arena, a congratulations and a playlist after the event.",
        "Match between the system and the real world. Context over navigation.",
        grid, wide=True))
    p2 = [(96, 14, "One question per programme: Are you coming?"), (96, 52, "A programme in several cities lists each with its dates."),
          (96, 65.5, "Not attending any is an answer too."), (96, 87, "Answered: your response has been noted, with Revert choice."), (96, 97, "Dates are marked tentative.")]
    D.append(decision(2, "Answer once, change your mind later.",
        "The team needs to know who's coming where, and participants hesitate to commit to dates that might move.",
        "Upcoming programmes sit on the home as cards, each asking one question. Once answered, the card says so and offers Revert choice. A note says the dates may still change.",
        "User control and freedom. One question at a time.",
        specimen("cs-bt/rsvp.webp", "Plan Your Journey Ahead cards", p2, tone="dark", fit=330), p2, flip=True))
    p3 = [(56, 31, "Ready For Consultation: what's happening, in the app's words."), (97, 45, "Your token number has been generated."), (70, 85, "Your place in the queue, big.")]
    p3b = [(96, 18, "A notification the evening before: when it starts and how to be ready.")]
    D.append(decision(3, "Your place in the queue, on your phone.",
        "Diagnostics days mean a lot of waiting, and a crowd around the desk helps nobody.",
        "Your stage card turns into a token and a queue position. A notification says when your session starts and to come rested. If you miss your turn, you stay at the top of the queue.",
        "Visibility of system status. Reduce anxiety while waiting.",
        specimen("cs-bt/queue.webp", "Ready For Consultation with queue position", p3, tone="dark", fit=420)
        + specimen("cs-bt/lock-notify.webp", "Notification: Ready For Consultation", p3b, tone="dark", fit=420, cap="The push notification", start=len(p3)), p3 + p3b))
    p4 = [(36, 8, "Old pattern: what they lived with."), (40, 44, "New behaviour: what replaced it.")]
    D.append(decision(4, "A post with a shape.",
        "Writing about a personal change on a blank box is hard, and the feed is what keeps people practising between events.",
        "The app is named after its main post. A breakthrough has two parts, the old pattern and the new behaviour, so every post is a small before and after in the participant's own words. The prompt does half the writing.",
        "Recognition rather than recall. Lower the effort to contribute.",
        specimen("cs-bt/post-pattern.webp", "A breakthrough post, name left out", p4, tone="dark", fit=420), p4, flip=True))
    p5 = [(62, 40, "The mode chip under your name: Walk-In Clinic."), (53, 82, "Event Mode stays visible beneath it.")]
    D.append(decision(5, "Say which mode you're in.",
        "If the home changes on its own, people need to know why.",
        "The current mode sits in a chip under the header in every state, with an info button beside it. In v3 a walk-in clinic gets its own chip, with Event Mode still named beneath it.",
        "Visibility of system status.",
        specimen("cs-bt/mode-chip.webp", "Header with the Walk-In Clinic chip", p5, tone="dark", fit=460), p5))
    S.append(decisions(slug, "One next thing, whatever the stage.", "Five decisions, shown on the elements themselves. Participants' photos and names are blurred or cropped out.", D))
    S.append(process(slug, "From a feed to an app that follows you.", "The before and after, and the wireframe where the performance tracking was worked out.", [
        ("The home, before and after.", "The old home put a Preparation Mode button in a corner of a feed. In v3 the mode is part of the header and the home is built around it, with the RSVP cards in the feed.",
         pair(("cs-bt/v1-home.webp", "The earlier home"), ("cs-bt/v3-home.webp", "v3, live"))),
        ("Thinking out loud on the wireframe.", "For Performance mode I annotated the wireframe with what each part was for: a progress indicator showing how much is left in the stage, a prompt when someone hasn't posted for a while, "
         "a stage indicator to show what's next and spark curiosity, and the four metrics in one place.",
         f'<div class="rv">{specimen("cs-bt/tracker-wire.webp", "Annotated Performance mode wireframe", (), tone="dark", fit=520)}</div>')]))
    S.append(outcome(slug, "v3 is the live app.", "Breakthroughs runs on this redesign today, with small updates since."))
    return S


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def osai(slug):
    S = []
    S.append(overview(slug,
        "Osai Kekkudho is Pradeep Kumar's album on vinyl. Every copy comes with a card that mints its owner a digital imprint: a personal listening licence, so the record plays on their phone too. "
        "I worked on the album art, the packaging, the minting experience and the website.",
        "A physical record that's also a key. The imprint stays with its owner and can't be resold, and getting it had to work for music fans who have never touched crypto.",
        [("Role", "Product, packaging &amp; web"), ("For", "Pradeep Kumar · Poorvaa"), ("When", "2025–26"), ("Platform", "Vinyl and card · website on the Internet Computer"),
         ("Built with", "Zaytrics (development)"), ("Status", "Live. Edition 1 sold online and at listening sessions.")]))
    S.append(problem(slug, "Web3 asks for things most music fans have never done.",
        ["Owning something on a blockchain usually means a wallet app, a seed phrase and a lot of new words. Most people buying a vinyl have done none of that, and they're holding a record, not a phone.",
         "And there are two systems behind one purchase: Shopify sells and ships the record; the Internet Computer site handles the licence. The buyer shouldn't have to see the seam."],
        "make minting feel like scanning a ticket, for someone holding a record in their hands?"))
    S.append(people(slug, "Who the record is for.", [
        ("The listener", "At home, record in hand.", "To get the album onto their phone without learning crypto first."),
        ("Session guests", "At listening sessions in cafés and studios.", "To buy, mint and listen on the spot."),
        ("The label", "Selling online and at sessions.", "Numbered editions it can trust, across cities and channels.")]))
    D = []
    p1 = [(27, 20, "Five steps, numbered, each with a picture of the screen you'll see."), (49.5, 61, "What success looks like, before you start."),
          (16, 74, "This copy's own unique key."), (83, 36, "Room to write down the recovery phrase, 24 words.")]
    D.append(decision(1, "The card is the manual.",
        "The moment someone wants to mint, they're holding the record, not reading a website.",
        "The instructions are printed inside the card, next to that copy's own key: scan, connect, create an identity, enter the key, mint. The facing page has space to write the recovery phrase, so the card becomes the safe place to keep it.",
        "Help where the task happens. Recognition rather than recall.",
        specimen("cs-ok/card-inside.webp", "Inside of the digital imprint card", p1) + specimen("cs-ok/card-outside.webp", "Outside of the card, line art", (), fit=640, cap="The outside: line art from the album world"), p1, wide=True))
    p2 = [(93, 40, "Scan the card's QR code."), (94, 79, "Or type the 6-digit key.")]
    D.append(decision(2, "Two ways in.",
        "A QR code is quickest, but not every device can scan one.",
        "The portal asks for the QR code first and offers the 6-digit key as an equal second way, with one plain line explaining what both do.",
        "Flexibility. Always have a fallback.",
        specimen("cs-ok/portal-key.webp", "Scan the QR code or enter the 6-digit key", p2, tone="dark", fit=380), p2, flip=True))
    p3 = [(30, 3, "One warning, at the top, that matters: save your recovery phrase."), (47, 82, "One main action: Mint your digital imprint.")]
    D.append(decision(3, "Passkeys, and one honest warning.",
        "Seed phrases lose people at step one. Passkeys don't, but losing your identity still means losing the imprint.",
        "Sign-in uses Internet Identity with a passkey, so there's no wallet app to install. The flow stops once to say what's at stake: save your recovery phrase on the card. Then there's one button.",
        "Error prevention. Say the risk once, plainly.",
        specimen("cs-ok/mint-state.webp", "Mint your digital imprint", p3, tone="dark"), p3, wide=True))
    p4 = [(50, 50, "The album art, in motion, on a disc."), (50, 97, "A plain scrubber with time played and time left."), (89, 4, "One way out.")]
    D.append(decision(4, "It still plays like a record.",
        "After all that, the reward has to feel like the thing you bought.",
        "The player is a disc: the album art in motion, a pause button and a scrubber, nothing else. The physical record and the digital one look like the same object.",
        "Consistency between the physical and the digital. Minimal controls.",
        specimen("cs-ok/player.webp", "The Osai Kekkudho player", p4, tone="dark", fit=420), p4, flip=True))
    p5 = [(49, 18, "Token ID and token type."), (69, 48, "Imprint type: soulbound token, so it can't be sold on."), (78, 70, "Credits, as on a sleeve.")]
    D.append(decision(5, "Proof you can read.",
        "Owning a licence means little if you can't see it.",
        "The record's page reads like a sleeve's back cover: the token ID, the token type, the imprint type and the full credits, with Play right under the art.",
        "Transparency builds trust. Speak the user's language.",
        specimen("cs-ok/credits.webp", "Record details and credits", p5, tone="dark"), p5, wide=True))
    S.append(decisions(slug, "Make it feel like scanning a ticket.", "Five decisions, shown on the real card and the real site.", D))
    S.append(process(slug, "Mapped, printed, explained, checked.", "The flow came first, the card took eleven rounds, and the walkthrough went out with the record.", [
        ("Two roads to one website.", "People arrive from social media or from friends and family. Online buyers go to osaikekkudho.com; vinyl buyers scan the card's QR code and land on the portal.",
         f'<div class="rv">{specimen("cs-ok/flow.webp", "User flow", (), tone="dark")}</div>'),
        ("Eleven rounds of the card.", "From a dense one-sided sheet to a fold-out with the steps on one side and the identity and recovery phrase on the other.",
         evo([(f"cs-ok/letter-{i}.webp", f"Round {i}", "") for i in (2, 4, 6, 8, 10, 11)], 6)),
        ("The walkthrough.", "A ten-slide walkthrough for social media, written for someone who has never minted anything: one action per slide, in the words on the button.",
         evo([("cs-ok/mint-1.webp", "Slide 1", "The title"), ("cs-ok/mint-3.webp", "Slide 3", "Connect wallet"), ("cs-ok/mint-5.webp", "Slide 5", "Save your identity number"),
              ("cs-ok/mint-8.webp", "Slide 8", "Minted"), ("cs-ok/mint-9.webp", "Slide 9", "Identity settings"), ("cs-ok/mint-10.webp", "Slide 10", "The recovery phrase")], 6, "dark")),
        ("Design against build.", "Pages in the file put the design beside the built site, dated 7 and 16 May 2025, so every difference could be caught and fixed.",
         pair(("cs-ok/bug-design.webp", "Designed"), ("cs-ok/bug-output.webp", "The built page, as checked"), "dark"))]))
    S.append(outcome(slug, "Edition 1 found its owners.",
        "By 25 September 2025, Edition 1 had sold 273 copies online and 167 at listening sessions. The sessions began on 12 July 2025 in Chennai, then Bengaluru and Auroville, with more in Chennai through April 2026.",
        nums=[("273", "copies online"), ("167", "at listening sessions"), ("12 Jul 2025", "first session, Chennai")],
        extra='<div style="height:40px"></div>' + evo([("ok/album-art.webp", "Album art", ""), ("ok/art-1.webp", "Campaign art", ""), ("ok/sessions.webp", "Listening sessions", "")], 3, "dark")))
    return S


# ───────────────────────── BEACON ─────────────────────────

def beacon(slug):
    S = []
    S.append(overview(slug,
        "Beacon helps people in the US form a company online. They had a website template to start from. My job was to make it their own, map the whole site, and design the formation module: the forms people fill in after they buy.",
        "The legal steps of forming a company, asked one at a time in plain words, with the cost always in view.",
        [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "May – June 2025, 2–3 weeks"), ("Scope", "Website UI · information architecture · formation module"),
         ("Delivered", "Figma file for every page, a PDF of design decisions, handoff notes")]))
    S.append(problem(slug, "Legal vocabulary, at the moment of paying.",
        ["Forming a company asks for things most founders have never heard of: a designator, a registered agent, an address on record with the state. And it asks for them right around payment.",
         "The first version of the checkout put company details, billing, address and card into four steps on one card, with a long list of offers beside it."],
        "ask for each legal choice one at a time, explain it where it's asked, and keep the cost in view the whole way?"))
    S.append(people(slug, "People starting a business.", [
        ("First-time founder", "Forming an LLC, C Corp or S Corp online.", "To understand each choice without leaving the form."),
        ("Busy owner", "Knows what they want.", "To pick a package, add what they need and finish quickly.")]))
    D = []
    p1 = [(40, 10, "Entity type first."), (88, 10, "Then the state."), (50, 27, "The company name."), (96, 45, "The designator: CORP., INC., LTD. and the rest.")]
    D.append(decision(1, "The name and its ending, together.",
        "A company name needs a legal ending, and founders don't know which ones their state accepts.",
        "The name field has a designator dropdown right beside it, listing the legal endings to pick from. Entity type and state sit just above.",
        "Constraints prevent errors. Ask in the order people think.",
        specimen("cs-bc/designator.webp", "Company name with designator", p1), p1, wide=True))
    p2 = [(16, 28.5, "What to know: three short facts."), (55, 61, "Then the choice."), (17, 78, "The business purpose, with an example to start from.")]
    D.append(decision(2, "Explain it where it's asked.",
        "“Registered agent” stops people. Sending them to a help page mid-checkout loses them.",
        "The step says what it is in one line, lists what to know in three ticks, then asks you to choose. No help page, no new tab.",
        "Help and documentation in context. Plain language.",
        specimen("cs-bc/agent.webp", "Appoint your state-required Registered Agent", p2), p2, flip=True, wide=True))
    p3 = [(30, 20, "Three options: the agent's address, your mailing address, or a new one."), (75, 8, "The order summary stays beside every step.")]
    D.append(decision(3, "Reuse what they already gave.",
        "Founders had already entered an address. Asking them to type it again invites mistakes.",
        "The address on record is a choice of three, two of them already filled in. The order summary sits beside every step with the running total.",
        "Recognition rather than recall. Visibility of system status.",
        specimen("cs-bc/address-record.webp", "Address You Want On Record With The State", p3), p3, wide=True))
    p4 = [(72, 14, "Each offer has one Add button."), (83, 63, "The total updates beside it.")]
    D.append(decision(4, "Packages compared, extras one tap each.",
        "People hesitate when they can't see what the price includes.",
        "Packages sit side by side with ticks for what each one covers. Add-ons come as a short list with one Add each, and the summary on the right updates as you go.",
        "Comparison over memory. Keep cost visible.",
        specimen("cs-bc/packages.webp", "Package comparison", (), fit=380, cap="What each package covers") + specimen("cs-bc/addons.webp", "Additional offers for your business", p4, fit=520, cap="Add-ons and the running total"), p4, flip=True))
    S.append(decisions(slug, "One legal question at a time.", "Four decisions from the formation module, shown on the elements.", D))
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    t = '<div class="smap rv">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"
    S.append(process(slug, "Map, palette, then the forms.", "Four phases in 2–3 weeks: adapt and prototype, interactions, the formation module, then up to three review rounds and handoff.", [
        ("The checkout, before and after.", "Version 1 put four steps on one card, with offers to scroll beside it. Version 2 asks one thing per step and keeps the summary beside it.",
         pair(("cs-bc/v1-checkout.webp", "V1: four steps on one card"), ("cs-bc/address-record.webp", "V2: one question per step"))),
        ("Every page, mapped first.", "Thirty-plus pages in four menu sections. Guides are grouped by where the founder is: planning, growing or running the business.", t),
        ("A palette of their own.", "The hero tried in five colours before settling, with entity type, state and Start My Business right in it, so the first action is the real one.",
         evo([(f"cs-bc/hero-{i}.webp", f"Option {i+1}", "") for i in range(5)], 5))]))
    S.append(outcome(slug, "Handed over, page by page.", "Beacon got a Figma file for every page, a PDF explaining the design decisions, and handoff notes for development."))
    return S


# ───────────────────────── SHOW CALLER ─────────────────────────

def show_caller(slug):
    S = []
    S.append(overview(slug,
        "When a concert is filmed, a spotter sits beside the camera director and calls shots from the music: a fill, a solo, a vocal entry. I designed and built Show Caller for the friends running our camera desk at Pradeep Kumar's shows.",
        "A cue screen read in one glance, in the dark, driven by one key. It runs on one laptop with no network, so nothing can drop mid-show.",
        [("Role", "Product design · front-end"), ("For", "Pradeep Kumar Live broadcasts"), ("When", "Sep – Oct 2026"), ("Stack", "React · TypeScript · Vite · Tailwind · Zustand"),
         ("Runs on", "One laptop, offline"), ("Used at", "The Ireland show: 38 songs, 285 cues")]))
    S.append(problem(slug, "About a second to read, while listening.",
        ["The spotter listens to the band and watches the director. They glance at the screen for maybe a second, and in that second they need three things: what's happening now, what's next, and who to frame.",
         "Songs don't always go to plan. Bands loop a section, a player steps out, and a wrong keypress means a missed shot that nobody gets back."],
        "make the next call readable in one glance and impossible to fire by accident?"))
    S.append(people(slug, "Three people, one screen.", [
        ("Spotter", "During the show, eyes mostly off the screen.", "Now, next and who, at a glance. One key to move on."),
        ("Camera director", "Beside the spotter.", "The call early, with the right player named."),
        ("Show writer", "Before the show and between songs.", "To write hundreds of cues quickly and fix them without breaking the run.")]))
    D = []
    p1 = [(2, 40, "Now: the cue number and section, at display size."), (48, 85, "Who to frame, as tags."), (59, 14, "Elapsed against the cue's target time."),
          (85, 18, "On deck: the next cue, beside it."), (81.5, 52, "GO. Space does the same.")]
    D.append(decision(1, "Now, next, who.",
        "Everything on screen competes for that one second.",
        "The top third shows only the current cue, the sound to listen for and the players to frame, with the next cue beside it. Everything else on screen is reference and sized like it.",
        "Visual hierarchy by time. Glanceability.",
        specimen("cs-sc/live-head.webp", "Caller view, live", p1, tone="dark"), p1, wide=True))
    p2 = [(58.5, 86, "Band is looping: hold your shot until the cue."), (98.5, 76, "Vamping: press V to release.")]
    D.append(decision(2, "Hold is a state, not a note.",
        "When the band loops a section, the spotter has to tell the director to hold, and remember to let go.",
        "One key turns the cue yellow and puts the instruction across the screen. It clears itself when the cue moves on, so a stale hold can't exist.",
        "Visibility of system status. Make modes obvious.",
        specimen("cs-sc/vamp-head.webp", "Vamp / hold state", p2, tone="dark"), p2, wide=True))
    p3 = [(40, 31, "The called player lights up."), (56, 20, "The next cue's player gets a dashed outline."), (8, 5, "The stage at real scale, in metres.")]
    D.append(decision(3, "Point at the person.",
        "Names are slow to read. The director thinks in positions on the stage.",
        "The stage plot lights the players the current cue calls and outlines the ones the next cue will call. The plot can pop out to a second screen the director can see.",
        "Spatial mapping. Show, don't make people translate.",
        specimen("cs-sc/plot.webp", "Stage plot with called and on-deck players", p3, tone="dark", fit=520), p3, flip=True))
    D.append(decision(4, "One wrong keypress is a missed shot.",
        "Live input under pressure is where tools fail.",
        "Space is GO, and it can't fire twice. Keys stand down while you're typing in a cell. L locks the show so nothing can be edited mid-set. Close the laptop and the playhead, timers and hold come back.",
        "Error prevention. Make the safe thing the default.",
        specimen("cs-sc/locked-bar.webp", "Show mode, editing locked", (), tone="dark", fit=840, cap="L locks editing; the transport still works")
        + specimen("cs-sc/shortcuts.webp", "Keyboard shortcuts", (), tone="dark", fit=300, cap="? shows every shortcut, drawn from the keymap itself"), wide=True))
    D.append(decision(5, "Start where the show starts.",
        "A blank screen before the first cue gives no hint of what to press.",
        "Standby says exactly what to do: press Space to take the first cue, ? for shortcuts. The first cue already waits on deck.",
        "Help users get started. Recognition rather than recall.",
        specimen("cs-sc/standby-head.webp", "Standby", (), tone="dark"), wide=True))
    S.append(decisions(slug, "Read it in a second, drive it with one key.", "Five decisions, captured from the running app with its demo show.", D))
    S.append(process(slug, "A cue list you can shape.", "The cue list is data, not code, so a show writer can shape it for any production.", [
        ("Your own columns.", "Section, ear trigger and targets are built in because the transport reads them. Everything else, like camera, shot, lighting and hold, is a column you can add, rename, reorder or hide.",
         f'<div class="rv">{specimen("cs-sc/rows.webp", "The cue list with song headers and director notes", (), tone="dark")}</div>'),
        ("One operator, by design.", "With no network there's no sync between devices. That's deliberate, for reliability; two spotters would need two show files.", "")]))
    S.append(outcome(slug, "The Ireland show ran on it.", "We built and ran the Ireland show in Show Caller: 38 songs, 285 cues, 8 players and 7 configurable columns.",
        nums=[("285", "cues"), ("38", "songs"), ("7", "configurable columns"), ("0", "network needed")]))
    return S


# ───────────────────────── OUTREACH ─────────────────────────

def outreach(slug):
    S = []
    S.append(overview(slug,
        "When a flood hits, help usually exists. Volunteers, NGOs and doctors are ready, but the people who need them can't find them. OutReach is my app concept that connects the two.",
        "One app for both sides of a disaster: people who need help and people who want to give it, with emergency actions two taps from home.",
        [("Type", "UX study · mobile app concept"), ("My part", "Research · structure · wireframes · UI"), ("For", "Anyone aged 16–65 who needs help or wants to give it"),
         ("Started from", "The Chennai floods and the Turkey–Syria earthquake appeal")]))
    S.append(problem(slug, "Help exists. Finding it is the hard part.",
        ["In a disaster, risk information spreads slowly, and many people don't know what a disaster can do to them until it happens.",
         "Government relief plans exist, but local people could add a faster channel if someone helped organise them. Apps like 112 India, Shakthi and the Red Cross tools each serve one group well."],
        "connect people in a disaster with the people who can help, in one place, even on a weak signal?"))
    S.append(people(slug, "Two kinds of people, one app.", [
        ("People who need help", "During an emergency.", "Report it, find relief nearby and get clear instructions."),
        ("People who want to help", "When something happens near them.", "Volunteer, donate to a live campaign or join a relief drive."),
        ("Everyone", "On a bad signal.", "Emergency numbers and guides that work with weak or no mobile data.")],
        "Target group from my research board: people aged 16–65."))
    D = []
    p1 = [(20, 20, "Home."), (48, 20, "News."), (70, 20, "Volunteer and donate."), (92, 20, "The menu: profile, settings, S-O-S.")]
    D.append(decision(1, "Three doors from home.",
        "In an emergency nobody browses. The way in has to be obvious.",
        "A dock of four round buttons holds the whole app: home, news, volunteer and donate, and the menu. Every emergency action is two taps from home.",
        "Information architecture. Fitts's law: big, close targets.",
        specimen("cs-or/dock.webp", "The OutReach dock", p1, tone="dark", fit=420), p1))
    D.append(decision(2, "Numbers you can tap without data.",
        "When the network drops, the app still has to be useful.",
        "Emergency numbers for ambulance, traffic police and emergency sit on the home screen, each one tap to call. They work without mobile data.",
        "Design for the worst conditions. Error tolerance.",
        specimen("cs-or/numbers.webp", "Emergency numbers", (), tone="dark", fit=460), flip=True))
    p3 = [(90, 27, "A live relief drive near you, with its date."), (70, 58, "One button: Volunteer."), (83, 80, "Donation campaigns, each with Donate.")]
    p3b = [(60, 47, "Relief points on a map."), (49, 88, "Volunteer or Donate, right on the card.")]
    D.append(decision(3, "Turn wanting to help into a place and a time.",
        "People want to help, but “help” is vague until it has a place, a time and one action.",
        "Live support shows relief drives near you as cards with one button. The map shows where they are, with Volunteer and Donate on the card.",
        "Reduce the gap between intention and action. One primary action per card.",
        specimen("cs-or/live.webp", "Volunteer: live support and donation campaigns", p3, tone="dark", fit=320) + specimen("cs-or/map.webp", "Relief points on a map", p3b, tone="dark", fit=260, cap="Relief points nearby", start=len(p3)), p3 + p3b))
    S.append(decisions(slug, "Every emergency action is two taps from home.", "Three decisions, shown on the elements from my app renders.", D))
    S.append(process(slug, "Research, structure, then screens.", "The research board shaped the structure, and the structure shaped the screens.", [
        ("What I set out to do.", "Core functions: news and updates about a disaster, tips to get through it, a way to report and seek help through NGOs. "
         "Design goals: get people through the disaster safely, be accessible anytime, work without cellular data, and keep information clear.", ""),
        ("Site map.", "Home branches into News, Seek Help and Volunteer / Donate.", f'<div class="rv">{specimen("or/sitemap.webp", "OutReach site map", (), tone="dark")}</div>'),
        ("Wireframes.", "Request, support and service screens, then news, articles, donate and maps.", f'<div class="rv">{specimen("or/wireframes.webp", "OutReach wireframes", (), tone="dark")}</div>')]))
    S.append(outcome(slug, "A concept, end to end.", "OutReach is a study: research, structure, wireframes and UI for a disaster-response app."))
    return S
