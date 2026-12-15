# Work catalogue — value and case-study plan for every work

How to read this: **Label** is what the card says. **Value** is how much the work helps with each audience (H/M/L): **UX** = product design and hiring managers, **Games** = game studio UI/UX, **Craft** = visual and community. **Plan** is the page the work should end up with. **Need** is what's still missing. Facts marked *(confirm)* are not confirmed yet; never publish them as fact.

Priority order for finishing pages: PayDay → Osai Kekkudho → Show Caller → Handdy (not 4iApps) → Breakthroughs → Beacon → PK Final → PK Live → OutReach → Antano & Harini → the rest.

---

## 1. PayDay (4iApps) — Product
- **15 Dec 2026**: never call it white-label on the site. It processes and runs payroll for any company, any size, and integrates with an existing system or runs on its own. Echo (4iApps design system) supplies the accessibility rules.
- **Facts**: White-label payroll SaaS. Built for companies that already had basic HCM software and needed payroll without moving to a full service platform, so it works beside the HCM they already use. Still white-labelled; the payroll is live for B2B clients in a customised format. Public site paydaysuite.com now sells a bigger HR suite ("Payday Suite"); our page covers work up to May 2025. May 2024 – May 2025. Senior UI/UX designer; led a small design team. Web, tablet, mobile *(no tablet/phone screens on hand yet)*. **I named the product and designed its logo.** Built on Minimal UI (minimals.cc), a paid MUI kit, with our own custom components; chosen because it was easy to use and customise and let us reuse templates. Also designed the 4-page sales brochure.
- **Research**: the Darwinbox app (full menu map in the FigJam), 4iApps' own Oracle-based systems, other competitor systems.
- **Roles and access (VER 2.0, "Roll Based Access Controls" page, for approval)**: Super Admin (full control of system, user accounts, settings), Admin (employee records, payroll processing, compliance), Finance Manager (financial transactions, payroll accuracy), Analyst (payroll data, reports, insights). Access model: application → functions → menu entries (full access / create / edit / delete / read only) → menus → roles (with request group and business group) → users (effective dates, security PIN, more than one role allowed). Screens: Users (role tabs, cards), user drawer (Overview / Menu Access), Add a new user, Request Access groups.
- **Pay run**: a highly sequential model, so it's step-based with several authorisations before submitting and running. Flows & Processes → pick a legislation → Retro Pay → Pay Run → Pre-payment → Approval → results as cards. Pre-payment shows the pay-out split by bank transfer, cheque and cash, with Rollback beside Request Authorization. Stepper chosen over accordion because the model is sequential. Dates: accordion vs stepper 14–15 Oct 2024; daily rounds 21–23 Oct; v2.2 and v2.3 11 Nov; v2.4 finalised and approved 12 Nov 2024. Prepayments v2.7, prototype 1 Jan 2025.
- **Confirmed 3 Dec 2026**: everything in PAYROLL VER 2.0 is my design. Names on all screens are made up. ECHO UI is my own design system for 4iApps in general, not for PayDay. payday-1..3 are demo screens I captured; not all were approved by my PM. OK to show some process, not all. Dashboard reasoning can be read from the screens.
- **Value**: UX **H** (the strongest proof of shipped product design and leadership) · Games L · Craft M.
- **Page now (preview v24, a UX case study, no live demo)**: Brief → The business (white-label beside an existing HCM; research; workflows; setup pattern) → Roles (4 roles, access levels, PIN) → The run (sequence diagram; stepper over accordion; check the money; country first) → Dashboard (why each number) + records → How we worked (pipeline + dates) → System → Launch (name, logo, brochure) → Outcome (still white-label, live for B2B).
- **Have**: Figma files on the 4iApps team: PAYROLL VER 2.0 (owned by "Product Team"; the Figma connector can't read it without edit access), PAYROLL PRODUCT VER 1.0 (master-data setup, 9 login options), PAYROLL PRODUCT DESIGN SYSTEM (ECHO UI), FigJam "4iApps Payroll Product Development" (workflows, Darwinbox IA, name ideas), dashboard wireframe, PAYROLL - ROUGHWORK. Site images: `img/pd/payday-1..3`, `img/pd/brochure-1..4`, logo.
- **Need**: which of payday-1..3 my PM approved; team size; any numbers or client feedback; tablet/phone screens; "PayDay" or "Payday"; "what I'd do next". Optional exports (PNG 2x to `_inbox\payday\figma`): accordion vs stepper (15 Oct 2024), task flow v2.4, Users / Menu Access screens.

## 2. Osai Kekkudho (Pradeep Kumar / Poorvaa) — Product
- **15 Dec 2026**: Pradeep Kumar's first original album; close to 1,000 copies sold as an independent artist; Samanvii Digital Arts helped print, press and package; Zaytrics built the ICP site from Srihari's designs; ICP hosts front end and back end. Track list (back sleeve): Side A 1 Osai Kekkudho, 2 Un Kanne, 3 Munnala Pona, 4 Ottam Nikkavilla, 5 Nagarum Nilave; Side B 6 Puratchi, 7 Ei, 8 Ellame Nee, 9 Enna Marandhene, 10 Podhum, 11 Veliya Kizhichu. Jacket credits: album art Srihari, packaging design Ghana N.B, photography Kirthana Devdas, recorded and mixed at The Lullabye Factory (Amsterdam), vinyl mastered and pressed at Record Industry (Haarlem).
- **Facts**: Pradeep Kumar's album on vinyl. Each copy has a card with a QR code and a 6-digit key that mints its owner a "digital imprint" (a listening licence, not resellable) on the Internet Computer, signing in with Internet Identity passkeys. osaikekkudho.com is ICP-hosted with files on Pinata/IPFS; the sale happens on Poorvaa's Shopify. The site was built by Zaytricks/Zaytrics *(confirm spelling)*. Listening sessions from 12 Jul 2025 (Chennai release, Bengaluru at Rams Musique Jul 2025, Aakar Foundation Aug 2025; the page also lists Canada, Australia, Singapore–Malaysia *(confirm)*). Album art, centre labels, campaign art, a 10-screen minting walkthrough, an offline check-in tool for sessions.
- **Value**: UX **H** (onboarding non-crypto people into a web3 flow; physical-to-digital) · Games M (unboxing, ritual, collectible thinking) · Craft H.
- **Page now (v28)**: UX case study with the real card (inside and outside), portal, mint screen, player and credits as pinned elements; flow, 11 card rounds, the 10-slide walkthrough and design-vs-build checks as process. The HTML turntable/card/phone rebuilds are gone.
- **Earlier plan**: lead with the problem (fans who've never used a wallet), then:
  1. the journey from sleeve to phone,
  2. the decisions (passkeys over seed phrases; the card is the manual; one key per copy; saving the identity number),
  3. the walkthrough,
  4. the check-in tool,
  5. the numbers,
  6. packaging explorations (the Blender variants: V1 Book Case, V2 Slim Magnetic Box, V3 Stage Box, if they're for this),
  7. the art.
- **Need**: exactly what I did vs Zaytrics; correct numbers (the page says 488 copies by 25 Sep 2025 = 273 online + 167 at sessions, which is only 440, so fix it); whether Edition 2 (501–1000) is out; session cities; PNG exports from `osai_kekkutho.fig` for portal screens.

## 3. Standby (was Show Caller) — Product (my own tool)
- **15 Dec 2026**: renamed Standby. Modular, user friendly; views can be put on other screens for run time, time code and reference (Srihari, 15 Dec; check against the current build). Was most helpful at the Chennai show (The Music Academy, 20 Sep 2026).
- **Facts**: A cue screen for the spotter beside the camera director during Pradeep Kumar Live broadcasts. Designed and built by me, Sep–Oct 2026. React 18 + TypeScript + Vite + Tailwind + Zustand; dnd-kit stage plot; runs on one laptop (and iPad), no network. Ireland show (PK Unplugged, TTKMA): 38 songs, 285 cues, 8 players, 7 configurable columns. Space = GO, hold state, NOT ON PLOT for missing players, survives closing the laptop.
- **Value**: UX H · Games **H** (a glanceable real-time HUD, input safety, one-second reading: this is game UI thinking) · Craft M.
- **Plan**: already the strongest case page (the page itself is a cue list you step through with Space). Add: a photo or video of it in use at a show, one before/after of the layout, what the crew said, and what changed after the Ireland show.
- **Need**: real photos or screen recordings from a show, crew feedback, version history.

## 4. Handdy — Product (a separate company, NOT 4iApps; freelance project, 15 Dec 2026). Live with my redesign (confirmed 14 Dec 2026)
- **Facts**: Handdy is a completely different company from 4iApps (confirmed 3 Dec 2026). UI redesign of its time and productivity tracking web app. The finalised Figma file has a page per module: Insights (Me · Team), Time & Attendance (Timesheets, Attendance, Who is working today, Project tracker, Task tracker), Monitoring (Applications, Websites, Keystroke & mouse, File transfer, Screenshots, Geolocation, USB device log), Productivity metrics (Applications, Websites, Categories), Manage (Teams, Clients, Projects, Tasks, Shift, Schedule), Productivity classification (Applications & websites, Categories, Default classification), Leave management, Global settings. Me/Team switch on every module. Screens dated Apr–May 2024. The redesign is live, with minor updates since (confirmed 14 Dec 2026). Why it was redesigned, in my words: the old app was a plethora of different pages with bad organisation; the redesign is about the outlook, making it easy to navigate to what people want and focusing on the essentials, with bigger, bolder formats and customised timeline sheets and blocks. Figma "Rough" page: about 10 iterations of the Timesheets week view (first colour-filled blocks with project/client/task in each; later thin coloured edges, Week Off, daily work/break totals).
- **On the site (v26, 4 Dec 2026)**: case study with real screens: Insights, timesheets (detailed day and week), who is working today, productivity classification, and the module structure. Exported through the Figma connector (file key A3W9sO8b5pWhXZGe6H4jE5). **Names in every table are blurred**: they may be real people. Client names (IGS Automation, Integra Global…) are kept off the site; the Project tracker screen isn't used for that reason.
- **Still useful**: the old Handdy UI for a before/after; who the users are; any outcome.

## 5. Breakthroughs app (Antano & Harini) — Product. v3 is live (confirmed 14 Dec 2026)
- **Facts**: Antano & Harini's app for programme participants. "Breakthroughs App - UI Redesign (Ver 3.0)" is my own Figma draft (file key o6YAnTcx9woq95qyPnwuzJ). What the screens show: a mode tag (Preparation, Priority, Event); Event Mode home with the live programme's snippets, newest video, current stage and queue position above the tab bar (Home · Explore · Solar Voice · EI Flix · Journal); "Plan Your Journey Ahead" RSVP cards (per city and date, "Not attending any", "Your response has been noted · Revert choice", dates marked tentative); programme stages (Evolution Mapping → Diagnostics & Implementation → uP! Live) with one next step and Stage Chat, Help, Support; walk-in clinic (consent form first, appointment, date, morning/evening slot, exit warning that restarts the pre-process); queue position; Stage Chat with specialist and queue admin; push notification "Ready For Consultation". Dated content in the screens is 2023. Other related files: NEW EVENT MODE UI BREAKTHROUGHS APP, BREAKTHROUGHS APP (older), USER EXPERIENCE SCENARIOS, Scenario 2 CTD BT journey maps.
- **On the site (v26)**: case study page with 8 phone screens. **Participants' photos and a participant's name are blurred** (event snippets, a breakthrough post). The founder's own course thumbnail is shown. A coach's first name appears on the booking screen.
- **Core idea (from the Figma file)**: the app is named after its main post, a "breakthrough": Old pattern → New behaviour, with Achievement posts and community event photos in the same feed. Modes follow the programme: Preparation, Event, Walk-In Clinic (a chip under the name). Old home (light feed, "Home Screen - 1", node 3:204) vs v3 (node 152:6128) is the before/after to add.
- **Need**: the journey maps and earlier versions for a fuller "why".

## 6. B!G Education (Antano & Harini) — *(confirm what it is)*
- `BG Education Ver 1.0.fig`. Likely the B!G (Become Installation Genius) programme's education platform or site. Decide after seeing exports: its own page, or part of Antano & Harini or Breakthroughs.

## 7. Beacon Inc — Case study
- **Facts**: US company-formation website, May–June 2025, freelance. An existing template adapted with a new palette and components, a 30+ page site map, and a post-purchase formation module. Delivered: Figma file, design-decisions PDF, handoff notes. 4 phases over 2–3 weeks.
- **Value**: UX M-H (IA and forms) · Games L · Craft M.
- **Plan**: keep the site map, the home page you scroll inside a frame, and the phases. Add the formation module screens (the hardest UX part) and one or two decisions.
- **Permission**: confirmed by Srihari, 14 Dec 2026.
- **Need**: was it built or live (if yes, label it Product); formation module PNGs. Never show the pricing from the proposal.

## 8. Atlas (was PK Final) — Project
- **15 Dec 2026**: renamed Atlas. Modular, not only for PK: any show brings its own sprite sheet (1920 × 1080: 4 × 4 cells of 270 px + title area 835 × 925 at x 1083) and MIDI preset; TouchOSC on iPad. PK Trio sheet with the hand-lettered PRADEEP KUMAR TRIO title is in `03 Show Visuals Rig/FINAL - used on Europe tour/PK AMS SHOW ATLAS.PNG`.
- **Facts**: Live-visual instrument for Pradeep Kumar Live: one ISF/GLSL shader (2,538 lines, 153 inputs) played from an iPad in TouchOSC plus MIDI controllers (Akai APC mini, MIDI Mix), 8 pages, 125 controls, 12 looks, 16 palettes, 5-minute venue setup, 13 versions. Used across the Europe tour and for PK Trio (Amsterdam, 31 Oct 2026). Has a playable browser rebuild.
- **Value**: UX M · Games **H** (designing a controller layout and a real-time system for use under pressure) · Craft H.
- **Plan**: it already reads like a case study (who, challenges, iteration). Consider labelling it "Case study". Add a video from the show.
- **Need**: show video, photos of the operator position.

## 9. Pradeep Kumar Live — Project
- **Facts**: Live visuals since May 2025, and a new stage for each acoustic show:
  - Bengaluru, Prestige Centre, 1 Nov 2025: 7 musicians, no harmonium; 6 hand-painted 6×3 ft panels.
  - Coimbatore, PSG Convention Centre, 17 Jan 2026: stage by Phase Four Architects; my ISF visuals mixed with a live camera feed.
  - Singapore, Star Theatre, 11 Jul 2026: 7 panels in CMYK line art.
  - Kuala Lumpur, KLCC Plenary Hall, Jul 2026: stage for the full orchestra and band.
  - Chennai, The Music Academy, 20 Sep 2026: 9 backlit Gada-cloth panels, 0.9×1.8 m.
  - Europe tour, 30 Sep – 8 Nov 2026: a portable, packable panel system across 4–5 countries.
  - PK Trio, Amsterdam, 31 Oct 2026: live visuals.
- **Value**: UX L-M (experience design, constraints) · Games **M-H** (environment and spatial design, world-building) · Craft **H** · Community **H**.
- **Plan**: keep the show-by-show chapters. Strengthen the Europe tour chapter as a design problem: portable frame, hinged 6-segment design, flights and road travel.
- **Need**: confirm the Europe tour country list (the page says Switzerland, France, Germany, Ireland, Netherlands; another note says 4 shows in 4 nations), best photos and videos per show.

## 10. OutReach — Case study (concept)
- **Facts**: Disaster-response app concept (Chennai floods, Turkey–Syria earthquake). Research, structure, wireframes, UI. v28: case study with element crops from the app renders board (dock, emergency numbers, live support, map); the phone rebuild is gone.
- **Value**: UX M (shows research and process, but it's a concept, so it ranks below shipped work) · Games L · Craft M.
- **Plan**: keep it, but shorter. Make the research and what it changed clear. Not featured on Home.
- **Need**: year, whether it was a course or self-initiated *(confirm)*, any testing done.

## 11. Antano & Harini — Project
- **Facts**: 2022–24, UI/UX designer and associate creative director. Funnel websites (antanoharini.com, CTD Assurance, CTD March 2023, Launch Your Legacy, Sleep Deep, Embedded Commands, Antano Solar), app prototypes, live-event collateral.
- **Value**: UX M (conversion pages) · Games L · Craft M.
- **Plan**: keep as a project for funnels and events. Move the app into its own Breakthroughs page. Add the A&H logo (it's in the Breakthroughs Figma file).
- **Need**: event collateral images, any conversion results.

## 12. Identities — now in Playground (Identity & print)
- TTN Music (2026), Skratlabs (2026), Bangalore Maharanis (2025), Wandermile Monsoon in Malabar (2026), Poti key art and end credits (Maalavika Sundar, 2024), Chinnanjiru Kiliye scorebook (Kalyani Nair, 2025), 8 Ounces, Blink Fitness, Van to Nirvana, Design Quotient, Supernuts. Possible: Kaizen Strength logo system *(confirm it's mine)*.
- **Value**: Craft H · UX L · Games L-M (iconography, logos for game studios).
- **Plan**: one gallery; each mark with a single line on where it came from.

## 13. Covers & posters — now in Playground (Posters; Covers & key art)
- Journey with Janani release kit, Dharma, Mayamma, Gajananam, Frozen Banana, Bhor Bhaye; poster series (Fluid 0.01–0.03, Hanging On / Severed Ties, Vandu / Vettukili, Wim Hof, Invasion, Mark Lettieri). Possible: Oorka docket (2024).
- **Value**: Craft H · others L.

## 14. Photography — now in Playground
- Project Kulam band shoot (May 2022), DMT with DPT workshop, Bayleaf food, Sruthi Kannath fashion, Asoka T.
- **Value**: Craft M · others L. Keep short.

## 15. Architecture — Project (before UX)
- Wellness community centre masterplan (Transform Architects), school extension in Velachery (Guru Nanak Matriculation), Hadiqa reading café in Manipal, residence interiors (Svaksha Architects). B.Arch at MSAP, Manipal; Forum Architects 2021–22.
- **Value**: Craft M · Games M (spatial thinking, level-design instinct) · UX L-M (explains the "experience designer" in me).
- **Plan**: keep short; one line tying it to how I design now.

## 16. Drawings and Living Cities — Playground
- Sketchbook (2021–26) and the Living Cities isometric series. Keep in Playground.

## 17. Shaders (ISF/GLSL) — Playground
- 18 single-pass ISF files, playable. Confirm which are fully mine; credit the rest.

## Coming next (not on the site yet)
- **Games (Unity)**: a story-driven pixel-art metroidvania (Blasphemous-like, comic-strip interludes), then a 2.5D RPG and a card game. These will be the most valuable pieces for game studios. Plan a "Games" filter and a Playground section once there's a playable build, devlog or key art.
- **Poorvaa / Pradeep Kumar website** (ICP + Pinata, own design system): a future product page once it's live.
- **Pann**: unreleased. Keep it off the site until it's released.

## Archive only (PDF portfolio, not the site)
The Pineapple Nation (2021) social posts, Kaizen Instagram posts, 4iApps intern videos, DigiKesen micro-learning video (2026), Staccato rehearsal tapes (2025), Satya Song storyboards (2026, only if mine), the engagement poster, Road to Nirvana early works, the B.Arch internship, the Bluegrass Pune SketchUp model (2026). The LMS screens stay out unless I confirm I designed them.
