# Site architecture and build

## Pages (information architecture)
```
Home (#top)
├── Work (#work): one list, filters, label on every card
│   ├── Products:     PayDay · Osai Kekkudho · Breakthroughs · Handdy · Show Caller
│   ├── Case studies: Beacon Inc · OutReach
│   └── Projects:     PK Live · PK Final · Antano & Harini · Architecture
├── Playground (#playground): Play (shaders + from the shows) · Illustration · Posters · Covers & key art · Identity & print · Photography
├── About (#about): story, how I work, experience, tools, résumé, portfolio-PDF request
└── Résumé PDF: in the tab bar (CV↓), on Home, About and the end of every work page
Contact: a footer on every screen (email + Copy)
```
Every work page ends with "Next product/case study/project", "All work" and "Résumé".

## Home, top to bottom
1. Hero: interactive logo, name, "UI/UX & Experience Designer", "Art that works.", See work / Résumé.
2. Selected work: 4 big cards (`FEATURED`: PayDay, Beacon, Osai Kekkudho, Show Caller).
3. What I do: 3 doors (Product UI/UX · Live & real-time · Brand & visual), each opening Work pre-filtered.
4. More work: 4 small cards (`MORE`) + "All work (13)".
5. Timeline: roles and work, 2016 → now.
6. Worked with: marquee of names and logos.
7. Short About + résumé.
8. Footer.

## Templates
- **Product / Case study** (`cs.py`, v31): each page has its own shape. PayDay: overview → the system (data-flow map) → roles and access → four patterns → dated decision log → launch → outcome. Handdy: overview → redesign principles → the eight-module map → three people, three questions → timesheet iteration log → outcome. Breakthroughs: overview → the post format → nine modes (click-through switcher) → event day → before/after → wireframe notes → outcome. Osai Kekkudho: overview → Side A (the object) → Side B (the screen) → two roads → liner notes. Beacon: overview → before/after checkout → friction audit table → the site map → palette → handoff. Show Caller: a run sheet (Standby, Preset, Go 1–4, Clear), with a keycap map; Space steps to the next section. OutReach: overview → the gap and goals → two sides → structure → wireframes → outcome.
- **Project**: header → context in under 60 words + small fact strip → the work, big → credits → next. No invented process.

## Routing
One HTML page. Every screen is an `<article>` with an id; the URL hash opens it (`#work`, `#payday`, `#pk-live` …). A hash that names a section inside a page (`#pg-posters`, `#payday-run`) opens that page and scrolls to the section. Work pages slide in over Home; closing returns to the screen you came from, with the Work filter kept. Planned for GitHub: also export one real HTML file per work, for search engines and clean share previews.

## Folder
```
yaali-portfolio/
├── CLAUDE.md            instructions for Claude when this folder is open
├── README.md            setup and daily use
├── build/
│   ├── build.py         page shell, work list, labels, Home, Work, Playground, About, timeline, <head>/SEO
│   ├── cs.py            UX case-study template + PayDay, Handdy, Breakthroughs, Osai Kekkudho, Beacon, Show Caller, OutReach
│   ├── cases.py         helpers (img, fig, strip, mosaic, ledger, notes, intro, head, sec, band, split, scroller, flow)
│   │                    + content for PK Live, PK Final, Antano & Harini, Architecture
│   └── art.py           Playground art groups and shader names
├── site/                what gets published
│   ├── index.html       generated: full page (GitHub Pages and the claude.ai preview)
│   ├── page.html        generated: body only (older preview format)
│   └── assets/
│       ├── css/  app.css (base, hero, tabs) · case.css (work pages) · live.css (prototypes) · home.css (cards, Playground, themes) · site.css (v18+ structure, timeline, logos, Playground by medium) · cs.css (case-study template)
│       ├── js/   app.js (logo, tabs, routing, lightbox) · logo-grid.js · home.js (theme, shader stage, résumé download) · site.js (Work filters, copy email) · isf.js (shader player) · live.js (copy buttons, leftover prototype code) · pkfinal.js (PK Final instrument) · art.js (art lightbox) · cs.js (case-study pins)
│       ├── img/  one folder per work (pd, bc, ok, ok2, sc, or, hd, pk, rig, ah, id, cov, ph, arch, art, pg, logo)
│       ├── isf/  18 shader files (.fs)
│       └── Srihari-Ravisundar-Resume.pdf
├── docs/                these project docs
└── .github/workflows/pages.yml   publishes site/ to GitHub Pages
```

## Build
```
cd build
python3 build.py ../site
```
It prints `built 14` (the number of work pages). Python 3 only, no packages needed. Images: `.webp`, at most about 1600px wide (2400px for full-bleed). Make them with Pillow or ImageMagick.

## Where things are set (build.py)
| To change | Edit |
|---|---|
| A work's title, kind, year, accent, cover, one-liner, sections | its `shell(...)` call near the top of build.py |
| Product / Case study / Project label | `PRODUCT`, `STUDY`, `PROJ` |
| Work filters | `CAT` (product, live, brand, spaces) and `FILTERS` |
| Card role line and summary | `ROLE`, `SHORT` |
| Logos on cards and headers | `LOGO`; marquee logos `MLOGO` |
| Home picks | `FEATURED`, `MORE`, `DO`, `team` (Worked with) |
| Timeline | `ROLES`, `WORKT` |
| Playground art (sections, series, captions) | `build/art.py`: `SECTIONS`; shader names and lines: `SHADERS` |
| Playground "From the shows" | `LIVE` in build.py |
| Page title, description, search words, social preview, JSON-LD | `HEAD` |

## Add a new work
1. Put the images in `site/assets/img/<short-folder>/` as .webp.
2. A product or case study: write it in `cs.py` with `overview`, `problem`, `people`, `decision`/`decisions`, `process`, `outcome`; crop real elements into `img/cs-<folder>/`. A project: write it in `cases.py` with the helpers.
3. Add a `shell("slug", "Title", "Kind", "Year", "#accent", "folder/cover.webp", "One line.", content("slug"))` call in build.py.
4. Add the slug to `PRODUCT`, `STUDY` or `PROJ`, plus `CAT`, `ROLE`, `SHORT`, and optionally `LOGO`, `WORKT` (timeline) and `MOB`/`WEB`/`LIVE`.
5. Build, check desktop and phone, publish.

## Publish
- **Preview (private, claude.ai)**: artifact https://claude.ai/artifact/QeDBDyUN2S9Pyu1YyGUmxu. Republish `site/index.html` with the changed assets to that same artifact. It's shared "anyone with the link" and needs the `downloads` capability so the résumé button works inside the preview; keep that when republishing.
- **Live (GitHub Pages)**: push to the `main` branch of the GitHub repo. The included workflow publishes `site/`. The résumé link is a normal download there.
- Keep a copy of the folder on `D:\Yaali Studio\Portfolio Website\yaali-portfolio`.

## Known limits
- The claude.ai preview may block reading pixels from images, which is why `logo-grid.js` exists. Any new effect that reads image pixels needs the same kind of fallback.
- About 16 WebGL contexts per page is the browser limit. All shaders share one context through `isf.js`; never add a second WebGL context.
- .fig files can't be rendered here. Use PNG exports or the Figma connector.
