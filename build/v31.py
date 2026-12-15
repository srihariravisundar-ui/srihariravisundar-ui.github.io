"""v31 work pages. Every product and project has its own presentation, built from a few shared parts:
selectors (steps, tabs, system maps), a pan-and-zoom viewer for big maps, a scroll-through page viewer,
and page-specific pieces (vinyl, folding card, IA re-sort, key demo, sprite instrument, funnel).
Pictures are real: rendered from the local .fig files, the print files or captured from the running product."""

import os
from art import wsize

IMG = "assets/img/"


def im(src, alt="", cls="", lazy=True):
    try:
        w, h = wsize(src)
        wh = f' width="{w}" height="{h}"'
    except Exception:
        wh = ""
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{IMG}{src}" alt="{alt}"{wh}{c}{" loading=lazy" if lazy else ""} decoding="async">'


def el(src, alt=""):
    """A component rendered on its own from Figma at 2x: shown at its real size, never stretched."""
    try:
        w, h = wsize(src)
    except Exception:
        w, h = 1200, 600
    return f'<img class="el" src="{IMG}{src}" alt="{alt}" width="{w}" height="{h}" style="width:{w // 2}px" loading=lazy decoding="async">'


def sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="vs {cls}" id="{slug}-{sid}" data-sec="{label}">{html}</section>')


def head(kicker, title, text="", cls=""):
    t = f'<p class="vt">{text}</p>' if text else ""
    return f'<div class="vh rv {cls}"><span class="lbl">{kicker}</span><h3>{title}</h3>{t}</div>'


def facts(rows):
    return '<dl class="vf rv">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def lede(text, rows, extra=""):
    return f'<div class="w vlede"><p class="say rv">{text}</p>{facts(rows)}</div>{extra}'


def steps(items, cls="", tone="lt", label="Steps", auto=0):
    """items: (title, line, picture src or html, alt). A list of steps beside one stage that shows the chosen step.
    Click, arrow keys, or let it play (auto = ms)."""
    li, st = "", ""
    for i, (t, line, pic, alt) in enumerate(items):
        li += (f'<li><button type="button" data-k="{i}"{" aria-current=true" if i == 0 else ""}><i>{i + 1:02d}</i>'
               f'<b>{t}</b><span>{line}</span><em class="bar"></em></button></li>')
        p = pic if pic.startswith("<") else im(pic, alt or t, lazy=i > 0)
        st += f'<figure class="st-p{" on" if i == 0 else ""}" data-p="{i}">{p}</figure>'
    return (f'<div class="vsel vsteps {cls} rv" data-sel data-auto="{auto}" aria-label="{label}" tabindex="0">'
            f'<ol class="vsel-l">{li}</ol><div class="vsel-s t-{tone}">{st}'
            f'<div class="vsel-n"><button type="button" data-prev aria-label="Previous step">←</button><span data-count>01 / {len(items):02d}</span><button type="button" data-next aria-label="Next step">→</button></div></div></div>')


def tabs(items, cls="", label="Tabs"):
    """items: (tab label, html). Tabs above, one panel visible."""
    tb = "".join(f'<button type="button" data-k="{i}" role="tab"{" aria-current=true" if i == 0 else ""}>{t}</button>' for i, (t, _) in enumerate(items))
    pn = "".join(f'<div class="tab-p{" on" if i == 0 else ""}" data-p="{i}" role="tabpanel">{h}</div>' for i, (_, h) in enumerate(items))
    return f'<div class="vsel vtabs {cls} rv" data-sel aria-label="{label}"><div class="vtabs-b" role="tablist">{tb}</div>{pn}</div>'


def pan(src, alt, cap="", h="70vh"):
    """A big map you can drag and zoom."""
    return (f'<figure class="vpan rv" data-pan style="--h:{h}"><div class="vpan-v">{im(src, alt)}</div>'
            f'<div class="vpan-c"><button type="button" data-z="-1" aria-label="Zoom out">−</button><button type="button" data-z="0" aria-label="Fit">Fit</button>'
            f'<button type="button" data-z="1" aria-label="Zoom in">+</button></div><figcaption>{cap}<span>Drag to move · scroll or +/− to zoom</span></figcaption></figure>')


def scrollshot(src, alt, notes, cls=""):
    """A long page that scrolls inside a frame as you scroll the section; notes light up at their place on the page.
    notes: (fraction 0..1 down the page, title, line)"""
    n = "".join(f'<li data-at="{a}"><b>{t}</b><span>{l}</span></li>' for a, t, l in notes)
    return (f'<div class="vss {cls}" data-ss><div class="vss-st"><div class="vss-f"><div class="vss-im">{im(src, alt)}</div><span class="vss-m"></span></div>'
            f'<ol class="vss-n">{n}</ol></div></div>')


def gallery(items, cls=""):
    """A sideways strip, drag or scroll. items: (src, caption)"""
    g = "".join(f'<figure class="vg-i">{im(s, c)}<figcaption>{c}</figcaption></figure>' for s, c in items)
    return f'<div class="vg {cls} rv" data-drag>{g}</div>'


def grid(items, cols=3, cls="", tone=""):
    g = "".join(f'<figure>{im(s, c)}<figcaption>{c}</figcaption></figure>' for s, c in items)
    return f'<div class="vgrid {cls} rv" style="--c:{cols}">{g}</div>'


def quote(text):
    return f'<p class="vq rv">{text}</p>'


def principles(rows, cls=""):
    return f'<div class="vpr {cls}">' + "".join(f'<div class="rv"><span>{a}</span><b>{b}</b><p>{c}</p></div>' for a, b, c in rows) + "</div>"


def outcome(title, text, rows=()):
    r = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rows)
    return f'<div class="w voc">{head("Outcome", title, text)}<ul class="voc-l rv">{r}</ul></div>'


# ═════════════════════════════════ PAYDAY ═════════════════════════════════

def payday(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "PayDay processes and runs payroll for companies of any size. It connects to the HR system a company already uses, or runs on its own, and carries payroll from employee records to money in the bank. "
        "<em>I led its design at 4iApps as senior UI/UX designer, with a small team: the research, the journeys, the interface and the system underneath.</em>",
        [("Role", "Senior UI/UX designer · design lead"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"), ("Platform", "Web app"), ("Status", "Live with B2B clients")],
        principles([("01", "Connect, don't replace", "Data arrives from the client's HR system. PayDay adds payroll on top of it."),
                    ("02", "One order, every month", "Payroll is a sequence with sign-offs, so the product is built around that sequence."),
                    ("03", "Help where the work is", "Guidance sits beside the action: in empty states, errors and status, not in a manual.")], "w"))))

    # how it fits: system map
    nodes = [
        ("in", "Your HR system", [("hr", "Employee records", "Employees, grades, jobs, locations and business units already live here.", "v31/pd/employees.webp")]),
        ("setup", "Set up once", [("emp", "Employees", "Imported from the HR system, or added in PayDay. Every record is dated.", "v31/pd/employees.webp"),
                                  ("def", "Payroll definitions", "Pay frequency, period and legislation per payroll.", "v31/pd/pdef.webp"),
                                  ("access", "Roles &amp; access", "Each role sees only the menus it needs, at the level it needs.", "v31/pd/menu-access.webp")]),
        ("run", "Run every month", [("flows", "Flows &amp; processes", "Where every run starts: the flows and processes a company has set up.", "v31/pd/flows.webp"),
                                    ("auth", "Results", "Calculated pay, checked before anyone authorises it.", "v31/pd/results-processed.webp"),
                                    ("paid", "Payments", "The authorised run, split by how the money leaves.", "v31/pd/paid.webp")]),
        ("out", "Out to the bank", [("bank", "Bank transfer", "Per bank: account, branch, currency, employees and amount.", "v31/pd/results-bank.webp"),
                                    ("cheque", "Cheque", "Cheque numbers, void and reissue.", "v31/pd/cheque.webp"),
                                    ("cash", "Cash", "Cash pay-outs, tracked like the rest.", "v31/pd/cash.webp"),
                                    ("cost", "Costing", "Where the payroll cost is booked.", "v31/pd/costing.webp")]),
    ]
    cols, pics, k = "", "", 0
    for cid, ct, items in nodes:
        b = ""
        for nid, nt, line, pic in items:
            b += f'<button type="button" data-k="{k}"{" aria-current=true" if k == 1 else ""}><b>{nt}</b><span>{line}</span></button>'
            pics += f'<figure class="st-p{" on" if k == 1 else ""}" data-p="{k}">{im(pic, nt)}<figcaption>{nt}</figcaption></figure>'
            k += 1
        cols += f'<div class="sm-c sm-{cid}"><p class="k">{ct}</p>{b}</div>'
    S.append(sec(slug, "system", "How it fits",
        '<div class="w">' + head("How it fits", "It plugs into what a company already runs.",
            "PayDay sits between a company's HR system and its bank. Choose any part to see the real screen behind it.") +
        f'<div class="vsel smap2 rv" data-sel tabindex="0" aria-label="PayDay system map"><div class="sm-cols">{cols}<i class="sm-flow" aria-hidden="true"></i></div><div class="vsel-s t-lt">{pics}</div></div></div>'))

    # people
    P = [("Super admin", "Sets PayDay up for the company and decides who can do what.",
          "Full control of the system, user accounts and settings.", "Roles are built from menus, and each menu entry gets its own level: full access, create, edit, delete or read only. One person can hold more than one role, each with its own effective dates and a security PIN.", "v31/pd/menu-access.webp"),
         ("Payroll admin", "Keeps employee records current and runs payroll every month.",
          "Employee records, payroll processing, compliance.", "Import beside Add New in every setup module, one list layout for checking what arrived, and a monthly run that only moves forward when a step is done.", "v31/pd/employees.webp"),
         ("Finance manager", "Checks the money before it leaves, and authorises it.",
          "Financial transactions and payroll accuracy.", "Results open on the totals and the split by bank transfer, cheque and cash. Rollback sits right beside Request Authorization.", "v31/pd/paid.webp"),
         ("Analyst", "Reads payroll data and turns it into reports.",
          "Payroll data, reports and insights, read only.", "Tables that keep their tools in one place: columns, filters, density and export, with search across codes and names.", "v31/pd/results-bank.webp")]
    tb = []
    for n, goal, access, design, pic in P:
        tb.append((n, f'<div class="pp"><div class="pp-t"><p class="pp-g">{goal}</p><dl><div><dt>Can reach</dt><dd>{access}</dd></div><div><dt>How the design serves them</dt><dd>{design}</dd></div></dl></div>'
                      f'<figure class="pp-i t-lt">{im(pic, n)}</figure></div>'))
    S.append(sec(slug, "people", "People",
        '<div class="w">' + head("Who uses it", "Four roles, one product.",
            "We started from how payroll teams actually split the work. Each role became a persona with its own goal, its own access and its own way into the product.") +
        tabs(tb, "pp-tabs", "Roles") +
        '<div class="rs rv"><p class="k">Research</p><p>Before drawing a screen we studied the Darwinbox app and mapped its whole menu, reviewed 4iApps\' own Oracle-based payroll systems and other competitors, and mapped every workflow and task flow in FigJam. '
        'What stood out: payroll people think in a sequence with sign-offs, and they spend most of their time checking, not typing.</p></div></div>'))

    # setup
    S.append(sec(slug, "setup", "Setting up",
        '<div class="w">' + head("Setting up", "From an empty account to the first run.",
            "Setup happens once per client, so it has to be predictable. Every setup module shares one pattern: a list with Import and Add New, the same form for add, edit and view, and dates on every record.") +
        steps([("Pick the country", "Each legislation brings its own payroll rules. The country sits in the header, always visible.", "v31/pd/flows.webp", "Flows and processes, with the country selector"),
               ("Bring people in", "Import from the HR system, or add who's missing. Totals show what arrived.", "v31/pd/employees.webp", "Employees list with Import and Add New"),
               ("Add an employee", "One long form, grouped into personal details and the employment relationship.", "v31/pd/emp-add.webp", "Add a new employee"),
               ("Define the payroll", "Payroll definitions: frequency, period, legislation and status.", "v31/pd/pdef.webp", "Payroll definitions"),
               ("Give access", "Menus and access levels per role, approved before anyone signs in.", "v31/pd/menu-access.webp", "Menu access for a role")], tone="lt", label="Setting up PayDay", auto=6000) + "</div>"))

    # guidance
    G = [("v31/pd/e-empty.webp", "Empty states say what to do next", "A new account never opens on a blank table. The Results card names the first thing to add: a flow or a process."),
         ("v31/pd/e-error.webp", "Errors stop the mistake, then point the way", "A payroll that is in use can't be deleted. Instead of a code, the dialog says why, and Take me there opens the place it's used."),
         ("v31/pd/e-title.webp", "The run's state is always in words", "Every run carries its status, the process path under its name, and when and by whom it was processed. Rollback sits beside Refresh, never hidden in a menu."),
         ("v31/pd/e-import.webp", "Import sits beside Add New", "Every setup module opens with the same two actions, and says when the data was last updated and by whom, so a payroll admin trusts what they see."),
         ("v31/pd/e-generate.webp", "Counts before clicks", "Flows, Processes and Reports show how many exist before you open them, with search and sort in the same card.")]
    S.append(sec(slug, "guidance", "Guidance",
        '<div class="w">' + head("User guidance", "The interface explains itself.",
            "Payroll is unforgiving, and the people running it are accountants, not software experts. So the help lives inside the components themselves, at the moment it's needed.") +
        '<div class="spec">' + "".join(f'<figure class="spec-i rv"><div class="spec-p t-lt">{el(s, t)}</div><figcaption><b>{t}</b><span>{l}</span></figcaption></figure>' for s, t, l in G) + "</div></div>"))

    # the monthly run
    S.append(sec(slug, "run", "The run",
        '<div class="w">' + head("The monthly run", "A run that can't go out of order.",
            "Retro pay, the pay run, checking results, authorising and paying out happen in one fixed order. The design makes that order the path, so a step can't be skipped and the money is seen before it moves.") +
        steps([("Start from a flow", "Flows and processes are set up once. Each month starts here.", "v31/pd/flows.webp", ""),
               ("Choose the run", "The payroll, the period and the people in it.", "v31/pd/payments.webp", ""),
               ("Results, awaiting sign-off", "Nothing moves until the results are authorised.", "v31/pd/results-auth.webp", ""),
               ("Results, processed", "Totals, and the split by how money leaves.", "v31/pd/results-processed.webp", ""),
               ("Authorised", "Pay out by bank, cheque or cash, bank by bank.", "v31/pd/paid.webp", ""),
               ("Disburse", "Each bank's file: account, branch, currency and amount.", "v31/pd/results-bank.webp", ""),
               ("Cheques", "Cheque numbers, void and reissue, in one table.", "v31/pd/cheque.webp", "")], tone="lt", label="The monthly run") + "</div>"))

    # accessibility & system
    E = [("v31/pd/echo-vision.webp", "Vision: Efficient, Consistent, Harmony, Optimize"), ("v31/pd/echo-principles-1.webp", "Design principles, 1–5"),
         ("v31/pd/echo-a11y-1.webp", "Accessibility guidelines"), ("v31/pd/echo-a11y-2.webp", "Accessibility guidelines, continued"),
         ("v31/pd/echo-microcopy.webp", "Microcopy guidelines"), ("v31/pd/echo-i18n.webp", "Internationalisation"),
         ("v31/pd/echo-color.webp", "Colour"), ("v31/pd/echo-type-1.webp", "Typography")]
    S.append(sec(slug, "access", "Accessibility",
        '<div class="w">' + head("Accessible by design", "Rules first, then screens.",
            "Alongside PayDay I wrote Echo, the design system for 4iApps' products. Its accessibility rules are the ones PayDay's screens follow.") +
        principles([("4.5 : 1", "Contrast", "Normal text at 4.5:1 and large text at 3:1, to WCAG 2.1 AA."),
                    ("Words + colour", "Never colour alone", "Status chips always carry a word. Colour adds speed, never meaning on its own."),
                    ("Tab, focus, ⌘K", "Keyboard first", "Every control reachable by keyboard, with a visible focus state."),
                    ("200%", "Text that scales", "Relative units, so layouts hold at 200% zoom."),
                    ("Labels", "Forms that explain", "Every field labelled, related fields grouped, helper text under the field."),
                    ("Many countries", "Ready for other languages", "Currency, dates and legislation per country, and copy written to translate.")], "a11y") +
        gallery(E, "echo") + "</div>"))

    S.append(sec(slug, "components", "Components",
        '<div class="w">' + head("Built from components", "A kit, extended for payroll.",
            "PayDay is built on Minimal UI, a paid MUI kit, chosen because it was easy to customise and let us reuse templates. Payroll needed pieces no kit has, so we drew our own on top of it.") +
        '<div class="cmp3 rv"><figure><div class="t-lt">' + el("v31/pd/e-payrun.webp", "Pay Run card") + '</div><figcaption><b>Pay Run card</b>Which payrolls are in the run, the legislation, the consolidation group, the head count and every period it covers.</figcaption></figure>'
        '<figure><div class="t-lt">' + el("v31/pd/e-payout.webp", "Pay Out card") + '</div><figcaption><b>Pay Out card</b>The total leaving the company, then how it leaves: bank transfer, direct deposit, cash and cheque, with counts.</figcaption></figure>'
        '<figure class="cw"><div class="t-lt">' + el("v31/pd/e-table.webp", "Organisation payment details table") + '</div><figcaption><b>Data table</b>Search, columns, filters, density and export in one bar, the same on every list. Each payment method opens its employees.</figcaption></figure></div></div>'))

    # brand gallery
    S.append(sec(slug, "brand", "Brand",
        '<div class="w">' + head("Name and launch", "PayDay, named and drawn.",
            "I named the product and drew its logo. For the launch I designed the sales brochure and the material the team used every day.") +
        gallery([("pd/brochure-1.webp", "Brochure, cover"), ("pd/brochure-2.webp", "What PayDay does"), ("pd/brochure-3.webp", "Modules"), ("pd/brochure-4.webp", "Back cover"),
                 ("v31/pd/g-teams.webp", "Background for video calls"), ("v31/pd/g-ai.webp", "Launch post"), ("v31/pd/g-over.webp", "Launch post")], "brand") + "</div>"))

    S.append(sec(slug, "outcome", "Outcome", outcome("Live, and the base for a suite.",
        'PayDay runs payroll for B2B clients today. It has since grown into a larger HR suite at <a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>; this page covers my work up to May 2025.',
        [("For payroll admins", "Setup is import and check, and the monthly run can't happen out of order."),
         ("For finance", "The money is visible, split and reversible before it's authorised."),
         ("For the company", "One payroll product that plugs into any HR system or runs on its own.")])))
    return S


# ═════════════════════════════════ HANDDY ═════════════════════════════════

HD_PAGES = [  # (category, [pages]) — the new architecture
    ("Insights", ["Me", "Team"]),
    ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
    ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
    ("Productivity", ["By applications", "By websites", "By categories"]),
    ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
    ("Classification", ["Apps &amp; websites", "Categories", "Default rules"]),
    ("Leave", ["Policies", "Requests"]),
    ("Settings", ["Company", "Business units", "Departments", "Users &amp; roles"]),
]
HD_ROLES = {"Employee": ["Insights", "Time &amp; attendance", "Leave"],
            "Manager": ["Insights", "Time &amp; attendance", "Monitoring", "Productivity", "Manage", "Leave"],
            "Admin": ["Insights", "Time &amp; attendance", "Monitoring", "Productivity", "Manage", "Classification", "Leave", "Settings"]}


def handdy(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "Handdy is an employee monitoring system. It records time, attendance, applications, websites and activity, and it runs on its own or alongside the systems a company already uses. "
        "<em>As a freelance designer I rebuilt its architecture and its interface: which pages exist, where they live, who reaches them first, and the visual system they share.</em>",
        [("Role", "UI/UX designer · freelance"), ("Client", "Handdy"), ("When", "2024"), ("Scope", "Information architecture · UI · design system"), ("Status", "Live")])))

    chips = ""
    for ci, (cat, pages) in enumerate(HD_PAGES):
        for p in pages:
            chips += f'<span class="ia-c" data-cat="{ci}">{p}</span>'
    heads = "".join(f'<div class="ia-h" data-cat="{i}"><b>{c}</b><i>{len(p)}</i></div>' for i, (c, p) in enumerate(HD_PAGES))
    S.append(sec(slug, "ia", "Architecture",
        '<div class="w">' + head("Restructuring", "Every page, sorted by the question it answers.",
            "The old app had grown one page at a time, and every person hunted for their answer. I listed every page, grouped them by the question each one answers, and gave each group one place in the sidebar. Inside a group, pages became tabs with one shared filter bar.") +
        f'<div class="ia rv" data-ia><div class="ia-top"><button type="button" class="btn" data-ia-go>Sort into categories</button><span class="k" data-ia-k>Before · {sum(len(p) for _, p in HD_PAGES)} pages, no order</span></div>'
        f'<div class="ia-b"><div class="ia-heads">{heads}</div><div class="ia-chips">{chips}</div></div></div></div>'))

    rt = []
    pics = {"Employee": ("v31/hd/insights-me.webp", "Insights, on Me"), "Manager": ("v31/hd/who.webp", "Who is working today"), "Admin": ("v31/hd/settings-company.webp", "Global settings")}
    for r, cats in HD_ROLES.items():
        lst = "".join(f'<li class="{"on" if c in cats else ""}">{c}</li>' for c, _ in HD_PAGES)
        s, a = pics[r]
        line = {"Employee": "Their own day and week, their timesheet and their leave. Everything opens on <b>Me</b>.",
                "Manager": "The same screens, switched to <b>Team</b>, plus monitoring, productivity and planning.",
                "Admin": "Everything, including the rules: classification, business units, departments, users and roles."}[r]
        rt.append((r, f'<div class="rl"><div><p class="rl-l">{line}</p><ul class="rl-m">{lst}</ul></div><figure class="t-lt">{im(s, a)}</figure></div>'))
    S.append(sec(slug, "roles", "Roles",
        '<div class="w">' + head("Each user first", "One app, three points of view.",
            "Employees, managers and admins share one sidebar, but each sees only the categories they need, in the same order. A single Me / Team switch at the top of every module turns any screen from your view into your team's.") +
        tabs(rt, "rl-tabs", "Roles") + "</div>"))

    sw = [("#FFAD00", "Handdy orange", "Brand, active tab, primary action"), ("#050C0F", "Ink", "Sidebar and text"), ("#FAFAFA", "Canvas", "Page background"),
          ("#39A47D", "Productive", "Charts"), ("#FF7658", "Unproductive", "Charts"), ("#FFD000", "Neutral", "Charts"),
          ("#A7E3BF", "Online", "Status"), ("#FAB2B2", "Offline", "Status"), ("#FFF1AE", "Idle", "Status"), ("#C4C3F8", "Logged in", "Status")]
    sws = "".join(f'<div class="sw"><i style="background:{c}"></i><b>{n}</b><span>{c} · {u}</span></div>' for c, n, u in sw)
    S.append(sec(slug, "system", "Design system",
        '<div class="w">' + head("Design system", "One orange, then meaning.",
            "The brand gets one colour, used for where you are and what to do next. Every other colour carries meaning: three for productivity, four for status. Status chips always carry a word too, so nothing depends on colour alone.") +
        f'<div class="sws rv">{sws}</div>' +
        '<div class="hdc2 rv">'
        f'<figure class="hd-sw t-lt">{el("v31/hd/h-switch.webp", "Insights header with the Me and Team switch")}<figcaption><b>Me / Team</b>One switch at the top of every module turns the same screen from your own numbers into your team\'s.</figcaption></figure>'
        f'<div class="hd-cards"><figure class="t-lt">{el("v31/hd/h-bars.webp", "Productivity chart")}<figcaption><b>Productivity, day by day</b>Productive, unproductive and neutral time side by side for each day, so a pattern shows before a number is read.</figcaption></figure>'
        f'<figure class="t-lt">{el("v31/hd/h-apps.webp", "Top applications card")}<figcaption><b>Top applications</b>The share of the day, then the apps themselves with the time spent.</figcaption></figure></div>'
        f'<div class="hd-chips"><figure class="t-lt"><div class="chips">{el("v31/hd/h-on.webp", "Online")}{el("v31/hd/h-off.webp", "Offline")}{el("v31/hd/h-idle.webp", "Idle")}{el("v31/hd/h-login.webp", "Logged in")}</div><figcaption><b>Status</b>A word, an icon and a colour, so nothing relies on colour alone.</figcaption></figure>'
        f'<figure class="t-lt"><div class="chips">{el("v31/hd/h-ontime.webp", "On time")}{el("v31/hd/h-early.webp", "Early")}{el("v31/hd/h-late.webp", "Late")}</div><figcaption><b>Punctuality</b>Judged against each person\'s own shift, not one clock for everyone.</figcaption></figure></div></div></div>'))

    S.append(sec(slug, "timesheet", "Components",
        '<div class="w">' + head("Custom components", "A timesheet you read like a timeline.",
            "Off-the-shelf tables couldn't show a working day. The timesheet became a timeline: coloured blocks for the kind of time, Week Off on weekends, and work and break totals under each day. It took about ten rounds to make it quiet enough.") +
        steps([("Early round", "Every block filled with colour and text.", "v31/hd/rough-1.webp", ""),
               ("Later round", "Lighter blocks, totals per day.", "v31/hd/rough-4.webp", ""),
               ("Final, week", "A thin coloured edge carries the kind of time.", "v31/hd/ts-me-week.webp", ""),
               ("Final, team day", "The same blocks, one row per person.", "v31/hd/ts-team-day.webp", ""),
               ("Final, month", "The month at a glance.", "v31/hd/ts-me-month.webp", "")], tone="lt", label="Timesheet rounds") + "</div>"))

    mods = [("Insights", [("v31/hd/insights-me.webp", "Insights · Me"), ("v31/hd/insights-team.webp", "Insights · Team")]),
            ("Time &amp; attendance", [("v31/hd/who.webp", "Who is working today"), ("v31/hd/attendance.webp", "Attendance"), ("v31/hd/task-tracker.webp", "Task tracker")]),
            ("Monitoring", [("v31/hd/mon-apps.webp", "Applications"), ("v31/hd/mon-geo.webp", "Geolocation")]),
            ("Productivity", [("v31/hd/prod-cat.webp", "By categories"), ("v31/hd/classify.webp", "Classification")]),
            ("Manage", [("v31/hd/teams.webp", "Teams"), ("v31/hd/shift.webp", "Shifts"), ("v31/hd/schedule.webp", "Schedule")]),
            ("Settings", [("v31/hd/settings-company.webp", "Company"), ("v31/hd/settings-dept.webp", "Departments")])]
    mt = [(m, grid(p, 2 if len(p) == 2 else 3, "hd-g")) for m, p in mods]
    S.append(sec(slug, "screens", "Screens",
        '<div class="w">' + head("Across the modules", "The same rules on every page.", "Names and client names are hidden on this page.") + tabs(mt, "hd-tabs", "Modules") + "</div>"))

    S.append(sec(slug, "outcome", "Outcome", outcome("Live, on this architecture.",
        "Handdy runs on this redesign today, as a product of its own and inside the systems its clients already use.",
        [("For employees", "Their own day first, in plain numbers."), ("For managers", "Their team on the same screens, judged fairly against each shift."),
         ("For admins", "Eight categories and the rules behind every number, in plain sight.")])))
    return S


# ═════════════════════════════════ BEACON ═════════════════════════════════

def beacon(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "Beacon helps founders in the United States form a company online. The website has two jobs: explain what Beacon does, and get a founder registered as quickly as possible. "
        "<em>I designed the layouts and the journey between them, from the first visit to a company being filed.</em>",
        [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "2025"), ("Scope", "Website UI · information architecture · registration flow")])))

    stations = [("Home", "Pick a company type and a state, right in the hero.", "v31/bc/home-top.webp"),
                ("Packages", "Three packages side by side, with the order summary beside them.", "v31/bc/f2.webp"),
                ("Contact", "Who we're talking to. Two fields, then Continue.", "v31/bc/f3.webp"),
                ("Mailing address", "Where to send documents.", "v31/bc/f4.webp"),
                ("Registered agent", "Explained in one line and three ticks, then one choice.", "v31/bc/f5.webp"),
                ("Contact person", "The person the state will contact.", "v31/bc/f5b.webp"),
                ("Address on record", "Three choices, two already filled in.", "v31/bc/f6.webp"),
                ("Extras", "Optional services, one Add each.", "v31/bc/f7.webp"),
                ("Billing", "Billing details, reusing what was typed before.", "v31/bc/f8.webp"),
                ("Account", "Sign in or create an account last, not first.", "v31/bc/f10.webp")]
    S.append(sec(slug, "path", "The path",
        '<div class="w">' + head("The path", "From the first look to a company filed.",
            "Ten screens, each asking one thing. The order summary rides along on the right, so the founder always sees what they have chosen and what it costs. Creating an account comes last, after the decisions, so nothing slows the start.") +
        steps([(t, l, s, t) for t, l, s in stations], "bc-line", "lt", "Registration path") + "</div>"))

    S.append(sec(slug, "home", "Home",
        '<div class="w">' + head("The home page", "Every section moves a founder one step closer.",
            "The home page reads top to bottom as an argument: start now, here's how it works, here's the price, here's why us. Scroll, and the page scrolls with you.") + "</div>" +
        scrollshot("v31/bc/home.webp", "Beacon home page", [
            (0.0, "Start in the hero", "Company type, state and Start My Business, before anything else."),
            (0.1, "Four steps, shown first", "The whole process in four numbered steps, so registering looks as short as it is."),
            (0.135, "Trust, early", "Proof before the price, where the doubt is."),
            (0.2, "Packages and price", "Three packages, compared line by line."),
            (0.44, "Why Beacon", "The reasons, short and scannable."),
            (0.5, "Every service, one card each", "LLC, C Corp, registered agent and the rest, each one door into the same path."),
            (0.74, "Questions answered", "The FAQ catches what's left."),
            (0.92, "One more way in", "The page ends on the same first step.")])))

    S.append(sec(slug, "layouts", "Layouts",
        '<div class="w">' + head("Layouts", "Two layouts carry the whole site.",
            "Marketing pages use full-width bands that alternate light and dark, so each section reads as one idea. Registration pages use a two-column form: the question on the left, the order summary on the right. Moving from one to the other, the header stays the same, with Log in and Get Started always in reach.") +
        '<div class="bcl rv"><figure class="t-lt">' + im("v31/bc/home-top.webp", "Marketing layout") + '<figcaption><b>Marketing</b>Full-width bands, one idea each.</figcaption></figure>'
        '<figure class="t-lt">' + im("v31/bc/f5.webp", "Form layout") + '<figcaption><b>Registration</b>One question left, the summary right.</figcaption></figure></div>' +
        grid([("cs-bc/v1-checkout.webp", "Before: four steps on one card"), ("v31/bc/f6.webp", "After: one question per screen")], 2, "bc-ba") + "</div>"))

    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business", "Grow your business", "Run your business", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Registration", ["Ten steps, then the account"])]
    smap = '<div class="smap rv">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"
    S.append(sec(slug, "map", "Site map",
        '<div class="w">' + head("Site map", "Thirty-plus pages, four menus.",
            "Guides are grouped by where the founder is: planning, growing or running a business. Every service page ends in the same registration path.") + smap +
        grid([(f"cs-bc/hero-{i}.webp", f"Colour option {i + 1}") for i in range(5)], 5, "bc-hero") + "</div>"))
    return S


# ═════════════════════════════════ BREAKTHROUGHS ═════════════════════════════════

def breakthroughs(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "Breakthroughs is the app for people on Antano &amp; Harini's programmes. It does three jobs: it is where participants watch the live events and their impact, where they record their own breakthroughs, and where their journey through each programme is guided step by step. "
        "<em>I designed it as UI/UX designer and associate creative director at Antano &amp; Harini, sprint by sprint, alongside the live events it serves.</em>",
        [("Role", "UI/UX designer · associate creative director"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"), ("Status", "Live")],
        principles([("Watch", "A video app", "Live snippets, celebrations and courses, for the waits before and between sessions."),
                    ("Write", "A journal with a shape", "Old pattern, new behaviour: every post is a small before and after."),
                    ("Walk", "A guided journey", "The app changes mode with the stage, and always shows the next step.")], "w"))))

    lad = [("CTD", "Close The Deal", "The entry programme. A participant buys, registers, books the journey call, joins the live event and the bootcamp."),
           ("uP!", "uP! Diagnostics &amp; Implementation, uP! Live", "The next level: evolution mapping, diagnostics, consultations and the live event."),
           ("B!G", "B!G", "The deepest level: installation events, shadowing, change agents and legacy consultations.")]
    S.append(sec(slug, "ladder", "The ladder",
        '<div class="w">' + head("One app across programmes", "From CTD to uP! to B!G.",
            "Participants rarely stop at one programme. The app is built to carry a person from one level to the next: what they did, what's next, and an invitation that arrives at the right moment, not as an advert.") +
        '<div class="lad rv">' + "".join(f'<div class="lad-s"><b>{a}</b><span>{b}</span><p>{c}</p></div>' for a, b, c in lad) + '</div>' +
        '<div class="lad-x rv"><figure class="ph">' + im("v31/bt/em-plan.webp", "Plan your journey ahead") + '</figure><div><p class="k">Upgrading, in the app</p>'
        '<p class="vt">The home carries a <b>Plan your journey ahead</b> block. Each upcoming programme is a card that asks one question, <i>Are you coming?</i>, per city and date, with <i>Not attending any</i> as an honest option. Answers can be changed later, so people answer early.</p>'
        '<figure class="t-lt bt-el">' + el("v31/bt/b-video.webp", "A programme video card") + '<figcaption>The invitation arrives as content first: a talk from the programme, with the next step one tap away.</figcaption></figure></div></div></div>'))

    J = [("uP! first time", "v31/bt/jm-up.webp", "Every state a first-time uP! participant moves through, who acts at each one (queue operator, participant, specialists, automatic), and where each step happens."),
         ("LYL participant", "v31/bt/jm-lyl.webp", "A new Launch Your Legacy participant opting for LYL consultations."),
         ("New B!G participant", "v31/bt/jm-big.webp", "A new B!G participant opting for LYL consultations."),
         ("B!G, accelerator ready", "v31/bt/jm-big-acc.webp", "A B!G participant who is accelerator ready.")]
    S.append(sec(slug, "journeys", "Journeys",
        '<div class="w">' + head("Each person's journey", "Mapped before it was designed.",
            "Each kind of participant got a journey map: every state they pass through, and who moves them on, the participant, a specialist, a queue operator or the system itself. The app's modes come straight from these maps.") +
        tabs([(t, pan(s, t, c, "62vh")) for t, s, c in J], "jm-tabs", "Journey maps") + "</div>"))

    modes = [("Locked", "Access is paused. An alert and the support number, nothing else.", "cs-bt/m-locked.webp"),
             ("Journey support", "About to join: book the journey call, RSVP for programmes.", "cs-bt/m-support.webp"),
             ("Preparation", "Learning by theme and the programme's video.", "cs-bt/m-preparation.webp"),
             ("Installation event", "A welcome to the arena and live snippets.", "cs-bt/m-installation.webp"),
             ("Event", "The day's timing, RSVP cards and the queue.", "cs-bt/m-event.webp"),
             ("Integration", "Congratulations and a curated playlist.", "cs-bt/m-integration.webp"),
             ("Investment", "The journey payments, scheduled.", "cs-bt/m-investment.webp"),
             ("Performance", "Streaks, goals and the next level.", "cs-bt/m-performance.webp"),
             ("Defaulted", "Access limited, and what to do.", "cs-bt/m-defaulted.webp")]
    S.append(sec(slug, "modes", "Modes",
        '<div class="w">' + head("Modes", "The home changes with the stage.",
            "A month before an event, on the day, and months later, the same person needs different things. So the home has modes. The mode sits under the participant's name, and the top of the home changes with it.") +
        steps([(t, l, s, t) for t, l, s in modes], "md", "dk", "Modes", 4200) + "</div>"))

    S.append(sec(slug, "event", "Event mode",
        '<div class="w">' + head("Event mode, step by step", "The live event, on the phone.",
            "On an event day the app walks each participant through their stage in order, and keeps them in the hall instead of at the desk.") +
        steps([("Token", "A token is generated for the diagnostics event.", "v31/bt/em-token.webp", ""),
               ("Self ATC form", "One form to fill before the next stage.", "v31/bt/em-atc.webp", ""),
               ("In the queue", "Ready for consultation, with a live queue position.", "v31/bt/em-ready.webp", ""),
               ("My journey", "The whole programme as a path, with the next step lit.", "v31/bt/em-journey.webp", ""),
               ("Installation", "In the arena: a breakthroughs moment to share.", "v31/bt/big-up1.webp", ""),
               ("B!G, live", "Live now: the masterclass, the video log, the roles in the room.", "v31/bt/big-1.webp", ""),
               ("Legacy consultations", "The pre-process as a stepper, and announcements.", "v31/bt/big-legacy.webp", ""),
               ("Walk-in clinic", "Book an appointment: date, then a morning or evening slot.", "v31/bt/wic-book.webp", "")], "ev", "dk", "Event mode") + "</div>"))

    S.append(sec(slug, "watch", "Watch &amp; listen",
        '<div class="w">' + head("Watch, listen, learn", "A video app for the in-between.",
            "Participants spend a lot of time waiting: before an event, in a queue, between sessions. The app turns that time into learning, with the live events and their impact at the top of the home.") +
        '<div class="wl rv"><figure class="ph">' + im("v31/bt/v3-home-top.webp", "Breakthroughs home, walk-in clinic") + '<figcaption><b>Home</b>Live snippets, Humans of Excellence and celebrations, then the newest video.</figcaption></figure>'
        '<div class="wl-t"><div><p class="k">EiFlix</p><p class="vt">Planned next: a library of the NLP courses Antano &amp; Harini curate, browsed like a streaming service, with programmes, themes and progress.</p></div>'
        '<div><p class="k">Solar Voice</p><p class="vt">Planned next: an audio companion. Programmes curated for each person, goals to set, a progress track and a player that keeps your place.</p></div>'
        + gallery([("v31/bt/sv-1.webp", "Solar Voice · progress and quotes"), ("v31/bt/sv-2.webp", "Unconscious Decisions"), ("v31/bt/sv-3.webp", "Set your goal"), ("v31/bt/sv-4.webp", "A programme, curated"), ("v31/bt/sv-5.webp", "Goals and milestones")], "sv") + "</div></div></div>"))

    S.append(sec(slug, "opnb", "Old pattern, new behaviour",
        '<div class="w">' + head("Old pattern, new behaviour", "A post with a shape.",
            "Sharing a change keeps practice going after an event, but writing about yourself into a blank box is hard. A breakthrough has two parts, the old pattern and the new behaviour, so every post is a small before and after in the participant's own words, and the feed fills with real change.") +
        '<div class="op rv"><figure class="ph">' + im("v31/bt/em-opnb.webp", "Breakthrough posts") + '</figure><figure class="t-dk">' + im("cs-bt/post-pattern.webp", "A breakthrough post") + '<figcaption>Names and photos of participants are hidden.</figcaption></figure></div></div>'))

    S.append(sec(slug, "scrum", "How we worked",
        '<div class="w">' + head("Sprints and live events", "Built in sprints, tested in the hall.",
            "We worked in Scrum sprints, and the live events set the rhythm. Each event, CTD Live and uP! Live among them, showed us how people really used the app in the hall and in the queue. What we learned there went into the next sprint.") +
        principles([("Map", "Every scenario, end to end", "Payment, emails, registration, the journey call, the app, the event and the follow-up, with every manual step marked."),
                    ("Sprint", "Small, frequent releases", "Each sprint shipped what the next event needed."),
                    ("Event", "The real test", "Queues, tokens and walk-in clinics were tuned on event days."),
                    ("Repeat", "Back into the backlog", "What we saw became the next sprint's stories.")]) +
        tabs([("CTD Live 2023", pan("v31/bt/sc-ctd.webp", "CTD Live 2023 scenario", "Scenario 1: CTD Live 2023, from payment to post-event nurturing.", "56vh")),
              ("Upgrade to uP!", pan("v31/bt/sc-upgrade.webp", "CTD BT upgrade to uP!", "Scenario 2: a CTD participant upgrading to uP!.", "56vh")),
              ("B!G diagnostics", pan("v31/bt/sc-big-diag.webp", "B!G diagnostics", "Scenario 9: B!G diagnostics, for each participant, from queue to completion.", "56vh"))], "sc-tabs", "Scenarios") + "</div>"))

    S.append(sec(slug, "outcome", "Outcome", outcome("Live, and still growing.",
        "Breakthroughs runs today. Participants' photos and names are hidden on this page.",
        [("For participants", "The next step for their stage is always at the top of the home."), ("For the event team", "Queues and tokens live on people's phones, not at the desk."),
         ("For Antano &amp; Harini", "One app that carries people from CTD to uP! to B!G.")])))
    return S


# ═════════════════════════════════ ANTANO & HARINI FUNNELS ═════════════════════════════════

def antano_harini(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "Antano &amp; Harini bring people into their programmes through funnels: single pages, each built for one audience and one next step. "
        "<em>I designed these pages, and Antano Solar John's website in full. Each page decides who it is for, what that person doubts, and the one thing to do next.</em>",
        [("Role", "UI/UX designer · associate creative director"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Pages", "Lead magnets, live-event funnels, sales pages, websites")])))

    F = [("Attract", "Free lessons that answer one problem, in exchange for an email.", [("ah/sleep-deep-lm.webp", "Sleep Deep"), ("ah/embedded-commands.webp", "Embedded Commands"), ("ah/time-compression-lm.webp", "Time Compression")],
          "The topic sorts people. Someone who wants better sleep and someone who wants to persuade are different audiences, and each is followed up with the programme that fits."),
         ("Convert", "A live event, sold on one long page.", [("ah/ctd-march-23.webp", "CTD · March 2023"), ("ah/ctd-assurance.webp", "CTD Assurance")],
          "The core offer. One event, one date, one price, and the same call to action repeated down the page."),
         ("Ascend", "The next programme, for people who came before.", [("ah/fastrack-legacy.webp", "Fastrack Legacy")],
          "Past participants are offered the next level, in their language, with what they already know assumed."),
         ("Trust", "The founders' own sites, where people check before they buy.", [("ah/antano-harini-com.webp", "antanoharini.com"), ("ah/antano-solar.webp", "Antano Solar John")],
          "Many visitors leave a funnel to look the founders up. These pages close that loop and send them back.")]
    fn, fp = "", ""
    for i, (t, l, pages, why) in enumerate(F):
        fn += f'<button type="button" data-k="{i}"{" aria-current=true" if i == 0 else ""} style="--w:{100 - i * 14}%"><b>{t}</b><span>{l}</span></button>'
        thumbs = "".join(f'<figure class="fun-pg"><div class="fun-win" data-hoverscroll>{im(s, n)}</div><figcaption>{n}</figcaption></figure>' for s, n in pages)
        fp += f'<div class="st-p{" on" if i == 0 else ""}" data-p="{i}"><p class="fun-why">{why}</p><div class="fun-pgs">{thumbs}</div></div>'
    S.append(sec(slug, "funnel", "The funnel",
        '<div class="w">' + head("The science of a funnel", "Each page has one job.",
            "A funnel is a sequence of pages, each designed to move one kind of person one step. Wide at the top, where strangers arrive, narrow at the bottom, where they commit. Choose a stage.") +
        f'<div class="vsel fun rv" data-sel tabindex="0" aria-label="Funnel stages"><div class="fun-l">{fn}</div><div class="vsel-s">{fp}</div></div></div>'))

    S.append(sec(slug, "anatomy", "Anatomy",
        '<div class="w">' + head("Anatomy of a long page", "Every section answers one doubt.",
            "The CTD live-event page, read top to bottom. Each block exists because a visitor would stop there with a question. Scroll, and the page scrolls with you.") + "</div>" +
        scrollshot("ah/ctd-march-23.webp", "CTD March 2023 funnel page", [
            (0.0, "The promise", "Who's teaching, what you'll be able to do, and the first button."),
            (0.05, "The problem", "Why closing is hard, in the reader's own words."),
            (0.13, "The change", "What becomes natural after the event."),
            (0.25, "The offer", "Everything included, its value, then the price."),
            (0.31, "The story", "Where the method came from."),
            (0.4, "The method", "Diagnosis, installation, implementation, in three steps."),
            (0.46, "Proof", "People like the reader, saying it worked."),
            (0.62, "The mentors", "Who they are, and where they've been featured."),
            (0.72, "Objections", "What if I live in another city? What if I'm not a natural?"),
            (0.8, "The cost of waiting", "Not a pro, next to pro with ease."),
            (0.88, "The last call", "The offer again, with the date."),
            (0.93, "Questions", "The FAQ catches the rest.")], "ah-ss")))

    S.append(sec(slug, "solar", "Antano Solar John",
        '<div class="w">' + head("Antano Solar John", "A founder's site, designed in full.",
            "The one site in this set built to be browsed rather than to convert: who he is, his work, and a way into the programmes. It shares the funnel's discipline, one clear next step per section.") +
        '<div class="sol rv"><div class="fun-win tall" data-hoverscroll>' + im("ah/antano-solar.webp", "Antano Solar John website") + '</div>'
        '<div class="sol-t"><p class="k">Hover or touch to scroll the page</p><p class="vt">The page alternates portrait, story and proof, and returns to the same call to action at every turn.</p></div></div></div>'))
    return S


# ═════════════════════════════════ OUTREACH ═════════════════════════════════

def outreach(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "When a flood or an earthquake hits, help usually exists: volunteers, NGOs, doctors and donors are ready. The people who need them can't find them, and the people who want to help don't know where to go. "
        "<em>OutReach is my case study for an app that connects the two, from research to structure to interface.</em>",
        [("Type", "UX case study · mobile app"), ("My part", "Research · structure · wireframes · UI"), ("For", "Anyone aged 16–65 who needs help or wants to give it"),
         ("Started from", "The Chennai floods and the Turkey–Syria earthquake appeals")])))

    ph = [("Before", "Know what's coming", "Current news and forecasts, and what to prepare.", "cs-or/home.webp", "need"),
          ("During", "Get help, fast", "One-tap emergency numbers that work without data, and S-O-S in the menu.", "cs-or/numbers.webp", "need"),
          ("During", "Show up where it's needed", "Live relief drives near you, each with one button: Volunteer.", "cs-or/live.webp", "give"),
          ("After", "Keep helping", "Relief points on a map, with Volunteer and Donate on each card.", "cs-or/map.webp", "give")]
    pb = "".join(f'<li data-side="{s}"><span class="k">{a}</span><b>{b}</b><p>{c}</p><figure class="t-dk">{im(p, b)}</figure></li>' for a, b, c, p, s in ph)
    S.append(sec(slug, "two", "Two sides",
        '<div class="w">' + head("Two sides of one disaster", "One app, whichever side you're on.",
            "Someone in trouble and someone who wants to help open the same app. Switch sides to see which parts serve each.") +
        f'<div class="or2 rv" data-or><div class="or2-b"><button type="button" data-side="need" aria-pressed="true">I need help</button><button type="button" data-side="give" aria-pressed="false">I want to help</button></div><ol class="or2-l">{pb}</ol></div></div>'))

    S.append(sec(slug, "research", "Research",
        '<div class="w">' + head("What the research said", "Help is slow because information is.",
            "Desk research on the Chennai floods, droughts and the Turkey–Syria earthquake, and a review of the apps people already had.") +
        principles([("01", "Risk spreads slowly", "Many people don't know what a disaster can do until it happens."),
                    ("02", "Plans exist, reach doesn't", "Relief plans are in place, but local people could add a faster channel if someone organised them."),
                    ("03", "Each app serves one group", "112 India, Shakthi and the Red Cross tools each do one job well, for one kind of person."),
                    ("04", "Signal is weak", "When it matters most, data may not work. Calls and SMS still do.")]) + "</div>"))

    S.append(sec(slug, "structure", "Structure",
        '<div class="w">' + head("Structure", "Four buttons hold the whole app.",
            "Home, News, Volunteer and Donate, and the menu: every emergency action is two taps from home, on big targets close to the thumb.") +
        '<div class="or-s rv"><figure class="t-dk">' + im("cs-or/dock.webp", "The dock") + '</figure></div>' + pan("or/sitemap.webp", "OutReach site map", "Site map: Home branches into News, Seek Help and Volunteer / Donate.", "50vh") +
        pan("or/wireframes.webp", "OutReach wireframes", "Wireframes: request, support, news, donate and maps.", "60vh") + "</div>"))

    S.append(sec(slug, "screens", "Screens",
        '<div class="w">' + head("The interface", "Calm, high contrast, few words.") +
        '<div class="or-ph rv">' + "".join(f'<figure class="ph">{im(s, c)}<figcaption>{c}</figcaption></figure>' for s, c in [("cs-or/home.webp", "Home"), ("cs-or/live.webp", "Volunteer"), ("cs-or/map.webp", "Relief map")]) + "</div>"
        + "</div>"))
    return S


# ═════════════════════════════════ STANDBY (cue software) ═════════════════════════════════

def standby(slug):
    S = []
    S.append(sec(slug, "overview", "Overview", lede(
        "Standby is cue software for live shows. When a concert is filmed, a spotter beside the camera director calls the shots from the music: a fill, a solo, a vocal entry. Standby gives that person one key to run the show and one glance to read it. "
        "<em>I designed and built it for Pradeep Kumar Live. It ran our camera desk at the Chennai show at The Music Academy.</em>",
        [("Role", "Product design · front-end"), ("For", "Pradeep Kumar Live"), ("When", "2026"), ("Built with", "React · TypeScript · Vite · Tailwind · Zustand"), ("Runs", "One laptop, fully offline")])))

    M = [("Cue matrix", "Songs and their cues as dense spreadsheet lines. Columns are yours to add, rename, reorder or hide."),
         ("Now / next", "The live cue at display size, with the next one beside it."),
         ("Stage plot", "A top-down plot of the band. The players the cue calls light up."),
         ("Run time", "Section timer and show clock, each in its own small module."),
         ("Theme", "Colours set at runtime, even mid-show, without touching the cue list."),
         ("Show files", "Import and export a whole show as one file.")]
    mods = "".join(f'<div class="mod rv"><b>{t}</b><span>{l}</span></div>' for i, (t, l) in enumerate(M))
    S.append(sec(slug, "modular", "Modular",
        '<div class="w">' + head("Modular", "Every screen gets the view it needs.",
            "Standby is built from modules, not one fixed screen. The operator arranges them for the desk, and views can be sent to other screens, so the director, the stage and the crew each see the run time, the time code or the cue they need for reference.") +
        f'<div class="mods rv"><div class="mods-l">{mods}</div><figure class="t-dk">' + im("sc/go.webp", "Standby, live") + '</figure></div></div>'))

    K = [("Space", "GO", "Take the next cue and restart the section timer. It can never fire twice.", "cs-sc/live-head.webp"),
         ("Shift Space", "BACK", "Step back one cue.", "cs-sc/live-head.webp"),
         ("V", "HOLD", "The band is looping. The cue turns yellow until it moves on, so a stale hold can't exist.", "cs-sc/vamp-head.webp"),
         ("L", "LOCK", "Lock the show so nothing can be edited mid-set. The transport still works.", "cs-sc/locked-bar2.webp"),
         ("Esc", "STANDBY", "Clear the playhead before the first song.", "cs-sc/standby-head.webp"),
         ("?", "KEYS", "Every shortcut, on screen.", "cs-sc/shortcuts.webp")]
    kb = "".join(f'<button type="button" data-k="{i}" data-key="{a}"{" aria-current=true" if i == 0 else ""}><kbd>{a}</kbd><b>{b}</b></button>' for i, (a, b, c, p) in enumerate(K))
    kp = "".join(f'<figure class="st-p{" on" if i == 0 else ""}" data-p="{i}">{im(p, b)}<figcaption><b>{b}</b>{c}</figcaption></figure>' for i, (a, b, c, p) in enumerate(K))
    S.append(sec(slug, "keys", "Keys",
        '<div class="w">' + head("One key at a time", "Try it: press Space, V or L.",
            "The spotter's eyes are on the band and the director. The keyboard does the work, and hotkeys stand down while a field is being edited, so typing never fires a cue.") +
        f'<div class="vsel keys rv" data-sel data-keys tabindex="0" aria-label="Keyboard"><div class="keys-b">{kb}</div><div class="vsel-s t-dk">{kp}</div></div></div>'))

    S.append(sec(slug, "glance", "At a glance",
        '<div class="w">' + head("Read it in a second", "Now, next, who.",
            "The spotter looks at the screen for about a second at a time. The top of the screen shows only the current cue, the sound to listen for and the players to frame. Director's notes open only on the live cue, so the list stays dense until it matters.") +
        '<div class="gl2 rv"><figure class="t-dk">' + im("cs-sc/rows.webp", "The cue list") + '</figure><figure class="t-dk">' + im("cs-sc/plot2.webp", "The stage plot") + '<figcaption>The stage plot lights the players this cue calls and outlines those the next one will.</figcaption></figure></div></div>'))

    S.append(sec(slug, "safe", "Built for live",
        '<div class="w">' + head("Built for live", "Nothing repaints that doesn't have to.",
            "A live show is the worst place for software to stutter. The engineering follows four rules.") +
        principles([("01", "Nothing that ticks lives in the store", "The timer is a small module with its own clock. A one-hour set is about 14,000 ticks, and none of them touch the cue list."),
                    ("02", "Rows own their state", "Taking a cue repaints exactly two rows: the one leaving and the one arriving."),
                    ("03", "Theme changes repaint, never re-render", "Colours are written to CSS variables, so the accent can change mid-show with no risk."),
                    ("04", "It survives anything", "Close the laptop mid-set and reopen it: the playhead, the timer and the hold all come back. A broken show file is rejected and the running show stays untouched.")]) + "</div>"))

    S.append(sec(slug, "outcome", "Outcome", outcome("It ran the Chennai show.",
        "Standby ran our camera desk at Pradeep Kumar's show at The Music Academy in Chennai, and the same show files travel to the next venue.",
        [("For the spotter", "One key, one glance, and no way to double-fire."), ("For the director", "The call arrives early, with a position on the stage."),
         ("For the next show", "Columns, modules and the stage plot change per show, not per build.")])))
    return S


# ═════════════════════════════════ ATLAS (live visual instrument) ═════════════════════════════════

ATLAS_DEMO = """<div class="atl rv" data-atlas data-src="assets/img/v31/at/atlas-pk.png">
  <div class="atl-scr"><canvas aria-label="Live visuals drawn from the PK Trio sprite sheet"></canvas><span class="atl-live"><i></i>LIVE</span></div>
  <div class="atl-pad">
    <div class="atl-g"><p class="k">Look</p><div class="atl-row" data-looks></div></div>
    <div class="atl-g"><p class="k">Palette</p><div class="atl-row" data-pals></div></div>
    <div class="atl-g atl-f">
      <label><span>Density</span><input type="range" min="0" max="100" value="55" data-f="density"></label>
      <label><span>Speed</span><input type="range" min="0" max="100" value="40" data-f="speed"></label>
      <label><span>Size</span><input type="range" min="0" max="100" value="45" data-f="size"></label>
    </div>
    <div class="atl-row atl-a"><button type="button" data-title aria-pressed="true">Title</button><button type="button" data-tap>Burst</button><button type="button" data-bo aria-pressed="false">Blackout</button></div>
    <div class="atl-own"><label class="btn ghost"><input type="file" accept="image/*" data-own hidden>Use your own sprite sheet</label><a class="lnk" href="assets/img/v31/at/atlas-template.png" download>Template</a></div>
  </div>
</div>"""


def atlas(slug):
    S = []
    S.append(sec(slug, "play", "Play",
        '<div class="w">' + head("Play it", "Visuals from a sheet of drawings.",
            "This runs the PK Trio show's sprite sheet in your browser. Pick a look and a palette, push the faders, show the title. Then try your own sheet: draw sixteen marks and a title on the template.") + "</div>" + ATLAS_DEMO))

    S.append(sec(slug, "overview", "Overview", lede(
        "Atlas is a live visual instrument. A band's own drawings go in as one sprite sheet; a single shader scatters, moves and colours them; an iPad and MIDI controllers play it like an instrument, in time with the music. "
        "<em>I designed and wrote it, and played it from the side of the stage. It isn't tied to one artist: any show can bring its own sheet.</em>",
        [("Role", "Design · shader code · control layout · live operation"), ("First used", "Pradeep Kumar Live, the PK Trio show"), ("Runs on", "Resolume Arena · ISF / GLSL"), ("Played from", "iPad in TouchOSC · Akai APC mini · MIDI Mix"), ("Size", "2,538-line shader · 153 inputs · 125 controls")])))

    flow = [("Sheet", "16 marks + a title, 1920 × 1080"), ("Shader", "One ISF effect in Resolume"), ("Controls", "iPad over MIDI, plus hardware faders"), ("Screen", "Projected behind the band")]
    S.append(sec(slug, "how", "How it works",
        '<div class="w">' + head("How it works", "Four parts, one chain.") +
        '<div class="chain rv">' + "".join(f'<div><i>{i + 1:02d}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(flow)) + '</div>' +
        '<div class="atl-sheet rv"><figure>' + im("v31/at/atlas-dark.webp", "The PK Trio sprite sheet") + '<figcaption>The PK Trio sheet: sixteen hand-drawn marks on the left, the band\'s hand-lettered title on the right.</figcaption></figure>'
        '<figure class="tt">' + im("v31/at/trio-title.webp", "Pradeep Kumar Trio title") + '<figcaption>Pradeep Kumar Trio, the title as it appears on screen.</figcaption></figure></div></div>'))

    pages = [("Perform", "Twelve looks, one-shot effects, tap tempo and the six main faders. Blackout and master never move."),
             ("Colour", "Sixteen palettes that fade into each other, plus automatic palette and look changes."),
             ("Motion", "Touch and push the marks around with a finger."),
             ("Layout", "How the marks are arranged around the title."),
             ("Atmos", "Mist, dust, vignette, grain and shadow."),
             ("Title", "The band's title: size, position, glow and shimmer."),
             ("Shapes", "Each of the sixteen marks on its own fader, to hide or show it."),
             ("Cues", "Eight buttons that fire Resolume columns.")]
    S.append(sec(slug, "pages", "The iPad",
        '<div class="w">' + head("Eight pages, 125 controls", "Laid out for the dark, at the side of the stage.",
            "The operator watches the band, not the iPad. Big targets, colour per page, and the controls used most on the first page.") +
        '<div class="ipad rv"><figure class="ipad-i">' + im("v31/at/layout.webp", "The eight iPad pages") + '</figure><ol class="ipad-l">' +
        "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in pages) + "</ol></div></div>"))

    S.append(sec(slug, "shows", "Any show",
        '<div class="w">' + head("One instrument, many shows", "Change the sheet, keep the instrument.",
            "The shader and the iPad layout stay the same from show to show. What changes is small and easy to manage: the sprite sheet, and a MIDI preset per show. Setting up at a new venue takes about five minutes.") +
        steps([("Load the shader", "New ISF node, load the shader, connect the show's sprite sheet.", "v31/at/atlas-template.png", "The sprite sheet template"),
               ("Name the effect", "Export it under one fixed name, so the mapping finds it.", "v31/at/atlas-dark.webp", ""),
               ("Pick the preset", "Choose the show's MIDI preset in Arena. Hardware mappings come with it.", "v31/at/layout.webp", ""),
               ("Connect the iPad", "Open the layout, send over the MIDI bridge, and test: a look, a fader, a palette.", "rig/demo-1.webp", "")], "atl-steps", "dk", "Setup") + "</div>"))
    return S


# ═════════════════════════════════ OSAI KEKKUDHO ═════════════════════════════════

SIDE_A = ["Osai Kekkudho", "Un Kanne", "Munnala Pona", "Ottam Nikkavilla", "Nagarum Nilave"]
SIDE_B = ["Puratchi", "Ei", "Ellame Nee", "Enna Marandhene", "Podhum", "Veliya Kizhichu"]


def osai(slug):
    S = []
    trA = "".join(f"<li><i>{i + 1}</i>{t}</li>" for i, t in enumerate(SIDE_A))
    trB = "".join(f"<li><i>{i + 6}</i>{t}</li>" for i, t in enumerate(SIDE_B))
    vinyl = (f'<div class="vy rv" data-vinyl><div class="vy-stage"><div class="vy-jacket">{im("v31/ok/jacket-front.webp", "Osai Kekkudho jacket, front")}</div>'
             f'<div class="vy-rec" aria-hidden="true"><div class="vy-disc"><div class="vy-lab a">{im("v31/ok/label-a.webp", "Side A label")}</div><div class="vy-lab b">{im("v31/ok/label-b.webp", "Side B label")}</div></div></div></div>'
             f'<div class="vy-side"><div class="vy-tog" role="group" aria-label="Side"><button type="button" data-side="a" aria-pressed="true">Side A</button><button type="button" data-side="b" aria-pressed="false">Side B</button><button type="button" data-spin aria-pressed="true">Pause</button></div>'
             f'<ol class="vy-tr a on">{trA}</ol><ol class="vy-tr b">{trB}</ol><p class="k">33⅓ RPM · recorded, mixed and mastered in analogue</p></div></div>')
    S.append(sec(slug, "album", "The album",
        '<div class="w">' + head("The album", "Pradeep Kumar's first original album.",
            "Eleven songs, recorded and mixed on analogue tape at The Lullabye Factory in Amsterdam, and released on vinyl as an independent record. Every copy carries a digital imprint: the same album, owned on the Internet Computer.") + vinyl +
        '<div class="ok-n rv"><div><b>≈ 1,000</b><span>copies sold as an independent release</span></div><div><b>11</b><span>songs, two sides</span></div><div><b>1</b><span>soulbound imprint per copy</span></div></div></div>'))

    S.append(sec(slug, "package", "Jacket &amp; packaging",
        '<div class="w">' + head("Jacket and packaging", "A gatefold you open like a book.",
            "A two-pocket gatefold jacket in 350 gsm board: Pradeep on the hills under the moon on the front, the track list in the sky on the back, the reflection of a pond across the inside. The record, the lyric sheet and the digital imprint card travel inside. "
            "Samanvii Digital Arts, who run India's first new vinyl pressing plant in decades, helped us print, press and package the records.") +
        '<div class="jk rv" data-jacket><div class="jk-v">' +
        f'<figure class="on" data-p="0">{im("v31/ok/jacket-front.webp", "Front")}</figure><figure data-p="1">{im("v31/ok/jacket-back.webp", "Back")}</figure><figure class="wide" data-p="2">{im("v31/ok/jacket-inner.webp", "Inside the gatefold")}</figure>'
        '</div><div class="jk-b vsel" data-sel><button type="button" data-k="0" aria-current="true">Front</button><button type="button" data-k="1">Back</button><button type="button" data-k="2">Inside</button></div></div>' +
        grid([("v31/ok/label-a.webp", "Centre label, Side A"), ("v31/ok/label-b.webp", "Centre label, Side B"), ("ok2/stk-sticker-front.webp", "Front sticker"), ("ok2/stk-open-from-this-side.webp", "Shipping sticker")], 4, "ok-pk") + "</div>"))

    card = (f'<div class="cd3 rv" data-card><div class="cd3-s"><div class="cd3-in">{im("v31/ok/card-in-right.webp", "Inside right: the recovery phrase")}</div>'
            f'<div class="cd3-leaf"><div class="f">{im("v31/ok/card-front.webp", "Card cover")}</div><div class="b">{im("v31/ok/card-in-left.webp", "Inside left: how to mint")}</div></div></div>'
            f'<div class="cd3-c"><button type="button" class="btn" data-open>Open the card</button><input type="range" min="0" max="100" value="0" aria-label="Open the card" data-fold></div></div>')
    S.append(sec(slug, "card", "The card",
        '<div class="w">' + head("The card, folded in half", "The manual travels with the record.",
            "When someone is ready to mint, they're holding the record, not reading a website. So every copy carries a card folded in half. Open it: five steps on the left, each with a picture of the screen and that copy's own key; on the right, space to write the recovery phrase, so the card becomes the safe place to keep it.") + card + "</div>"))

    S.append(sec(slug, "imprint", "Digital imprint",
        '<div class="w">' + head("Owning a digital imprint", "A licence to listen, not a coin to trade.",
            "The imprint is a soulbound token: once minted, it stays with the person who minted it and can't be sold or moved. That makes it proof that this listener owns this copy, and their key to the album anywhere, even far from a record player.") +
        steps([("Scan the card", "The QR code opens the portal. The 6-digit key is an equal second way in.", "ok/mintflow-2.webp", ""),
               ("Sign in with a passkey", "Internet Identity: a face, a fingerprint or a security key. No wallet app, no seed phrase.", "ok/mintflow-3.webp", ""),
               ("Create the identity", "One identity per listener, created in the flow.", "ok/mintflow-4.webp", ""),
               ("Enter the key", "This copy's key ties the record to this person.", "ok/mintflow-5.webp", ""),
               ("Mint", "One honest warning about the recovery phrase, then one button.", "ok/mintflow-6.webp", ""),
               ("Minted", "The imprint is yours, and the album opens.", "ok/mintflow-8.webp", ""),
               ("Keep it safe", "Set up the recovery phrase and write it inside the card.", "ok/mintflow-10.webp", "")], "ok-steps", "dk", "Minting") + "</div>"))

    S.append(sec(slug, "icp", "Why ICP",
        '<div class="w">' + head("Why the Internet Computer", "The whole site lives on-chain.",
            "We didn't build on an ordinary web host. osaikekkudho.com runs entirely on the Internet Computer: the pages, the minting logic and the records of who owns which copy all live in canisters on the network. Zaytrics built it with us from my designs.") +
        principles([("Ownership", "Records that outlast us", "The proof of ownership doesn't depend on our server, our company or any single platform staying online."),
                    ("Passkeys", "No crypto vocabulary", "Internet Identity signs people in with a passkey, so buyers never meet a wallet app or a seed phrase."),
                    ("One place", "Front end and back end together", "The site, the logic and the data are hosted in one system, with the music files on IPFS through Pinata."),
                    ("No fees", "Nothing to pay to mint", "On the Internet Computer the app pays for computation, not the user, so minting costs the listener nothing.")]) + "</div>"))

    S.append(sec(slug, "people", "To the world",
        '<div class="w">' + head("Taking it to people", "An album you hear together first.",
            "An independent record needs rooms, not ads. Listening sessions played the album start to finish, with each song's title projected in Tamil and English, and copies sold and minted on the spot. From there, records shipped across India and abroad.") +
        '<ol class="ls rv">' + "".join(f"<li><span>{d}</span><b>{p}</b></li>" for d, p in [
            ("12 Jul 2025", "Chennai · release session"), ("Jul 2025", "Bengaluru · Rams Musique"), ("Aug 2025", "Auroville · Aakar Foundation"),
            ("Aug 2025", "Canada"), ("Aug 2025", "Australia"), ("Sep 2025", "Singapore and Malaysia"), ("Mar 2026", "Nisarga · Corner Company"), ("Apr 2026", "Kannadi Cupboard · Vinyl and Brew")]) + "</ol>" +
        '<p class="k rv" style="margin:34px 0 4px">Song titles, as projected in the room</p>' +
        gallery([("ok2/proj-ta-osai-kekkudho.webp", "Osai Kekkudho"), ("ok2/proj-en-osai-kekkudho.webp", "Osai Kekkudho"), ("ok2/proj-ta-un-kanne.webp", "Un Kanne"), ("ok2/proj-en-un-kanne.webp", "Un Kanne"),
                 ("ok2/proj-ta-puratchi.webp", "Puratchi"), ("ok2/proj-en-puratchi.webp", "Puratchi"), ("ok2/proj-ta-ellame-nee.webp", "Ellame Nee"), ("ok2/proj-en-ellame-nee.webp", "Ellame Nee")], "ok-proj") +
        "</div>"))

    S.append(sec(slug, "site", "The website",
        '<div class="w">' + head("The website", "Designed end to end.",
            "I designed the whole site and its flows: the story of the album, the portal, the mint and the player.") +
        gallery([(f"ok2/site-{i}.webp", "") for i in range(1, 11)], "ok-site") +
        '<p class="ok-cr rv"><b>Credits on the jacket</b> Composed and performed by Pradeep Kumar · Engineered and mixed by Christoph Walter and Tim Van Heen · Recorded and mixed at The Lullabye Factory, Amsterdam · Vinyl mastered at Record Industry, Haarlem · Album art by Srihari · Packaging design by Ghana N.B · Album photography by Kirthana Devdas · Poorvaa Productions</p></div>'))
    return S


# ═════════════════════════════════ PRADEEP KUMAR LIVE ═════════════════════════════════

def pk_live(slug, show, sec_old, intro, head_old, credits, band, split, mosaic):
    S = []
    S.append(sec_old(slug, "brief", "Approach", intro(
        "Pradeep Kumar's live shows are built around the musicians, not around screens. We chose not to use LED walls. Each stage is made of painted panels, light and the band itself, so the room stays warm and the music stays in front. "
        "<em>I design a new stage for every show, and play live visuals where a show needs them.</em>",
        [("My part", "Stage design · panel art · live visuals · show artwork"), ("With", "Pradeep Kumar and the band · Poorvaa Productions"), ("Since", "May 2025"),
         ("Shows", "Bengaluru · Coimbatore · Singapore · Kuala Lumpur · Chennai · Europe tour"), ("Tools", "SketchUp · AutoCAD · Resolume · TouchOSC · Affinity · paint")])))
    S.append(sec_old(slug, "idea", "The idea", '<div class="w pad" style="padding-top:24px">' + '<div class="vpr">' + "".join(f'<div class="rv"><span>{a}</span><b>{b}</b><p>{c}</p></div>' for a, b, c in [
        ("01", "The artists first", "Every decision starts from where the musicians sit and how the audience sees them."),
        ("02", "Light does the work", "Panels are painted to take on the lighting colour, so one stage changes with every song."),
        ("03", "Made by hand", "Panels are painted, not printed, and built to be seen up close as well as from the back row."),
        ("04", "Made to travel", "Each stage is designed for the hall it's in, and for the road when the show moves.")]) + "</div></div>"))
    stops = [("01", "1 Nov 2025", "Bengaluru", "Prestige Centre for Performing Arts", "pk/blr-red.webp", "bengaluru"),
             ("02", "17 Jan 2026", "Coimbatore", "PSG Convention Centre", "pk/cbe-feed.webp", "coimbatore"),
             ("03", "11 Jul 2026", "Singapore", "Star Theatre", "pk/sg-art-1.webp", "singapore"),
             ("04", "Jul 2026", "Kuala Lumpur", "KLCC Plenary Hall", "pk/kl-front.webp", "kualalumpur"),
             ("05", "20 Sep 2026", "Chennai", "The Music Academy", "pk/chn-banner.webp", "chennai"),
             ("06", "Oct 2026", "Europe tour", "Five countries", "pk/eu-de-2.webp", "europe"),
             ("07", "31 Oct 2026", "PK Trio", "Amsterdam", "v31/at/atlas-dark.webp", "trio")]
    tour = '<div class="tour">' + "".join(
        f'<a class="stop rv" href="#{slug}" data-to="#{slug}-{sid}" style="--img:url(../img/{img_})"><span class="cd">{no}<span>{d}</span></span><span class="vn">{city}<span>{venue}</span></span></a>'
        for no, d, city, venue, img_, sid in stops) + "</div>"
    S.append(sec_old(slug, "shows", "The shows", '<div class="w pad" style="padding-bottom:40px">' + head_old("The shows", "Seven stops so far.", "Choose a show to go to it.") + "</div>" + tour))
    S.append(show(slug, "bengaluru", "Bengaluru", "01", "1 Nov 2025", "Bengaluru", "Prestige Centre for Performing Arts · Pradeep Kumar Unplugged",
        "pk/blr-red.webp", "Stage design · panel art · posters",
        "The first acoustic show: seven musicians and no harmonium yet. Six panels, each 6 × 3 ft, painted by hand with flowing loops and placed behind the band. Under the lights they turned red, blue and violet with the songs. The same line work carried into the posters.",
        [("pk/blr-painting.webp", "Painting the panels"), ("pk/blr-panels-up.webp", "All six, standing"), ("pk/blr-model.webp", "SketchUp model"), ("pk/blr-stage-blue.webp", "Soundcheck"), ("pk/blr-poster.webp", "Poster")]))
    S.append(show(slug, "coimbatore", "Coimbatore", "02", "17 Jan 2026", "Coimbatore", "PSG Convention Centre",
        "pk/cbe-feed.webp", "Live visuals · posters and band introductions",
        "Phase Four Architects designed this stage. My part was the image behind the band: ISF shaders mixed live in Resolume with a camera feed, so the audience saw faces and hands up close inside the visuals. I also made the posters, standees and band introductions.",
        [("pk/cbe-lit.webp", "The hall, lit"), ("pk/cbe-kalyani.webp", "Kalyani Nair"), ("pk/cbe-laxman.webp", "Laxman Arvind"), ("pk/cbe-rahul.webp", "Rahul Vanamali"), ("pk/cbe-poster.webp", "Poster")]))
    S.append(show(slug, "singapore", "Singapore", "03", "11 Jul 2026", "Singapore", "Star Theatre · with 1st Bench Productions",
        "pk/sg-art-1.webp", "Stage design · panel art · drawings for the theatre",
        "Seven panels in dense CMYK line art, which also became the look of the campaign. The theatre received a full drawing set: plan, elevations and a lighting plot.",
        [("pk/sg-elev.webp", "Seven panels, elevation"), ("pk/sg-iso.webp", "Stage model"), ("pk/sg-art-2.webp", "Panel art"), ("pk/sg-poster.webp", "Poster"), ("pk/sg-intro.webp", "Artist introduction")]))
    S.append(show(slug, "kualalumpur", "Kuala Lumpur", "04", "Jul 2026", "Kuala Lumpur", "KLCC Plenary Hall",
        "pk/kl-plot.webp", "Stage design for the orchestra and band",
        "A full orchestra shared the stage with the band. I worked out the risers and sections so every player could see the conductor and Pradeep, and tested several layouts in 3D before we chose one.",
        [("pk/kl-front.webp", "Front view"), ("pk/kl-risers.webp", "Riser sizes"), ("pk/kl-front2.webp", "Another option"), ("pk/kul-opt1.webp", "First option")], light=True))
    S.append(show(slug, "chennai", "Chennai", "05", "20 Sep 2026", "Chennai", "The Music Academy · An Eclectic Ensemble Experience",
        "pk/chn-banner.webp", "Stage design · panel art · signage",
        "Nine panels, 0.9 × 1.8 m, painted in acrylic on Gada cloth and lit from behind by a batten light under each one. The instrument drawings from the panels carried into the posters, lanyards and seating signs. The camera desk ran on Standby, my cue software.",
        [("pk/chn-front.webp", "Stage plot"), ("pk/chn-top.webp", "From above"), ("pk/chn-poster.webp", "Poster"), ("pk/chn-lanyard.webp", "Lanyard")]))
    S.append(sec_old(slug, "europe", "Europe tour",
        band("pk/eu-de-2.webp", '<div class="rv"><span class="lbl">Show 06 · October 2026</span><h3>Europe tour</h3><p class="venue">Switzerland · France · Germany · Ireland · Netherlands</p>'
             '<p class="did">Stage design for the tour · panel art · tour artwork</p>'
             '<p class="t">The panels had to travel by plane and by road, so I redesigned the frames: each one is six hinged 0.9 m pieces that fold into one bundle and lock together on site. '
             'We built and tested everything in Chennai, so the stage looked the same every night instead of depending on what each city could rent. For Europe I painted a forest.</p></div>')
        + split("pk/eur-painting-3.webp", head_old("Made to travel", "Six pieces, one bundle.", "A 5.4 m frame folds down to a 0.9 m bundle.")
            + '<div class="fold rv" data-fold aria-hidden="true">' + "".join(f'<i style="--k:{k}"></i>' for k in range(6)) + '</div><div class="fold-cap"><span>5.4 m frame</span><span>→ 0.9 m bundle</span></div>', flip=True)
        + mosaic([("pk/eu-ch-2.webp", "Switzerland", ""), ("pk/eu-de-1.webp", "Germany, soundcheck", ""), ("pk/eu-concert.webp", "Germany, 17 Oct", ""), ("pk/eu-de-3.webp", "Forest panels", ""), ("pk/eu-painting.webp", "Painting the forest", ""), ("pk/eu-poster.webp", "Tour poster", "")])))
    S.append(sec_old(slug, "trio", "PK Trio",
        '<div class="w pad">' + head_old("Show 07 · 31 Oct 2026 · Amsterdam", "PK Trio.", "The last show of the tour was the trio, and I went back to live visuals. I played Atlas, my live visual instrument, from an iPad, with the trio's own hand-drawn marks and title.") +
        '<div class="trio rv"><figure>' + im("v31/at/atlas-dark.webp", "The PK Trio sprite sheet") + '<figcaption>The PK Trio sheet: sixteen marks and the hand-lettered title.</figcaption></figure>'
        '<figure class="tt">' + im("v31/at/trio-title.webp", "Pradeep Kumar Trio") + '</figure></div><p class="rv"><a class="btn ghost" href="#atlas">See Atlas</a></p></div>'))
    S.append(sec_old(slug, "thanks", "Thanks", '<div class="w pad" style="padding-bottom:96px">' + head_old("Thank you", "Made with a lot of people.") + '<div style="height:28px"></div>'
        + credits([("Pradeep Kumar", ""), ("Kalyani Nair", ""), ("Ashwin Suresh", ""), ("Tapass Naresh", ""), ("Rithu Vysakh", ""), ("Rahul Vanamali", ""), ("Satyajeet Sanju", ""), ("Laxman Arvind", ""), ("Amrit Kishan", ""), ("Jhanu Chanthar", "")])
        + '<div style="height:20px"></div>' + credits([("Poorvaa Productions", "producer"), ("Phase Four Architects", "Coimbatore stage"), ("1st Bench Productions", "Singapore")]) + "</div>"))
    return S
