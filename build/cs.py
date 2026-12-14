"""Product case studies (v29). Visual first: a visitor should get each product from the headlines and
the pictures alone, in under a minute.
Overview (summary, facts, three highlights) → the challenge → the design, one feature at a time
(a big composed shot of the real UI, a headline, two lines, why it works) → how it got there → outcome."""

from cases import img
from art import wsize


def _sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="cs-s {cls}" id="{slug}-{sid}">{html}</section>')


# ── pictures ─────────────────────────────────────────────────────────────────

def stage(layers, tone="lt", pad=5):
    """A composed shot: real UI pieces laid out on the product's colour.
    layers: (src, alt, x, y, w[, cls]) in units of a stage 100 wide; height follows each image's real ratio.
    On phones the pieces stack instead, so they stay readable."""
    L, H = [], 0
    for la in layers:
        src, alt, x, y, w = la[:5]; cls = la[5] if len(la) > 5 else ""
        iw, ih = wsize(src); h = w * ih / iw
        L.append((src, alt, x, y, w, cls)); H = max(H, y + h)
    H += pad
    out = "".join(f'<figure class="lyr {c}" style="left:{x}%;top:{y / H * 100:.3f}%;width:{w}%">{img(s, a)}</figure>' for s, a, x, y, w, c in L)
    return f'<div class="stg t-{tone}" style="--ar:{100 / H:.4f}">{out}</div>'


def grid(items, cols, tone="lt"):
    """Several pieces of the same kind, side by side, each with a short label."""
    return (f'<div class="stg gst t-{tone}" style="--c:{cols}">' + "".join(
        f'<figure class="lyr">{img(s, t)}<figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>")


def compare(before, after, tone="lt", mw=None):
    """Drag to compare two versions of the same thing."""
    (bs, bt), (as_, at) = before, after
    w, h = wsize(bs)
    st = f";--mw:{mw}px" if mw else ""
    return (f'<div class="stg cmpw t-{tone}"><div class="cmp" style="--ar:{w / h:.4f}{st}" data-cmp>'
            f'{img(bs, bt)}<div class="cmp-b">{img(as_, at)}</div><span class="cmp-h" aria-hidden="true"></span>'
            f'<span class="cmp-l">Before</span><span class="cmp-r">After</span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="Drag to compare {bt} and {at}"></div>'
            f'<p class="cmp-tip">Drag to compare · {bt} → {at}</p></div>')


def thumbs(items, cols, tone="lt"):
    """A row of small pictures for the process: iterations, slides, options."""
    return (f'<div class="thm rv" style="--c:{cols}">' + "".join(
        f'<figure class="t-{tone}"><div class="thm-i">{img(s, t)}</div><figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>")


# ── sections ─────────────────────────────────────────────────────────────────

def overview(slug, lede, rows, highlights, tone):
    meta = '<dl class="gl-meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"
    hl = '<div class="hl">' + "".join(
        f'<a class="hl-i rv" href="#{slug}" data-to="#{slug}-{fid}"><span class="hl-im t-{tone}">{img(s, t)}</span><b>{t}</b><span>{d}</span></a>'
        for s, t, d, fid in highlights) + "</div>"
    return _sec(slug, "overview", "Overview",
        f'<div class="w gl"><p class="gl-lede rv">{lede}</p><div class="rv">{meta}</div></div>'
        f'<div class="w"><p class="k hl-k rv">Highlights</p>{hl}</div>')


def challenge(slug, title, text, who):
    w = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in who)
    return _sec(slug, "challenge", "Challenge",
        f'<div class="w chl"><div class="rv"><span class="lbl">The challenge</span><h3>{title}</h3></div>'
        f'<div class="chl-b rv"><p>{text}</p><div><span class="k">Who it\'s for</span><ul class="chl-w">{w}</ul></div></div></div>')


def feature(slug, fid, n, title, text, why, visual, split=False):
    tx = (f'<div class="cf-h"><span class="cf-n">{n:02d}</span><h3>{title}</h3></div>'
          f'<div class="cf-p"><p>{text}</p><p class="cf-why"><b>Why it works</b>{why}</p></div>')
    if split:
        return f'<article class="cf sp" id="{slug}-{fid}"><div class="w cf-sp"><div class="cf-tx rv">{tx}</div><div class="cf-v rv">{visual}</div></div></article>'
    return f'<article class="cf" id="{slug}-{fid}"><div class="w cf-tx rv">{tx}</div><div class="w cf-v rv">{visual}</div></article>'


def design(slug, title, feats):
    return _sec(slug, "design", "Design",
        f'<div class="w ds-h rv"><span class="lbl">The design</span><h3>{title}</h3></div>{"".join(feats)}')


def process(slug, title, blocks):
    b = "".join(f'<div class="pr-b"><div class="pr-h rv"><b>{h}</b><p>{t}</p></div>{x}</div>' for h, t, x in blocks)
    return _sec(slug, "process", "Process", f'<div class="w pr"><div class="rv"><span class="lbl">How it got there</span><h3>{title}</h3></div>{b}</div>')


def outcome(slug, title, text, nums=(), extra=""):
    nr = ('<div class="oc-n rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>") if nums else ""
    return _sec(slug, "outcome", "Outcome", f'<div class="w oc"><div class="rv"><span class="lbl">Outcome</span><h3>{title}</h3><p class="t">{text}</p></div>{nr}{extra}</div>')


# ───────────────────────── PAYDAY ─────────────────────────

def payday(slug):
    t = "lt"
    F = [
        feature(slug, "pattern", 1, "Fifteen modules, one pattern.",
            "Every setup module shares the same list, the same add, edit and view, and the same delete, so learning Grades means you already know Jobs. "
            "Each record carries the dates it's valid for and whether it's global or for specific business units, chosen as it's created.",
            "Admins learn the screen once, and records change on dates the way payroll really does.",
            stage([("cs-pd/nav.webp", "PayDay sidebar, grouped into Overview, Management and Service", 3, 4, 15, "nr"),
                   ("cs-pd/grades.webp", "The Grades list with effective dates and status", 21, 8, 60),
                   ("cs-pd/add-grade.webp", "Add New Grade with dates, business units and status", 71, 22, 26)], t)),
        feature(slug, "delete", 2, "Deletes that explain themselves.",
            "A record that's still in use can't be deleted. The dialog says why in plain words and offers Take Me There, which opens the place that uses it. "
            "When it is safe, a second dialog asks you to confirm and says it can't be undone.",
            "It prevents the error, and gives a way forward instead of a dead end.",
            stage([("cs-pd/delete-blocked.webp", "Grade cannot be deleted as it is in use, with Take Me There", 8, 7, 46),
                   ("cs-pd/delete-confirm.webp", "Delete Grade confirmation", 48, 40, 44)], t)),
        feature(slug, "tables", 3, "Long lists that stay readable.",
            "Pick the columns you need, filter beside search, see long values on hover and find edit and delete in each row's menu. A toast confirms every change. "
            "The same table carried into the live app, with status tabs that show their counts.",
            "People scanning hundreds of rows see only what they asked for, and always know what just happened.",
            stage([("cs-pd/table-controls.webp", "Table with column picker, filters, hover list, row menu and a toast", 4, 5, 70),
                   ("cs-pd/status-tabs.webp", "Loans and advances header in the live app with status tabs", 40, 46, 56)], t)),
        feature(slug, "due", 4, "Start with what's due.",
            "The dashboard answers a payroll admin's first questions in order: which runs are due, how much money each one moves, and whose pay changed. "
            "The next payday sits above the calendar, with the six most common jobs one click away. The run itself is a stepper, because it can only happen in order.",
            "Status first, in the order people ask for it.",
            stage([("cs-pd/run-cards.webp", "Pay run cards: run type, status, money and headcount", 6, 6, 54),
                   ("cs-pd/payday-side.webp", "Recent actions and the next payday", 64, 4, 30)], t)),
    ]
    return [
        overview(slug,
            "Payroll for companies that already keep their people in basic HR software. PayDay sits beside that system, under the client's own brand. "
            "As senior designer at 4iApps I led a small design team from research and naming to the pay run, the setup modules and the design system.",
            [("Role", "Senior UI/UX designer · led a small design team"), ("Company", "4iApps"), ("When", "May 2024 – May 2025"),
             ("Platform", "Web app, white-label"), ("Status", "Live for B2B clients, in a customised format")],
            [("cs-pd/grades.webp", "One pattern, fifteen modules", "Learn Grades and you know Jobs.", "pattern"),
             ("cs-pd/delete-blocked.webp", "Deletes that explain themselves", "Blocked, with a way to fix it.", "delete"),
             ("cs-pd/run-cards.webp", "Start with what's due", "Runs, then money, then people.", "due")], t),
        challenge(slug, "Payroll is unforgiving, and every client brings its own rules.",
            "Before the first run, each client fills fifteen setup modules with records that depend on each other: legislations, grades, jobs, locations. "
            "Then the run must happen strictly in order and be signed off before anyone is paid. One wrong record or one skipped step means someone gets the wrong salary.",
            [("Payroll admin", "Sets everything up once, then runs payroll every month."), ("Finance manager", "Checks the money before it moves."),
             ("Analyst", "Reads payroll data and reports, and changes nothing."), ("Super admin", "Gives people roles, each with its own access.")]),
        design(slug, "Make it hard to get payroll wrong.", F),
        process(slug, "Research, workflows, then screens.", [
            ("Research before screens.", "I studied Darwinbox's app, 4iApps' own Oracle-based systems and other competitors, and mapped Darwinbox's whole menu before drawing ours. Every workflow and task flow was mapped in FigJam first.", ""),
            ("A stepper, after an accordion.", "On 14 October 2024 I drew the pay run both ways. The model is strictly sequential, so the stepper won. Version 2.4 was approved on 12 November 2024 with its task flow.", ""),
            ("The sign-in sells the product.", "PayDay is white-label, so the sign-in is the first thing a client's staff see. I drew nine options; the later ones show pieces of the real product beside the form.",
             thumbs([("cs-pd/login-1.webp", "Early: a card on shapes"), ("cs-pd/login-5.webp", "An illustration and one benefit"),
                     ("cs-pd/login-9a.webp", "Pieces of the real product"), ("cs-pd/login-9c.webp", "The same frame for sign-up")], 4, "dk"))]),
        outcome(slug, "Live, white-label, and still growing.",
            "PayDay's payroll is live for B2B clients in a customised format. I named it PayDay, drew its logo and designed a four-page sales brochure. "
            'It has since grown into a bigger HR suite at <a href="https://paydaysuite.com" target="_blank" rel="noopener">paydaysuite.com</a>; this page covers my work up to May 2025.',
            extra=thumbs([(f"pd/brochure-{i}.webp", n) for i, n in enumerate(["Brochure cover", "What PayDay does", "Modules", "Back cover"], 1)], 4, "dk")),
    ]


# ───────────────────────── HANDDY ─────────────────────────

def handdy(slug):
    t = "lt"
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    smap = '<div class="smap hd-map rv">' + "".join(f'<div class="sm-col"><b><i>{i+1:02d}</i>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div>"
    F = [
        feature(slug, "answer", 1, "The answer first, for you or your team.",
            "Every module has one Me / Team switch instead of separate pages. Insights opens on four big numbers: time worked, productive hours, unproductive hours and productivity, each with its change from last week.",
            "The answer is there before you read anything else.",
            stage([("cs-hd/switch.webp", "Insights with the Me / Team switch", 4, 7, 46), ("cs-hd/kpi.webp", "The four headline numbers", 4, 24, 92)], t)),
        feature(slug, "timesheet", 2, "A timesheet you read like a timeline.",
            "About ten versions of the week view. The first filled every block with colour, project, client and task. The final one uses a thin coloured edge for the kind of time, marks weekends Week Off and totals each day.",
            "Colour and position carry the type of time, so the week reads at a glance.",
            compare(("cs-hd/ts-v1.webp", "first version"), ("cs-hd/ts-final.webp", "final"), t, 900)),
        feature(slug, "shift", 3, "Late for whom?",
            "Who is working today measures each person against their own shift: day, evening or noon. Colour carries the status, and the word is always written beside it.",
            "It's fair to every shift, and it reads without colour too (WCAG 1.4.1).",
            stage([("cs-hd/working-status.webp", "Who is working today: on time, shift, start and status", 6, 6, 88)], t)),
        feature(slug, "rules", 4, "The company decides what counts as work.",
            "Admins mark every app and website as productive, unproductive, neutral or unclassified, per business unit. Settings fall into four plain groups, and individual settings override global ones.",
            "The rule behind every productivity number is in plain sight.",
            stage([("cs-hd/classification.webp", "Classifying apps and websites", 4, 6, 56), ("cs-hd/settings-ia.webp", "The four settings groups", 30, 37, 66)], t)),
    ]
    return [
        overview(slug,
            "Handdy records how a company's working day is spent: hours, attendance, apps and websites. Its tracker and mobile app collect the data, and the web app is where people read it. "
            "I redesigned the web app from top to bottom, from a sprawl of pages to eight clear modules.",
            [("Role", "UI/UX designer · full redesign of the web app"), ("Company", "Handdy"), ("When", "2024"), ("Platform", "Web app"), ("Status", "Live, with small updates since")],
            [("cs-hd/switch.webp", "Me or Team, one switch", "One screen, two points of view.", "answer"),
             ("cs-hd/ts-final.webp", "A timesheet like a timeline", "Ten rounds to make it quiet.", "timesheet"),
             ("cs-hd/working-status.webp", "Late for whom?", "Measured against your own shift.", "shift")], t),
        challenge(slug, "Too many pages, and the answer buried in each one.",
            "The old app had grown page by page with no order to it. People came for one thing, like this week's hours or who's late today, and had to hunt for it. The data was dense and shown small, so nothing stood out.",
            [("Employee", "Checks their own day and week."), ("Team manager", "Looks across a team: who's in, and where the hours went."), ("Admin", "Sets the rules: leave, settings, what counts as work.")]),
        design(slug, "Get to the answer, then the detail.", F),
        process(slug, "Order first, then about ten timesheets.", [
            ("Eight modules in one sidebar.", "Every feature got a place. Inside a module, its pages sit as tabs with one filter bar for team, person, time zone and dates.", smap),
            ("The timesheet, round by round.", "Each round took something away.",
             thumbs([("cs-hd/ts-v1.webp", "Every block filled"), ("cs-hd/ts-v2.webp", "A coloured edge, Week Off, totals"), ("cs-hd/ts-v3.webp", "A lighter grid"), ("cs-hd/ts-final.webp", "Final")], 4, t)),
            ("The month at a glance.", "The same blocks, folded into a month.", f'<div class="rv">{stage([("cs-hd/ts-month.webp", "Timesheet month view", 4, 5, 92)], t)}</div>')]),
        outcome(slug, "Live, on this design.", "Handdy runs on this redesign today, with small updates since. Names and client names are kept off this page."),
    ]


# ───────────────────────── BREAKTHROUGHS ─────────────────────────

def breakthroughs(slug):
    t = "dk"
    mods = [("locked", "Locked"), ("support", "Journey Support"), ("preparation", "Preparation"), ("installation", "Installation Event"), ("event", "Event"),
            ("integration", "Integration"), ("investment", "Investment"), ("performance", "Performance"), ("defaulted", "Defaulted")]
    F = [
        feature(slug, "modes", 1, "The home follows the programme.",
            "I worked out nine modes that follow a participant from Locked to Performance. A chip under the header names the current mode, and the top of the home changes with it: "
            "a support call to book, the next event to RSVP for, a welcome to the arena, a congratulations and a playlist afterwards.",
            "There's always one next thing to do, and nobody has to dig for it.",
            grid([(f"cs-bt/m-{k}.webp", n) for k, n in mods], 3, "lt")),
        feature(slug, "before", 2, "From a feed with a button to a home built around you.",
            "The earlier home put a Preparation Mode button in the corner of a feed. In v3 the mode lives in the header, with a walk-in clinic chip when you need it, and the RSVP cards sit in the feed.",
            "The app says where you are without being asked.",
            compare(("cs-bt/v1-home.webp", "earlier home"), ("cs-bt/v3-home.webp", "v3, live"), t, 380)),
        feature(slug, "rsvp", 3, "Answer once, change your mind later.",
            "Upcoming programmes sit on the home as cards, each asking one question: are you coming? Programmes in several cities list each city with its dates, plus Not attending any. "
            "Once answered, the card says so and offers Revert choice. A note says the dates may still move.",
            "One question at a time, and nothing is final.",
            stage([("cs-bt/rsvp.webp", "Plan Your Journey Ahead cards", 24, 4, 52, "ph")], t), split=True),
        feature(slug, "queue", 4, "Your place in the queue, on your phone.",
            "On diagnostics days your stage card turns into a token and a queue position. A notification says when your session starts and to come rested. If you miss your turn, you stay at the top of the queue.",
            "People can wait anywhere, instead of crowding the desk.",
            stage([("cs-bt/queue.webp", "Ready For Consultation with queue position 12", 6, 8, 50), ("cs-bt/lock-notify.webp", "The notification", 44, 44, 52)], t)),
        feature(slug, "post", 5, "A post with a shape.",
            "The app is named after its main post. A breakthrough has two parts, the old pattern and the new behaviour, so every post is a small before and after in the participant's own words.",
            "The prompt does half the writing, so more people share.",
            stage([("cs-bt/post-pattern.webp", "A breakthrough post: old pattern, new behaviour", 8, 8, 84)], t), split=True),
    ]
    return [
        overview(slug,
            "Breakthroughs is the app for people on Antano &amp; Harini's programmes: a feed where participants share what changed for them, and a guide through each programme, before, during and after the event. "
            "Version 3 is my redesign, and it's the app that's live today.",
            [("Role", "UI/UX designer · v3 redesign and prototypes"), ("Company", "Antano &amp; Harini"), ("When", "2022–24"), ("Platform", "Mobile app"), ("Status", "Live, with small updates since")],
            [("cs-bt/m-event.webp", "The home follows the programme", "Nine modes, one next step.", "modes"),
             ("cs-bt/rsvp.webp", "Answer once, change your mind", "RSVP cards with Revert choice.", "rsvp"),
             ("cs-bt/queue.webp", "Your place in the queue", "Wait anywhere, not at the desk.", "queue")], "lt"),
        challenge(slug, "The same person needs different things a month apart.",
            "A month before an event, a participant decides which city to attend and prepares. On the day, they need their stage and their place in the queue. Afterwards, they keep practising and share what changed. "
            "In the earlier home, today's task was somewhere inside a feed.",
            [("Participant", "Before, during and after a programme."), ("Event team", "Queue admins and specialists on the day."), ("Community", "Everyone on the programme, sharing in one feed.")]),
        design(slug, "One next thing, whatever the stage.", F),
        process(slug, "Thinking out loud on the wireframe.", [
            ("Performance mode, annotated.", "I wrote on the wireframe what each part was for: how much of the stage is left, a prompt when someone hasn't posted for a while, what's next to spark curiosity, and four metrics in one place.",
             f'<div class="rv">{stage([("cs-bt/tracker-wire.webp", "Annotated Performance mode wireframe", 20, 4, 60)], t)}</div>')]),
        outcome(slug, "v3 is the live app.", "Breakthroughs runs on this redesign today, with small updates since. Participants' photos and names are blurred or cropped out."),
    ]


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def osai(slug):
    t = "dk"
    F = [
        feature(slug, "card", 1, "The card is the manual.",
            "When someone is ready to mint, they're holding the record, not reading a website. So the steps are printed inside the card, next to that copy's own key, "
            "with space beside them to write down the recovery phrase. The card becomes the safe place to keep it.",
            "Help sits exactly where the task happens.",
            stage([("cs-ok/card-outside.webp", "Outside of the card, line art", 50, 33, 46), ("cs-ok/card-inside.webp", "Inside of the card: five steps, the key and the recovery phrase", 4, 5, 64)], t)),
        feature(slug, "portal", 2, "Two ways in, one honest warning.",
            "The portal asks for the card's QR code first and offers the 6-digit key as an equal second way. Sign-in uses a passkey, so there's no wallet app to install. "
            "The flow stops once to say what's at stake: save your recovery phrase. Then there's one button.",
            "Every buyer gets in, and the one real risk is said once, plainly.",
            stage([("cs-ok/portal-key.webp", "Scan the QR code or enter the 6-digit key", 5, 6, 30), ("cs-ok/mint-state.webp", "Mint your digital imprint, with the recovery phrase warning", 38, 12, 58)], t)),
        feature(slug, "player", 3, "It still plays like a record.",
            "The reward has to feel like what you bought. The player is a disc, the album art in motion, with a pause button and a scrubber. The record's page reads like a sleeve: token ID, soulbound token, full credits.",
            "The physical and the digital record feel like one object, and ownership is visible.",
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
        challenge(slug, "Web3 asks for things most music fans have never done.",
            "Owning something on a blockchain usually means a wallet app, a seed phrase and a lot of new words. Most people buying a vinyl have done none of that, and they're holding a record, not a phone. "
            "Behind one purchase sit two systems: Shopify sells and ships the record, and the Internet Computer site handles the licence.",
            [("The listener", "At home, record in hand, new to crypto."), ("Session guests", "Buying and minting at listening sessions."), ("The label", "Numbered editions it can trust.")]),
        design(slug, "Make it feel like scanning a ticket.", F),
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
        outcome(slug, "Edition 1 found its owners.",
            "By 25 September 2025, Edition 1 had sold 273 copies online and 167 at listening sessions. The sessions began on 12 July 2025 in Chennai, then Bengaluru and Auroville, with more in Chennai through April 2026.",
            nums=[("273", "copies online"), ("167", "at listening sessions"), ("12 Jul 2025", "first session, Chennai")],
            extra=thumbs([("ok/album-art.webp", "Album art"), ("ok/art-1.webp", "Campaign art"), ("ok/sessions.webp", "Listening sessions")], 3, t)),
    ]


# ───────────────────────── BEACON ─────────────────────────

def beacon(slug):
    t = "lt"
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    smap = '<div class="smap rv">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"
    F = [
        feature(slug, "name", 1, "The name and its ending, together.",
            "A company name needs a legal ending, and founders rarely know which ones exist. The name field has the designator right beside it, as a list to pick from, with entity type and state just above.",
            "A constraint instead of an error message later.",
            stage([("cs-bc/designator.webp", "Company name with the designator list open", 10, 6, 80)], t)),
        feature(slug, "agent", 2, "Explain it where it's asked.",
            "“Registered agent” stops people. Sending them to a help page mid-checkout loses them. So the step says what it is in one line, lists what to know in three ticks, then asks you to choose.",
            "Help in context, in plain words.",
            stage([("cs-bc/agent.webp", "Appoint your state-required Registered Agent", 6, 6, 88)], t)),
        feature(slug, "reuse", 3, "Reuse what they gave, keep the cost in view.",
            "The address on record is a choice of three, two of them already filled in. Add-ons are a short list with one Add each, and the order summary with its running total sits beside every step.",
            "Less typing, fewer mistakes, and no surprise at the end.",
            stage([("cs-bc/address-record.webp", "Address you want on record with the state", 4, 6, 64), ("cs-bc/addons.webp", "Additional offers and the order summary", 58, 22, 38)], t)),
    ]
    return [
        overview(slug,
            "Beacon helps people in the US form a company online. Starting from a website template, I made it their own, mapped the whole site and designed the formation module: the forms people fill in after they buy.",
            [("Role", "UI/UX designer · freelance"), ("Client", "Beacon Inc"), ("When", "May – June 2025"), ("Scope", "Website UI · information architecture · formation module"),
             ("Delivered", "Figma file, design-decisions PDF, handoff notes")],
            [("cs-bc/designator.webp", "Name and ending together", "Pick the legal ending, don't guess it.", "name"),
             ("cs-bc/agent.webp", "Explained where it's asked", "No help page mid-checkout.", "agent"),
             ("cs-bc/address-record.webp", "Reuse what they gave", "Three choices, two already filled.", "reuse")], t),
        challenge(slug, "Legal vocabulary, right at the moment of paying.",
            "Forming a company asks for things most founders have never heard of: a designator, a registered agent, an address on record with the state. The first version of the checkout put all of it into four steps on one card, with a long list of offers beside it.",
            [("First-time founder", "Needs each choice explained without leaving the form."), ("Busy owner", "Knows what they want and wants to finish fast.")]),
        design(slug, "One legal question at a time.", F),
        process(slug, "Map, palette, then the forms.", [
            ("The checkout, before and after.", "Version 1 put four steps on one card. Version 2 asks one thing per step and keeps the summary beside it.",
             thumbs([("cs-bc/v1-checkout.webp", "Before: four steps on one card"), ("cs-bc/address-record.webp", "After: one question per step")], 2, t)),
            ("Every page, mapped first.", "Thirty-plus pages in four menu sections. Guides are grouped by where the founder is: planning, growing or running the business.", smap),
            ("A palette of their own.", "The hero in five colours, with entity type, state and Start My Business right in it.",
             thumbs([(f"cs-bc/hero-{i}.webp", f"Option {i+1}") for i in range(5)], 5, t))]),
        outcome(slug, "Handed over, page by page.", "Beacon got a Figma file for every page, a PDF explaining the design decisions, and handoff notes for development. The project ran in four phases over 2–3 weeks."),
    ]


# ───────────────────────── SHOW CALLER ─────────────────────────

def show_caller(slug):
    t = "dk"
    F = [
        feature(slug, "glance", 1, "Now, next, who.",
            "The top of the screen shows only the current cue, the sound to listen for and the players to frame, at display size, with the next cue beside it. "
            "Below it, the cue list keeps every song, with director's notes opening only on the live cue.",
            "The one thing that matters is readable in about a second.",
            stage([("cs-sc/live-head.webp", "Caller view: the live cue, timer, next cue and GO", 3, 5, 94), ("cs-sc/rows.webp", "The cue list with song headers and director notes", 10, 24, 80)], t)),
        feature(slug, "hold", 2, "Hold is a state, not a note.",
            "When the band loops a section, one key turns the cue yellow and tells the director to hold the shot. It clears itself when the cue moves on, so a stale hold can't exist.",
            "The mode is impossible to miss, and impossible to forget to undo.",
            compare(("cs-sc/live-head.webp", "running"), ("cs-sc/vamp-head.webp", "holding"), t)),
        feature(slug, "plot", 3, "Point at the person.",
            "Names are slow to read, and the director thinks in positions. The stage plot lights the players the current cue calls and outlines the ones the next cue will call. It can pop out onto a second screen for the director.",
            "Show where, instead of making people translate a name.",
            stage([("cs-sc/plot.webp", "Stage plot with the called and on-deck players", 6, 5, 88)], t), split=True),
        feature(slug, "safe", 4, "One wrong keypress is a missed shot.",
            "Space is GO and can't fire twice. Keys stand down while you're typing. L locks the show so nothing can be edited mid-set, and ? shows every shortcut. "
            "Close the laptop and the playhead, timers and hold all come back.",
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
        challenge(slug, "About a second to read, while listening.",
            "The spotter listens to the band and watches the director, and glances at the screen for about a second. In that second they need what's happening now, what's next and who to frame. "
            "Songs don't always go to plan, and a wrong keypress is a shot nobody gets back.",
            [("Spotter", "Calls the shots, eyes mostly off the screen."), ("Camera director", "Needs the call early, with the right player named."), ("Show writer", "Writes hundreds of cues and fixes them between songs.")]),
        design(slug, "Read it in a second, drive it with one key.", F),
        process(slug, "A cue list you can shape.", [
            ("Your own columns.", "Section, ear trigger and targets are built in, because the transport reads them. Camera, shot, lighting and hold are columns you can add, rename, reorder or hide.", ""),
            ("One operator, by design.", "With no network there's no sync between devices. That's deliberate, for reliability: two spotters would need two show files.", "")]),
        outcome(slug, "The Ireland show ran on it.", "We built and ran the Ireland show in Show Caller.",
            nums=[("285", "cues"), ("38", "songs"), ("8", "players"), ("0", "network needed")]),
    ]


# ───────────────────────── OUTREACH ─────────────────────────

def outreach(slug):
    t = "dk"
    F = [
        feature(slug, "home", 1, "Every emergency action, two taps from home.",
            "Four round buttons hold the whole app: home, news, volunteer and donate, and the menu. The home puts current news, emergency numbers and preventive tips on one screen, and the numbers are one tap to call.",
            "Big, close targets for a stressful moment, and calls work even when data doesn't.",
            stage([("cs-or/home.webp", "OutReach home", 8, 5, 26, "ph"), ("cs-or/dock.webp", "The dock", 42, 10, 40), ("cs-or/numbers.webp", "Emergency numbers", 42, 28, 52)], t)),
        feature(slug, "help", 2, "Wanting to help becomes a place and a time.",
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
        challenge(slug, "Help exists. Finding it is the hard part.",
            "In a disaster, risk information spreads slowly, and many people don't know what a disaster can do until it happens. Relief plans exist, and local people could add a faster channel if someone helped organise them. "
            "Apps like 112 India, Shakthi and the Red Cross tools each serve one group well.",
            [("People who need help", "Report it, find relief nearby, get clear instructions."), ("People who want to help", "Volunteer, donate or join a drive."), ("Everyone", "Often on a weak signal.")]),
        design(slug, "Both sides of a disaster, in one place.", F),
        process(slug, "Research, structure, then screens.", [
            ("What I set out to do.", "Core functions: news and updates, tips to get through it, a way to report and seek help through NGOs. Design goals: get people through safely, be there anytime, work without cellular data, keep information clear.", ""),
            ("Site map.", "Home branches into News, Seek Help and Volunteer / Donate.", f'<div class="rv">{stage([("or/sitemap.webp", "OutReach site map", 3, 4, 94)], t)}</div>'),
            ("Wireframes.", "Request, support and service, then news, articles, donate and maps.", f'<div class="rv">{stage([("or/wireframes.webp", "OutReach wireframes", 8, 4, 84)], t)}</div>')]),
        outcome(slug, "A concept, end to end.", "OutReach is a study: research, structure, wireframes and UI for a disaster-response app."),
    ]
