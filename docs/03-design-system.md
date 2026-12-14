# Design system — keep this look

The site is black, minimal and app-like. Colour comes only from the work itself: each project's images and its one accent colour. Everything else is black, off-white and grey.

## Colour tokens (`site/assets/css/app.css`, `:root`)
| Token | Value | Use |
|---|---|---|
| `--bg` | `#000` | Page background |
| `--s1` / `--s2` | `#0d0d0d` / `#161616` | Panels, image wells |
| `--fg` | `#f4f4f2` | Text |
| `--mid` | `#9a9a96` | Secondary text, labels |
| `--dim` | `#5c5c58` | Faint labels, counts |
| `--line` | `#222` | Hairlines and dividers |
| `--acc` | per project | Each work's one accent, set in `build.py` `shell(…, acc, …)` |

Availability dot: green. Card label "Product" / "Case study": white fill, black text. "Project": dark fill, grey text.

**Light theme**: the black/white switch in the tab bar inverts the whole page with a CSS filter and re-inverts images and video, so the work keeps its real colours. It's stored in `localStorage` as `yaali-theme`. Never hand-code light colours; check light mode after visual changes.

## Type
- **Inter Tight** (300–600) for everything readable: headings, body, buttons.
- **JetBrains Mono** (400–700) for labels, metadata, numbers, captions (`.k` class: 11px, uppercase, 0.14em tracking, `--mid`).
- **Raleway** is loaded only for the OutReach case study (its own brand type).
- Big titles: weight 500, tight tracking (−0.04 to −0.06em), line-height 0.86–1.05.
- Body: 16px / 1.6. Lead paragraphs: 17–22px.
- An earlier pixel/Silkscreen direction was dropped. Don't bring it back unless I ask.

## Layout
- Max width 1240px (`.wrap`), side gutter `max(20px, safe-area)`.
- Seamless and edge-to-edge: **no rounded corners in layout blocks** (`case.css` forces radius 0). Exceptions: phone mock-ups, the PK Final instrument, the pill-shaped tab bar, chips and buttons. Case-study pins are square too.
- No boxed frames around sections. Separate with space and 1px `--line` hairlines.
- Grids collapse to one column on phones. Lists people compare (Work, Selected work) stay as vertical grids on phones, never sideways scrollers.

## Components (names as in the code)
- **Floating tab bar** (`.tabs`): Home · Work · Playground · About · CV↓ · theme switch, with a white pill that springs to the active tab. Hidden inside a work page; a × button (`.c-close`) goes back.
- **Top-left mark** "YAALI" and top-right "● Taking on work".
- **Hero**: the interactive Yaali logo (`#logo` canvas): characters assemble into the drawing, hover dissolves it, a tap sends a shockwave, scrolling scatters it into characters, a few characters flicker. Under it: name (mono, spaced), role, "Art that works.", buttons "See work" and "Résumé PDF". `logo-grid.js` holds a pre-measured copy of the logo shape so it still draws when the browser blocks reading the image (as in the claude.ai preview).
- **Work card** (`.card`): cover image (16:10) with the work's white logo bottom-left if we have one, label chip, kind · year (mono), title, one-line summary, role. `.big` variant on Home.
- **Work page header** (`.c-cover`): full-bleed cover dimmed, label + kind, logo if any, title, one line, then a sticky section nav (`.c-nav`) with a progress line.
- **Fact strip / ledger** (`intro()` in `cases.py`): role, company/client, when, platforms, scope, built on, live link.
- **Notes** (`notes()`): numbered decisions or details. Use numbers only when it's a real sequence or list.
- **Media**: `mosaic` (row-packed gallery), `strip`, `band` (full-bleed image), `split` (image + text), `scroller` (a tall page you scroll inside a frame), `flow` (numbered screen sequence, scrolls sideways), lightbox on click.
- **Case-study template, v29 (current)** (`cs.py`, `cs.css`, `cs.js`): visual first. Overview (lede, facts, three highlight tiles that jump to their feature) → The challenge (+ who it's for) → The design: one feature per block, a headline and two lines beside a big composed shot (`stage()`: real UI pieces on the product's colour; `grid()`; `compare()` drag-to-compare) and a "Why it works" line → How it got there (`thumbs()` rows, maps) → Outcome. No numbered pins, no legends: every picture must make sense from its headline alone. On phones the composed pieces stack so they stay readable.
- **v28 template (replaced)** (`cs.py`, `cs.css`, `cs.js`): Overview (lede, "What makes it different", meta list) → The problem (two short paragraphs + a "How might we" line) → Who uses it (who · when · what they need, as hairline rows) → Design decisions → How it got there (process blocks: before/after `pair`, iteration strip `evo`, site maps) → Outcome (numbers only when real).
- **Decision** (`decision()`): a real element on a quiet stage (`specimen()`, light or dark stage), numbered square pins on the element, and beside it: number, title, Why, What I did, the pin notes, and the Principle (named heuristics: consistency, error prevention, visibility of status, recognition over recall, WCAG…). Hovering or tapping a pin or a note lights both. `wide` puts the text across the top and the element full width below.
- **Live demos**: PK Final instrument only. The old HTML rebuilds of product UI (Osai turntable and card, OutReach phone, PayDay pay run, Breakthroughs post) were removed in v28: show the real thing instead.
- **Timeline** (Home): roles as bars on a 2016→now axis, work placed on the years it ran, each linking to its page. On phones it becomes a list.
- **Playground**: Play (the playable ISF shader gallery with a full-screen stage, then visuals from the shows), then the art: Illustration, Posters, Covers & key art, Identity & print, Photography. Art is grouped into series or clients, each with a one-line note.
- **Art gallery** (`.aw`): justified rows built from each image's real proportions, so **nothing is ever cropped**. A series that fits one row fills the width. Every piece has a title and a mono meta line (who for · year · what). On phones it becomes two columns at natural heights. Tap opens a lightbox (`art.js`) with the caption, arrows, keys and swipe through the section.
- **Footer** on every screen: "Let's make something together", email as text with a Copy button.

## Motion
- Easing: `--ease: cubic-bezier(.22,.9,.22,1)`; springy UI (tab pill): `--spring: cubic-bezier(.2,1.3,.4,1)`.
- Sections reveal gently on scroll (`.rv` → `.in`). Content must still be readable if nothing animates.
- Work pages slide in like app screens.
- Respect `prefers-reduced-motion` everywhere.

## Shaders
- `isf.js` runs my ISF `.fs` files unchanged through one shared WebGL2 context, so many tiles can run at once; only visible tiles render.
- Single-pass ISF only. Multi-pass PK show shaders aren't supported.
- Use: Playground gallery and stage, Playground header. Not behind the Home hero, and not on product or case pages.
- Only shaders I confirm are mine get presented as mine.

## Logos
- White, single-colour PNGs with transparency in `assets/img/logo/` (payday, beacon, osai, handdy, poorvaa, zaytrics, ttn).
- To add one: get the cleanest source (SVG/PDF/large PNG), turn it into a white silhouette with transparency, trim it, keep it at most 160px tall, save as PNG.

## Don'ts
- No cream backgrounds, gradients as decoration, emoji, rounded cards everywhere, or stock illustrations.
- No numbered "01/02/03" decoration unless it's a real sequence.
- No fake mock-ups (phones on desks, laptops in cafés). Show the real screens.
