/* Yaali — app shell: living ASCII logo, tab bar, project rows, case studies that slide in like app screens. */
(function () {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => [...el.querySelectorAll(q)];

  /* clock */
  const clock = $("#clock");
  const tick = () => { try { clock.textContent = "CHENNAI " + new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: "Asia/Kolkata" }).format(new Date()); } catch (e) {} };
  if (clock) { tick(); setInterval(tick, 15000); }

  /* ── Logo: characters assemble into the real drawing, which then resolves crisp.
        Hover dissolves it, a tap sends a shockwave, scrolling scatters it across the whole screen.
        The canvas covers the viewport; the drawing sits in .logo-slot, which scrolls with the page. ── */
  (function () {
    const cv = $("#logo"), slot = $(".logo-slot"), hero = $(".hero"); if (!cv || !slot) return;
    const g = cv.getContext("2d");
    const src = new Image(); src.src = cv.dataset.src;
    const GL = "!<>-_/[]{}=+*^?#%@01", RAMP = " .:-=+*#%@";
    let W = 0, H = 0, LW = 0, LH = 0, LX = 0, LY = 0, dpr = 1, cells = [], cw, chh, mx = -1e4, my = -1e4, t0 = 0, ready = false, running = false, boost = 0, sp = 0;
    const lay = document.createElement("canvas"), lg = lay.getContext("2d");
    const place = () => { const s = slot.getBoundingClientRect(); LX = s.left; LY = s.top; return s; };
    function size() {
      dpr = Math.min(2, devicePixelRatio || 1);
      W = cv.clientWidth || innerWidth; H = cv.clientHeight || innerHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); g.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (chh) { g.font = `500 ${chh * .92}px "JetBrains Mono", ui-monospace, monospace`; g.textAlign = "center"; g.textBaseline = "middle"; }
    }
    function build() {
      const s = place(); LW = s.width; LH = s.height;
      lay.width = Math.round(LW * dpr); lay.height = Math.round(LH * dpr); lg.setTransform(dpr, 0, 0, dpr, 0, 0);
      const COLS = LW < 500 ? 64 : 104; cw = LW / COLS; chh = cw * 1.7; const ROWS = Math.ceil(LH / chh);
      let d = null;
      try { const s2 = document.createElement("canvas"); s2.width = COLS; s2.height = ROWS; const sg = s2.getContext("2d"); sg.drawImage(src, 0, 0, COLS, ROWS); d = sg.getImageData(0, 0, COLS, ROWS).data; }
      catch (e) { // canvas can't be read back (image served from another origin): use the precomputed grid
        const G = (window.YAALI_LOGO || {})[COLS]; d = new Uint8ClampedArray(COLS * ROWS * 4);
        if (G) { const raw = atob(G.d); for (let y = 0; y < ROWS; y++) { const gy = Math.min(G.r - 1, Math.floor(y * G.r / ROWS)); for (let x = 0; x < COLS; x++) d[(y * COLS + x) * 4 + 3] = raw.charCodeAt(gy * COLS + x); } }
      }
      const had = cells.length; cells = [];
      for (let y = 0; y < ROWS; y++) for (let x = 0; x < COLS; x++) {
        const a = d[(y * COLS + x) * 4 + 3] / 255; if (a < .1) continue;
        const ang = Math.atan2((y + .5) * chh - LH / 2, (x + .5) * cw - LW / 2) + (Math.random() - .5) * .7, r = .25 + Math.random() * .85;
        // where it lands when scattered, as a share of the screen from its centre
        cells.push({ x: (x + .5) * cw, y: (y + .5) * chh, ch: RAMP[Math.min(9, 1 + Math.floor(a * 9))], ox: 0, oy: 0, vx: 0, vy: 0, fl: 0,
          ux: Math.cos(ang) * r * .62, uy: Math.sin(ang) * r * .62,
          t: ((x / COLS) * .5 + (y / ROWS) * .5) * 1100 + Math.random() * 350 });
      }
      size();
      if (had) t0 = performance.now() - 4000;
    }
    const ease = (k) => k <= 0 ? 0 : k >= 1 ? 1 : 1 - Math.pow(1 - k, 3);
    const visible = () => scrollY < innerHeight * 1.05 && !document.body.classList.contains("in-case") && document.visibilityState === "visible";
    function kick() { if (!running && ready) { running = true; requestAnimationFrame(frame); } }
    function frame(now) {
      place();
      const el = now - t0, rad = Math.min(LW, LH) * (.2 + boost * .25);
      sp = reduce ? 0 : Math.min(1, scrollY / (innerHeight * .7));
      boost *= .94;
      g.clearRect(0, 0, W, H);
      const crisp = (reduce ? 1 : ease((el - 1500) / 900)) * (1 - Math.min(1, sp * 1.6));
      if (crisp > 0) {
        const hx = mx - LX, hy = my - LY;
        lg.clearRect(0, 0, LW, LH); lg.globalCompositeOperation = "source-over"; lg.drawImage(src, 0, 0, LW, LH);
        if (mx > -1e3) { lg.globalCompositeOperation = "destination-out"; const rg = lg.createRadialGradient(hx, hy, 0, hx, hy, rad);
          rg.addColorStop(0, "rgba(0,0,0,1)"); rg.addColorStop(.7, "rgba(0,0,0,.85)"); rg.addColorStop(1, "rgba(0,0,0,0)"); lg.fillStyle = rg; lg.fillRect(0, 0, LW, LH); }
        g.globalAlpha = crisp; g.drawImage(lay, LX, LY, LW, LH); g.globalAlpha = 1;
      }
      // a few characters flicker over the finished drawing, so it never looks frozen
      if (!reduce && crisp > .9 && cells.length) for (let k = 0; k < 2; k++) cells[(Math.random() * cells.length) | 0].fl = 14;
      const fly = 1 - (1 - sp) * (1 - sp), cx = W / 2, cy = H / 2;
      for (const c of cells) {
        const bx = LX + c.x + c.ox, by = LY + c.y + c.oy, dx = bx - mx, dy = by - my, dist = Math.hypot(dx, dy);
        if (!reduce && dist < rad) { const f = (1 - dist / rad) * 2.2; c.vx += dx / (dist || 1) * f; c.vy += dy / (dist || 1) * f; }
        c.vx += -c.ox * .08; c.vy += -c.oy * .08; c.vx *= .82; c.vy *= .82; c.ox += c.vx; c.oy += c.vy;
        const near = Math.max(0, 1 - dist / (rad * 1.15));
        let a = (1 - crisp) * .95 + near * .95, ch = c.ch;
        if (sp > 0) a = Math.max(a, Math.min(1, sp * 5)) * (1 - sp);
        if (c.fl > 0) { c.fl--; a = Math.max(a, .85); if (c.fl > 8) ch = GL[(Math.random() * GL.length) | 0]; }
        if (!reduce && el < c.t) { if (el < c.t - 260) continue; ch = GL[(Math.random() * GL.length) | 0]; a = .9; }
        if (a < .02) continue;
        const px = bx + (cx + c.ux * W - bx) * fly, py = by + (cy + c.uy * H - by) * fly;
        g.globalAlpha = Math.min(1, a); g.fillStyle = near > .3 ? "#fff" : "#e9e9e6"; g.fillText(ch, px, py);
      }
      g.globalAlpha = 1;
      if (visible()) requestAnimationFrame(frame); else { g.clearRect(0, 0, W, H); running = false; }
    }
    hero.addEventListener("pointermove", (e) => { mx = e.clientX; my = e.clientY; kick(); });
    hero.addEventListener("pointerleave", () => { mx = my = -1e4; });
    slot.addEventListener("pointerdown", (e) => {
      const px = e.clientX, py = e.clientY; mx = px; my = py; boost = 1; place();
      if (!reduce) for (const c of cells) { const dx = LX + c.x + c.ox - px, dy = LY + c.y + c.oy - py, d = Math.hypot(dx, dy) || 1, f = 26 * Math.exp(-d / (Math.min(LW, LH) * .28)); c.vx += dx / d * f; c.vy += dy / d * f; if (d < Math.min(LW, LH) * .4) c.fl = 10; }
      kick();
    });
    addEventListener("scroll", kick, { passive: true });
    document.addEventListener("visibilitychange", kick);
    addEventListener("hashchange", () => setTimeout(kick, 50));
    src.onload = () => { size(); build(); t0 = performance.now(); ready = true; kick(); };
    // the phone's address bar changes the height while scrolling: resize the canvas, keep the characters
    addEventListener("resize", () => { if (!ready) return; if (Math.abs(slot.getBoundingClientRect().width - LW) > 1) build(); else size(); kick(); });
  })();

  /* ── tab bar with sliding pill + scroll spy ── */
  const tabs = $(".tabs"), pill = $(".tabs .pill");
  const tabLinks = $$('.tabs a[href^="#"]');
  function setTab(a) { if (!a) return; tabLinks.forEach((x) => x.classList.toggle("on", x === a)); pill.style.left = a.offsetLeft + "px"; pill.style.width = a.offsetWidth + "px"; }
  setTab(tabLinks[0]);
  const spy = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting && !document.body.classList.contains("in-case")) setTab(tabLinks.find((a) => a.getAttribute("href") === "#" + e.target.id)); }), { rootMargin: "-45% 0px -50% 0px" });
  $$(".home [data-spy]").forEach((s) => spy.observe(s));
  addEventListener("resize", () => setTab($(".tabs a.on")));

  /* reveals */
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -6% 0px" });
  $$(".home .rv").forEach((el) => (reduce ? el.classList.add("in") : io.observe(el)));

  /* row parallax */
  const rows = $$(".row");
  const par = () => { if (reduce) return; rows.forEach((r) => { const b = r.getBoundingClientRect(); if (b.bottom < 0 || b.top > innerHeight) return; const k = (b.top + b.height / 2 - innerHeight / 2) / innerHeight; const bg = r.querySelector(".bg"); if (bg) bg.style.transform = `translateY(${k * -8}%)`; }); };
  addEventListener("scroll", () => requestAnimationFrame(par), { passive: true }); par();

  /* ── case studies ── */
  $$(".row[data-acc]").forEach((r) => r.style.setProperty("--acc", r.dataset.acc));
  let current = null, homeY = 0, parent = null;
  const back = () => { location.hash = current && !current.classList.contains("view") && parent ? parent : "home"; };
  function openCase(id) {
    const c = document.getElementById(id); if (!c || !c.classList.contains("case")) return closeCase();
    if (current && current !== c) { if (current.classList.contains("view") && !c.classList.contains("view")) parent = current.id; else if (c.classList.contains("view")) parent = null; current.classList.remove("open"); current.scrollTop = 0; }
    if (!current) { homeY = scrollY; parent = null; }
    current = c; c.style.setProperty("--acc", c.dataset.acc);
    document.body.classList.add("in-case");
    c.scrollTop = 0; requestAnimationFrame(() => c.classList.add("open"));
    $(".c-close").hidden = false; const isView = c.classList.contains("view"); tabs.hidden = !isView; document.body.classList.toggle("in-view", isView);
    document.title = c.dataset.title + " — Srihari Ravisundar";
    const cio = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); cio.unobserve(e.target); } }), { root: c, rootMargin: "0px 0px -6% 0px" });
    $$(".rv", c).forEach((el) => (reduce ? el.classList.add("in") : cio.observe(el)));
    const demo = $("[data-pkfinal]", c); if (demo && !demo.dataset.on && window.PKFinal) { demo.dataset.on = 1; window.PKFinal(demo); }
  }
  function closeCase() {
    if (!current) return;
    current.classList.remove("open");
    document.body.classList.remove("in-case", "in-view"); parent = null;
    $(".c-close").hidden = true; tabs.hidden = false; current = null;
    document.title = "Srihari Ravisundar (Yaali) · UI/UX & Experience Designer";
    scrollTo(0, homeY);
  }
  function route() {
    const id = location.hash.slice(1), t = id && document.getElementById(id);
    if (t && t.classList.contains("case")) return openCase(id);
    const host = t && t.closest(".case");  /* a section inside a page, e.g. #pg-posters: open the page, then go to it */
    if (host) { if (current !== host) openCase(host.id); setTimeout(() => t.scrollIntoView({ behavior: "auto" }), current === host ? 0 : 420); return; }
    closeCase(); if (t) t.scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
  }
  addEventListener("hashchange", route); route();
  $(".c-close").addEventListener("click", back);
  addEventListener("keydown", (e) => {
    if (e.key === "Escape" && current && !$(".lb.open") && !$("#stage.open")) back();
    if (!current || e.target.closest("input")) return;
    if (current.classList.contains("view")) return;
    const ids = $$(".case:not(.view)").map((c) => c.id), i = ids.indexOf(current.id);
    if (e.key === "ArrowRight" && i < ids.length - 1) location.hash = ids[i + 1];
    if (e.key === "ArrowLeft" && i > 0) location.hash = ids[i - 1];
  });

  /* case sub-nav: active section + progress */
  $$(".case").forEach((c) => {
    const links = $$(".c-nav a", c), prog = $(".c-nav .prog", c);
    const secs = links.map((a) => document.getElementById(a.getAttribute("data-to").slice(1)));
    links.forEach((a, i) => a.addEventListener("click", (e) => { e.preventDefault(); secs[i].scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); }));
    c.addEventListener("scroll", () => {
      if (!prog) return; const max = c.scrollHeight - c.clientHeight; prog.style.transform = `scaleX(${max > 0 ? c.scrollTop / max : 0})`;
      let on = 0; secs.forEach((s, i) => { if (s && s.getBoundingClientRect().top < innerHeight * .4) on = i; });
      links.forEach((a, i) => a.classList.toggle("on", i === on));
    }, { passive: true });
  });

  /* lightbox */
  const lb = document.createElement("div");
  lb.className = "lb"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-label", "Picture"); lb.innerHTML = '<img alt=""><p></p>';
  document.body.appendChild(lb);
  lb.addEventListener("click", () => lb.classList.remove("open"));
  addEventListener("keydown", (e) => e.key === "Escape" && lb.classList.remove("open"));
  document.addEventListener("click", (e) => {
    const f = e.target.closest(".gal figure, .strip figure, .mosaic figure, .band, .split .im, .screens figure, .flow figure, .phs figure, .lyr, .thm-i, .ba-i, .md-ph, .an-im, .vx-gal figure, .vx-one, .vx-pic"); if (!f) return;
    const im = $("img", f); if (!im) return; $("img", lb).src = im.currentSrc || im.src; $("img", lb).alt = im.alt;
    const cap = $("figcaption", f); $("p", lb).textContent = cap ? cap.textContent : "";
    lb.classList.add("open");
  });
  /* fold: panels fold into one bundle and open again, on a loop while visible */
  $$("[data-fold]").forEach((f) => {
    let t = null;
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !reduce && !t) { f.classList.add("in"); t = setInterval(() => f.classList.toggle("in"), 2600); }
      else if (!e.isIntersecting && t) { clearInterval(t); t = null; }
    }).observe(f);
  });

  /* Show Caller: the case study runs as a cue list; SPACE goes to the next cue */
  $$("[data-cues]").forEach((list) => {
    const cues = $$(".cue", list), c = list.closest(".case"), pos = $("[data-cuepos]", c), pad = (n) => String(n).padStart(2, "0");
    let on = -1;
    const set = (i) => { if (i === on) return; on = i; cues.forEach((q, j) => q.classList.toggle("on", j === i)); if (pos) pos.textContent = "Q" + pad(i + 1) + " / " + pad(cues.length); };
    c.addEventListener("scroll", () => { let i = -1; cues.forEach((q, j) => { if (q.getBoundingClientRect().top < innerHeight * .55) i = j; }); set(Math.max(0, i)); }, { passive: true });
    set(0);
    addEventListener("keydown", (e) => {
      if (e.code !== "Space" || current !== c || e.target.closest("input,button,a")) return;
      e.preventDefault(); const n = cues[Math.min(cues.length - 1, on + 1)];
      const y = n.getBoundingClientRect().top - innerHeight * .4; c.scrollBy({ top: y, behavior: reduce ? "auto" : "smooth" });
    });
  });
  /* website captures: tap to scroll on touch screens */
  document.addEventListener("click", (e) => { const f = e.target.closest(".scroller figure"); if (f) f.classList.toggle("play"); });
  /* in-case links that jump to a section (e.g. the show list) */
  document.addEventListener("click", (e) => { const a = e.target.closest(".case a[data-to]:not(.c-nav a)"); if (!a) return; const t = document.getElementById(a.dataset.to.slice(1)); if (t) { e.preventDefault(); t.scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); } });
})();
