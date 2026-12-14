# How we work — usage patterns and checklists

## Before each session
1. Open the Claude desktop app on my PC and start the chat inside the **Yaali Portfolio** project.
2. Link the chat to my computer and connect `D:\Yaali Studio\Portfolio Website` (plus `D:\Clients`, `D:\Pradeep Kumar`, `Downloads` when that work needs them).
3. Say which kind of session it is (below).

## Session types and what to say

### A. Review one work ("Let's do PayDay")
Claude should:
1. Read that work's entry in `05-work-catalogue.md` and the current page text.
2. Show what the page says now, section by section, and say plainly what's weak.
3. Ask me short, specific questions (facts, my role, numbers, files).
4. Tell me exactly which files to export and where to put them.
5. Rewrite the page, rebuild, check it, publish the preview, and update `05-work-catalogue.md` with the confirmed facts.

### B. Add new material ("I put the Handdy exports in _inbox\handdy")
Claude should list what arrived, make a contact sheet to look through, pick the strongest screens, turn them into .webp, place them in the page and in Playground (Mobile or Web), then rebuild and publish.

### C. Design change ("Make the Work cards bigger on phones")
Claude should restate the change in one line, make it in the right CSS file, check desktop and phone in both themes, then publish.

### D. Add a whole new work ("Add the metroidvania")
Follow "Add a new work" in `04-site-architecture.md`; decide the label (Product / Case study / Project) together first.

### E. Publish live ("Ship it to GitHub")
Run the pre-publish checklist below, then commit and push. The GitHub workflow publishes `site/`.

## Copy-paste prompts
- "Review **[work]** with me. Follow 08-workflow session A. Be critical."
- "New files are in `_inbox\[work]`. Look through them and put the best ones on the page."
- "Check the site on phone and desktop and list everything that looks broken or weak, worst first."
- "Write the **[section]** of **[work]** from these notes: …"
- "What should I export from Figma for **[work]**? List frame names and the folder."
- "Update the timeline / Worked with / Home picks: …"

## Pre-publish checklist
- [ ] `python3 build.py ../site` prints `built N` with no errors.
- [ ] No page scrolls sideways at 390px wide; nothing is cut off; the tab bar doesn't cover buttons.
- [ ] The Home logo draws and reacts (hover, tap, scroll).
- [ ] Work filters and "Products & case studies only" work; every card opens its page; × goes back.
- [ ] Light theme: images keep their real colours and the text is readable.
- [ ] Every fact on changed pages is confirmed (no *(confirm)* items left in the copy).
- [ ] No private material (see `07-assets-and-privacy.md`).
- [ ] Images are .webp and not over-sized (no single image over about 600 KB unless full-bleed).
- [ ] The résumé button downloads the current PDF.
- [ ] Page title, description and social preview still make sense.

## Keeping the docs true
When a fact is confirmed or something changes, update the matching doc in the same session: facts go in `05-work-catalogue.md`, design rules in `03-design-system.md`, decisions in `02-brief-and-positioning.md`. Then re-upload the changed doc to the Claude Project's knowledge.
