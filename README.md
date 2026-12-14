# Yaali portfolio — setup and daily use

This folder is the whole portfolio: the site, the script that builds it, and the docs Claude needs to work on it with you.

```
yaali-portfolio/
├── README.md        ← you are here
├── CLAUDE.md        Claude reads this automatically when this folder is open in a Claude session
├── build/           the Python script that writes the site
├── site/            the website itself (open site/index.html to see it)
├── docs/            the project brief, design system, work catalogue and workflow
└── .github/         publishes site/ to GitHub Pages
```

---

## Part 1 · Put the folder in place (2 min)
1. Unzip `yaali-portfolio.zip` into `D:\Yaali Studio\Portfolio Website\`, so you get `D:\Yaali Studio\Portfolio Website\yaali-portfolio\`.
2. Double-click `site\index.html` to check the site opens in your browser. (Shaders and the résumé download work best from a web server or GitHub Pages; everything else works from the file.)

## Part 2 · Create the Claude Project (5 min)
1. Go to **claude.ai → Projects → Create project**. Name it **Yaali Portfolio Website**.
2. Open **`docs/01-project-instructions.md`** and copy everything from "You are my design partner…" to the end. Paste it into the project's **Instructions** box. Save.
3. Under the project's **knowledge / files**, upload these from `docs/`:
   - `02-brief-and-positioning.md`
   - `03-design-system.md`
   - `04-site-architecture.md`
   - `05-work-catalogue.md`
   - `06-writing-voice.md`
   - `07-assets-and-privacy.md`
   - `08-workflow.md`
   - `09-roadmap-and-open-questions.md`
   - and `site/assets/Srihari-Ravisundar-Resume.pdf`
4. Optional: upload two or three screenshots of the current site (Home, a work page, phone view) so Claude can see the look without opening the files.

## Part 3 · Let Claude reach your files (each session)
Claude needs your files on the PC for anything beyond writing copy.
1. Open the **Claude desktop app** on your PC and start the chat from inside the project.
2. Link the chat to your computer when asked, and connect the folder `D:\Yaali Studio\Portfolio Website`. Add `D:\Clients`, `D:\Pradeep Kumar` or `Downloads` when a work needs them.
3. Claude can then read the source, build the site, look at your exports and save the results back here.

## Part 4 · Optional connectors (claude.ai → Settings → Connectors)
- **Figma**: lets Claude read frames straight from your Figma files (by link), so you don't have to export PNGs. Strongly recommended: most of your product screens are in Figma.
- **GitHub**: lets Claude push updates to the live site.

## Part 5 · Put the site online with GitHub Pages (10 min, once)
1. Make a GitHub account if needed. Create a new repository, e.g. `yaali-portfolio` (public).
2. Upload the contents of this folder to it: drag and drop on github.com, or use GitHub Desktop (easier), then commit to `main`.
3. In the repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**. The workflow in `.github/workflows/pages.yml` publishes `site/` on every push to `main`.
4. Your site appears at `https://<your-username>.github.io/yaali-portfolio/`. For a custom domain (e.g. `yaali.studio`), add it under Settings → Pages.
5. Before going live, finish the pre-publish checklist in `docs/08-workflow.md`.

---

## Daily use
Start a chat in the project and say what you want. Examples (more in `docs/08-workflow.md`):
- "Review **PayDay** with me. Follow 08-workflow session A. Be critical."
- "New files are in `_inbox\handdy`. Look through them and put the best ones on the page."
- "Check the site on phone and desktop and list what's broken, worst first."
- "Ship it to GitHub."

**Rebuild the site yourself** (optional; needs Python 3):
```
cd "D:\Yaali Studio\Portfolio Website\yaali-portfolio\build"
python build.py ..\site
```

**Private preview**: https://claude.ai/artifact/QeDBDyUN2S9Pyu1YyGUmxu (version 22 at handover). Ask Claude to republish it after changes.

## Golden rules
1. Never publish a fact you haven't confirmed (numbers, roles, permissions).
2. Keep the look (see `docs/03-design-system.md`); change it on purpose, not by accident.
3. Product screens beat descriptions: export from Figma at 2x into `_inbox\<work>`.
4. Keep `docs/05-work-catalogue.md` up to date, and re-upload it to the project when it changes.
5. Never touch `D:\_PRIVATE…` or the ID & Tax folder.
