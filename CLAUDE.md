# CLAUDE.md — Yaali portfolio

Portfolio website of Srihari Ravisundar (Yaali), UI/UX & Experience Designer. Read `docs/` before changing anything. Start with `docs/02-brief-and-positioning.md`, `docs/03-design-system.md` and `docs/05-work-catalogue.md`.

## Build
```
cd build && python3 build.py ../site      # prints "built N"
```
- Live at https://srihariravisundar.com (GitHub Pages custom domain; DNS at Hostinger). The old srihariravisundar-ui.github.io address redirects there.
- Generated: `site/index.html` (full page) and `site/page.html` (body only). Never hand-edit them; edit `build/*.py` and `site/assets/**` instead.
- Content lives in `build/cs.py` (the seven product and case-study pages; since v31 each has its own shape, no shared template), `build/cases.py` (helpers + the project pages) and `build/art.py` (Playground art and shader names). Site structure, labels, Home, Work, Playground, About, timeline and `<head>` are in `build/build.py`.
- CSS: `app.css` → `case.css` → `live.css` → `home.css` → `site.css` → `cs.css` (load order matters; case-study styles live in `cs.css`, other overrides in `site.css`).
- Case-study pictures are crops of real elements (`site/assets/img/cs-*`), rendered from the local .fig files or captured from the running app. Never show a whole screen when an element makes the point, and never rebuild a product's UI in HTML.

## Rules
- Keep the design: black, minimal, app-like, Inter Tight + JetBrains Mono, floating tab bar, no rounded corners in layout blocks, colour only from the work.
- Never invent facts about the work. Items marked *(confirm)* in `docs/05-work-catalogue.md` are unconfirmed. Ask Srihari.
- Labels: Product = shipped (PayDay, Osai Kekkudho, Breakthroughs, Handdy, Show Caller); Case study = in depth, not confirmed live (Beacon, OutReach); Project = the rest.
- Art (illustration, posters, covers, identities, photography) lives in Playground, in `build/art.py`. Never crop a piece; every piece gets a title and, where known, who it was for and the year.
- Copy: warm, plain, specific; follow `docs/06-writing-voice.md`. No job-seeking lines.
- Shaders: Playground only, through the shared `isf.js` context. Never a second WebGL context, never behind the Home hero.
- Anything that reads image pixels needs a fallback (see `logo-grid.js`), because the claude.ai preview can block canvas read-back.
- Images: .webp, quality 76–84, sized for their slot.
- Never open `D:\_PRIVATE…` or `Pradeep Kumar\00 Admin\Pradeep - ID & Tax Documents`. Never publish pricing, salaries, employee data, or Pann before its release.
- Feedback to Srihari: be highly critical, plain and short.

## Before publishing
Run the checklist in `docs/08-workflow.md`: build OK; no sideways scroll at 390px; logo works; filters work; light theme OK; no unconfirmed facts; no private material.

## Case-study pictures (v31)
- Every picture is whole: a whole screen, a whole region of a screen, or one element cut out with its own corners (transparent WebP). Never cut through a card, dialog or phone.
- Pictures get no site radius. Shadows are `drop-shadow` on the wrapper, so they follow the picture's shape. Phones get device corners baked in; a phone crop that stops mid-screen fades out at the bottom.
- Recipes for every picture are in the session scripts (`refine/make_*.py`): sources are the `.fig` renders (figx), the live captures in `img/pd`, `img/or/renders.webp` and the Show Caller captures.
- figx renderer fixes (Dec 2026): component-set property defaults, visibility kept when an instance is swapped, video fills drawn from a frame. Older renders had missing icons and stray "caption" text because of these.

## What the case pages say (from Srihari, 14 Dec 2026)
- Short design stories, not reports: a hero line with the design problem, two sentences on the product (informed by what's live today), one row of facts.
- Then 4–6 beats, each one design decision: a small label naming the kind of design (product thinking, UX, UI, usability, IA, brand), a big headline, one or two sentences, and the work shown big. His role is woven into the beats; no "My part" or role boxes.
- No sales figures, version numbers, review rounds or process logs. Click-throughs only where they help (modes, people, checkout steps).
- Every product's screens sit on one look: a rich gradient in the product's own colour.
