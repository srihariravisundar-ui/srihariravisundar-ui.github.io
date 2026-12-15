# CLAUDE.md — Yaali portfolio

Portfolio website of Srihari Ravisundar (Yaali), UI/UX & Experience Designer. Read `docs/` before changing anything. Start with `docs/02-brief-and-positioning.md`, `docs/03-design-system.md` and `docs/05-work-catalogue.md`.

## Build
```
cd build && python3 build.py ../site      # prints "built N"
```
- Live at https://srihariravisundar.com (GitHub Pages custom domain; DNS at Hostinger). The old srihariravisundar-ui.github.io address redirects there.
- Generated: `site/index.html` (full page) and `site/page.html` (body only). Never hand-edit them; edit `build/*.py` and `site/assets/**` instead.
- Content lives in `build/v31.py` (every work page except Architecture: each one has its own presentation, built from shared parts), `build/cases.py` (helpers, `show()` chapters, Architecture) and `build/art.py` (Playground art and shader names). `build/cs.py` is the older v30 template, no longer used. Site structure, labels, Home, Work, Playground, About, timeline and `<head>` are in `build/build.py`.
- CSS: `app.css` → `case.css` → `live.css` → `home.css` → `site.css` → `cs.css` → `v31.css` (load order matters; the work pages live in `v31.css`, scoped `.pg-<slug>`). JS: `v31.js` holds the selectors (steps, tabs, system map), pan/zoom maps, scroll-through pages, the page pieces (vinyl, folding card, IA sort, key demo, Atlas instrument) and the keyboard shortcuts, section rail and button motion.
- Pictures are real: rendered from the local .fig files (renderer kept in `_working/figr`: `node rend.js <unzipped fig> <out> id=name`, then `shot.py`), the print files or captures. New ones live in `site/assets/img/v31/<work>/`. Names of real people are hidden (`REDACT=names.txt`), participants' photos blurred (`BLURIMG=all,<keep hashes>`). Never show a whole screen when an element makes the point, and never rebuild a product's UI in HTML.

## Rules
- Keep the design: black, minimal, app-like, Inter Tight + JetBrains Mono, floating tab bar, no rounded corners in layout blocks, colour only from the work.
- Never invent facts about the work. Items marked *(confirm)* in `docs/05-work-catalogue.md` are unconfirmed. Ask Srihari.
- Labels: Product = shipped (PayDay, Osai Kekkudho, Breakthroughs, Handdy, Standby); Case study = in depth (Beacon, OutReach); Project = the rest (PK Live, Atlas, Antano & Harini, Architecture). Show Caller is now **Standby** (#standby) and PK Final is now **Atlas** (#atlas); old addresses redirect.
- Art (illustration, posters, covers, identities, photography) lives in Playground, in `build/art.py`. Never crop a piece; every piece gets a title and, where known, who it was for and the year.
- Copy: warm, plain, specific; follow `docs/06-writing-voice.md`. No job-seeking lines.
- Shaders: Playground only, through the shared `isf.js` context. Never a second WebGL context, never behind the Home hero.
- Anything that reads image pixels needs a fallback (see `logo-grid.js`), because the claude.ai preview can block canvas read-back.
- Images: .webp, quality 76–84, sized for their slot.
- Never open `D:\_PRIVATE…` or `Pradeep Kumar\00 Admin\Pradeep - ID & Tax Documents`. Never publish pricing, salaries, employee data, or Pann before its release.
- Feedback to Srihari: be highly critical, plain and short.

## Before publishing
Run the checklist in `docs/08-workflow.md`: build OK; no sideways scroll at 390px; logo works; filters work; light theme OK; no unconfirmed facts; no private material.
