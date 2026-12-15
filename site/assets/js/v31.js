/* v31 — work pages: selectors, pan viewer, scroll-through pages, the page-specific pieces, keyboard shortcuts, section rail and button motion. */
(function () {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => [...el.querySelectorAll(q)];
  const pad = (n) => String(n).padStart(2, "0");
  const openCase = () => $(".case.open");
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* old addresses still work */
  const ALIAS = { "show-caller": "standby", "pk-final": "atlas" };
  const alias = () => { const h = location.hash.slice(1); if (ALIAS[h]) location.replace("#" + ALIAS[h]); };
  alias(); addEventListener("hashchange", alias);

  /* ── selectors: steps, tabs, maps ── */
  $$("[data-sel]").forEach((box) => {
    const own = (el) => el.closest("[data-sel]") === box;
    const btns = $$("[data-k]", box).filter(own);
    let host = box;
    if (box.closest("[data-jacket]")) host = box.closest("[data-jacket]");
    const panes = $$("[data-p]", host).filter((p) => host === box ? own(p) : true);
    const count = $("[data-count]", box);
    const auto = +box.dataset.auto || 0;
    let i = Math.max(0, btns.findIndex((b) => b.hasAttribute("aria-current"))), timer = null, hold = false, seen = false;
    const set = (k, user) => {
      k = (k + btns.length) % btns.length; i = k;
      btns.forEach((b, j) => { if (j === k) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); b.classList.remove("run"); });
      panes.forEach((p) => p.classList.toggle("on", +p.dataset.p === k));
      if (count) count.textContent = pad(k + 1) + " / " + pad(btns.length);
      const b = btns[k];
      if (b && b.closest(".vsel-l") && innerWidth <= 900) b.scrollIntoView({ block: "nearest", inline: "center", behavior: reduce ? "auto" : "smooth" });
      if (user) { hold = true; stop(); }
      else if (auto && seen) play();
    };
    function play() {
      stop(); if (!auto || hold || reduce) return;
      const b = btns[i]; if (b) { b.style.setProperty("--dur", auto + "ms"); b.classList.remove("run"); void b.offsetWidth; b.classList.add("run"); }
      timer = setTimeout(() => set(i + 1), auto);
    }
    function stop() { clearTimeout(timer); timer = null; btns.forEach((b) => { b.style.setProperty("--dur", "0s"); }); }
    btns.forEach((b, j) => b.addEventListener("click", () => set(j, true)));
    const prev = $("[data-prev]", box), next = $("[data-next]", box);
    if (prev) prev.addEventListener("click", () => set(i - 1, true));
    if (next) next.addEventListener("click", () => set(i + 1, true));
    box.addEventListener("keydown", (e) => {
      if (e.target.closest("input")) return;
      if (e.key === "ArrowRight" || e.key === "ArrowDown") { e.preventDefault(); e.stopPropagation(); set(i + 1, true); }
      if (e.key === "ArrowLeft" || e.key === "ArrowUp") { e.preventDefault(); e.stopPropagation(); set(i - 1, true); }
    });
    box.addEventListener("pointerenter", () => { if (auto) stop(); });
    box.addEventListener("pointerleave", () => { if (auto && !hold) play(); });
    if (auto) {
      const root = box.closest(".case");
      new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) play(); else stop(); }, { root, threshold: .35 }).observe(box);
    }
    box._set = set; box._i = () => i;
  });

  /* ── pan and zoom for big maps ── */
  $$("[data-pan]").forEach((f) => {
    const v = $(".vpan-v", f), img = $("img", v);
    let s = 1, x = 0, y = 0, fit = 1, iw = 0, ih = 0;
    const apply = () => { img.style.transform = `translate(${x}px,${y}px) scale(${s})`; };
    const bound = () => { const W = v.clientWidth, H = v.clientHeight, w = iw * s, h = ih * s;
      x = w <= W ? (W - w) / 2 : clamp(x, W - w, 0); y = h <= H ? (H - h) / 2 : clamp(y, H - h, 0); };
    const doFit = () => { iw = img.naturalWidth || img.width; ih = img.naturalHeight || img.height; if (!iw) return;
      fit = Math.min(v.clientWidth / iw, v.clientHeight / ih); s = fit; x = 0; y = 0; bound(); apply(); };
    const zoom = (k, cx, cy) => { const ns = clamp(s * k, fit, Math.max(fit * 6, 1.5)); cx = cx ?? v.clientWidth / 2; cy = cy ?? v.clientHeight / 2;
      x = cx - (cx - x) * ns / s; y = cy - (cy - y) * ns / s; s = ns; bound(); apply(); };
    if (img.complete) doFit(); else img.addEventListener("load", doFit);
    new ResizeObserver(doFit).observe(v);
    let drag = null;
    v.addEventListener("pointerdown", (e) => { drag = { px: e.clientX, py: e.clientY, x, y }; v.setPointerCapture(e.pointerId); v.classList.add("drag"); });
    v.addEventListener("pointermove", (e) => { if (!drag) return; x = drag.x + e.clientX - drag.px; y = drag.y + e.clientY - drag.py; bound(); apply(); });
    const up = () => { drag = null; v.classList.remove("drag"); };
    v.addEventListener("pointerup", up); v.addEventListener("pointercancel", up);
    v.addEventListener("wheel", (e) => { if (!e.ctrlKey && !e.metaKey && Math.abs(e.deltaY) < Math.abs(e.deltaX)) return; e.preventDefault(); const r = v.getBoundingClientRect(); zoom(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX - r.left, e.clientY - r.top); }, { passive: false });
    v.addEventListener("dblclick", (e) => { const r = v.getBoundingClientRect(); zoom(2, e.clientX - r.left, e.clientY - r.top); });
    $$("[data-z]", f).forEach((b) => b.addEventListener("click", () => { const z = +b.dataset.z; if (!z) doFit(); else zoom(z > 0 ? 1.5 : 1 / 1.5); }));
    // tabs hide maps until opened: fit again when shown
    const tp = f.closest(".tab-p"); if (tp) new MutationObserver(() => tp.classList.contains("on") && requestAnimationFrame(doFit)).observe(tp, { attributes: true, attributeFilter: ["class"] });
  });

  /* ── a long page that scrolls with its section ── */
  $$("[data-ss]").forEach((ss) => {
    const root = ss.closest(".case"), fr = $(".vss-f", ss), img = $(".vss-im img", ss), notes = $$(".vss-n li", ss);
    const upd = () => {
      if (innerWidth <= 900 || !root || !root.classList.contains("open")) return;
      const r = ss.getBoundingClientRect(), total = ss.offsetHeight - innerHeight;
      const p = clamp(-r.top / Math.max(1, total), 0, 1);
      const H = img.offsetHeight, F = fr.clientHeight, move = Math.max(0, H - F);
      img.style.transform = `translateY(${-p * move}px)`;
      const c = (p * move + F * .35) / Math.max(1, H);
      let on = 0; notes.forEach((n, i) => { if (+n.dataset.at <= c + .001) on = i; });
      notes.forEach((n, i) => n.classList.toggle("on", i === on));
    };
    if (root) root.addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true });
    addEventListener("resize", upd); setTimeout(upd, 300);
  });

  /* ── sideways galleries: drag with a mouse ── */
  $$("[data-drag]").forEach((g) => {
    let d = null, moved = false;
    g.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") return; d = { x: e.clientX, s: g.scrollLeft }; moved = false; });
    addEventListener("pointermove", (e) => { if (!d) return; const dx = e.clientX - d.x; if (Math.abs(dx) > 4) { moved = true; g.classList.add("drag"); } g.scrollLeft = d.s - dx; });
    addEventListener("pointerup", () => { if (d) setTimeout(() => g.classList.remove("drag"), 0); d = null; });
    g.addEventListener("click", (e) => { if (moved) { e.stopPropagation(); e.preventDefault(); moved = false; } }, true);
  });

  /* ── hover to scroll a page capture ── */
  $$("[data-hoverscroll]").forEach((w) => {
    const img = $("img", w);
    if (!fine) { w.style.overflowY = "auto"; return; }
    w.addEventListener("pointerenter", () => { const d = Math.max(0, img.offsetHeight - w.clientHeight); img.style.transitionDuration = Math.min(14, 1 + d / 500) + "s"; img.style.transform = `translateY(${-d}px)`; });
    w.addEventListener("pointerleave", () => { img.style.transitionDuration = "1.2s"; img.style.transform = "none"; });
  });

  /* ── Handdy: sort the pages into categories ── */
  $$("[data-ia]").forEach((ia) => {
    const btn = $("[data-ia-go]", ia), k = $("[data-ia-k]", ia), box = $(".ia-chips", ia), chips = $$(".ia-c", ia), heads = $$(".ia-h", ia);
    const order = chips.map((c, i) => i).sort(() => Math.random() - .5);
    if (!reduce) order.forEach((n) => box.appendChild(chips[n]));
    let sorted = false;
    const go = () => {
      const first = chips.map((c) => c.getBoundingClientRect());
      sorted = !sorted; ia.classList.toggle("sorted", sorted);
      if (sorted && innerWidth > 900) {
        const W = box.clientWidth, cols = heads.length, gap = 8, cw = (W - gap * (cols - 1)) / cols, ys = Array(cols).fill(0);
        chips.forEach((c) => { const ci = +c.dataset.cat; c.style.width = cw + "px"; c.style.left = ci * (cw + gap) + "px"; c.style.top = ys[ci] + "px"; ys[ci] += c.offsetHeight + 6; });
        box.style.height = Math.max(...ys) + "px"; box.parentElement.style.minHeight = Math.max(...ys) + 70 + "px";
      } else { chips.forEach((c) => { c.style.left = c.style.top = c.style.width = ""; }); box.style.height = ""; box.parentElement.style.minHeight = ""; if (sorted) chips.sort((a, b) => a.dataset.cat - b.dataset.cat).forEach((c) => box.appendChild(c)); }
      if (!reduce) chips.forEach((c, i) => { const l = c.getBoundingClientRect(); const dx = first[i].left - l.left, dy = first[i].top - l.top;
        c.style.transition = "none"; c.style.transform = `translate(${dx}px,${dy}px)`; requestAnimationFrame(() => requestAnimationFrame(() => { c.style.transition = ""; c.style.transitionDelay = (i % 12) * 18 + "ms"; c.style.transform = ""; })); });
      btn.textContent = sorted ? "Show the old order" : "Sort into categories";
      k.textContent = sorted ? `After · ${heads.length} categories, one sidebar` : `Before · ${chips.length} pages, no order`;
    };
    btn.addEventListener("click", go);
    const root = ia.closest(".case"); let once = false;
    new IntersectionObserver(([e]) => { if (e.isIntersecting && !once && !reduce) { once = true; setTimeout(() => { if (!sorted) go(); }, 900); } }, { root, threshold: .5 }).observe(ia);
    addEventListener("resize", () => { if (sorted && innerWidth > 900) { sorted = false; ia.classList.remove("sorted"); go(); } });
  });

  /* ── OutReach: two sides ── */
  $$("[data-or]").forEach((o) => {
    const bs = $$(".or2-b button", o), li = $$(".or2-l li", o);
    const set = (s) => { bs.forEach((b) => b.setAttribute("aria-pressed", b.dataset.side === s)); li.forEach((l) => { l.classList.toggle("off", l.dataset.side !== s); l.classList.toggle("hit", l.dataset.side === s); }); };
    bs.forEach((b) => b.addEventListener("click", () => set(b.dataset.side))); set("need");
  });

  /* ── Standby: modules and keys ── */
  $$("[data-keys]").forEach((kb) => {
    const root = kb.closest(".case"); let vis = false;
    new IntersectionObserver(([e]) => { vis = e.isIntersecting; }, { root, threshold: .3 }).observe(kb);
    const map = (e) => (e.code === "Space" ? (e.shiftKey ? 1 : 0) : ({ v: 2, V: 2, l: 3, L: 3, "?": 5 })[e.key]);
    addEventListener("keydown", (e) => {
      if (!vis || !root.classList.contains("open") || e.target.closest("input, textarea")) return;
      const k = map(e); if (k === undefined) return;
      e.preventDefault(); e.stopImmediatePropagation(); kb._set(k, true);
      const b = $$(".keys-b button", kb)[k]; if (b) { b.classList.add("press"); setTimeout(() => b.classList.remove("press"), 140); }
    }, true);
  });

  /* ── Osai: the record ── */
  $$("[data-vinyl]").forEach((v) => {
    const sides = $$("[data-side]", v), spin = $("[data-spin]", v);
    sides.forEach((b) => b.addEventListener("click", () => {
      const s = b.dataset.side; v.classList.toggle("b", s === "b");
      sides.forEach((x) => x.setAttribute("aria-pressed", x === b)); $$(".vy-tr", v).forEach((t) => t.classList.toggle("on", t.classList.contains(s)));
    }));
    spin.addEventListener("click", () => { const p = v.classList.toggle("paused"); spin.setAttribute("aria-pressed", !p); spin.textContent = p ? "Play" : "Pause"; });
    if (reduce) { v.classList.add("paused"); spin.textContent = "Play"; spin.setAttribute("aria-pressed", "false"); }
  });

  /* ── Osai: the folding card ── */
  $$("[data-card]").forEach((c) => {
    const s = $(".cd3-s", c), r = $("[data-fold]", c), b = $("[data-open]", c);
    const set = (o, anim) => { c.classList.toggle("anim", !!anim); s.style.setProperty("--o", o); $(".cd3-leaf", c).style.setProperty("--o", o); r.value = Math.round(o * 100); b.textContent = o > .5 ? "Close the card" : "Open the card"; };
    r.addEventListener("input", () => set(r.value / 100, false));
    b.addEventListener("click", () => set(+r.value > 50 ? 0 : 1, true));
    const root = c.closest(".case"); let once = false;
    new IntersectionObserver(([e]) => { if (e.isIntersecting && !once) { once = true; setTimeout(() => set(1, true), 700); } }, { root, threshold: .6 }).observe(c);
  });

  /* ── Atlas: a small live-visual instrument ── */
  $$("[data-atlas]").forEach((A) => {
    const cv = $("canvas", A), g = cv.getContext("2d"), root = A.closest(".case");
    const LOOKS = ["Calm", "Rain", "Swirl", "Storm"];
    const PALS = [["Sunday", ["#ffd166", "#ef476f", "#f8f4e3"]], ["Ocean", ["#4cc9f0", "#4361ee", "#e0fbfc"]], ["Ember", ["#ff7b00", "#ff3d00", "#ffd6a5"]], ["Forest", ["#95d5b2", "#52b788", "#f1faee"]], ["Mono", ["#ffffff", "#bbbbbb", "#777777"]]];
    let look = 0, pal = 0, title = true, bo = 0, boT = 0, dens = .55, speed = .4, size = .45, run = false, vis = false, t0 = performance.now(), sheet = null, glyphs = [], titleC = null, W = 0, H = 0, dpr = 1;
    const P = [];
    // controls
    const lk = $("[data-looks]", A), pl = $("[data-pals]", A);
    LOOKS.forEach((n, i) => { const b = document.createElement("button"); b.type = "button"; b.textContent = n; b.setAttribute("aria-pressed", i === look); b.onclick = () => { look = i; $$("button", lk).forEach((x, j) => x.setAttribute("aria-pressed", j === i)); }; lk.appendChild(b); });
    PALS.forEach(([n, c], i) => { const b = document.createElement("button"); b.type = "button"; b.className = "pal"; b.title = n; b.setAttribute("aria-label", n + " palette"); b.style.background = `linear-gradient(135deg, ${c[0]} 0 50%, ${c[1]} 50%)`; b.style.setProperty("--c", c[0]); b.setAttribute("aria-pressed", i === pal); b.onclick = () => { pal = i; $$("button", pl).forEach((x, j) => x.setAttribute("aria-pressed", j === i)); tint(); }; pl.appendChild(b); });
    $$("[data-f]", A).forEach((r) => r.addEventListener("input", () => { const v = r.value / 100; if (r.dataset.f === "density") dens = v; if (r.dataset.f === "speed") speed = v; if (r.dataset.f === "size") size = v; }));
    const tb = $("[data-title]", A); tb.onclick = () => { title = !title; tb.setAttribute("aria-pressed", title); };
    const bb = $("[data-bo]", A); bb.onclick = () => { bo = bo ? 0 : 1; bb.setAttribute("aria-pressed", !!bo); };
    $("[data-tap]", A).onclick = () => { for (const p of P) { const a = Math.atan2(p.y - .5, p.x - .5); p.vx += Math.cos(a) * .012; p.vy += Math.sin(a) * .012; p.spin += (Math.random() - .5) * .4; } };
    // sprites: a sheet laid out like the template (1920 × 1080: 4 × 4 cells of 270 px on the left, the title on the right), ink as alpha
    function cut(img, inkFromLuma) {
      const sw = img.naturalWidth || img.width, sh = img.naturalHeight || img.height, k = sw / 1920;
      const cell = 270 * k, src = document.createElement("canvas"); src.width = sw; src.height = sh; const sg = src.getContext("2d"); sg.drawImage(img, 0, 0);
      if (inkFromLuma) { try { const d = sg.getImageData(0, 0, sw, sh), a = d.data; for (let i = 0; i < a.length; i += 4) { const l = .299 * a[i] + .587 * a[i + 1] + .114 * a[i + 2]; const ink = (255 - l) * (a[i + 3] / 255); a[i] = a[i + 1] = a[i + 2] = 255; a[i + 3] = ink; } sg.putImageData(d, 0, 0); } catch (e) {} }
      glyphs = [];
      for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) { const o = document.createElement("canvas"); o.width = o.height = Math.round(cell); o.getContext("2d").drawImage(src, c * cell, r * cell, cell, cell, 0, 0, cell, cell); glyphs.push({ base: o, tints: [] }); }
      const tw = 835 * k, th = 925 * k; titleC = document.createElement("canvas"); titleC.width = Math.round(tw); titleC.height = Math.round(th); titleC.getContext("2d").drawImage(src, 1083 * k, 1 * k, tw, th, 0, 0, tw, th);
      tint();
    }
    function tint() {
      const cols = PALS[pal][1];
      for (const gl of glyphs) gl.tints = cols.map((col) => { const o = document.createElement("canvas"); o.width = gl.base.width; o.height = gl.base.height; const x = o.getContext("2d"); x.drawImage(gl.base, 0, 0); x.globalCompositeOperation = "source-in"; x.fillStyle = col; x.fillRect(0, 0, o.width, o.height); return o; });
    }
    function load(src, luma) { const im = new Image(); if (!luma) im.crossOrigin = "anonymous"; im.onload = () => { sheet = im; cut(im, luma); }; im.src = src; }
    load(A.dataset.src, false);
    $("[data-own]", A).addEventListener("change", (e) => { const f = e.target.files[0]; if (!f) return; load(URL.createObjectURL(f), true); });
    const spawn = () => ({ x: Math.random(), y: Math.random(), vx: 0, vy: 0, a: Math.random() * 6.28, spin: (Math.random() - .5) * .02, g: (Math.random() * 16) | 0, c: (Math.random() * 3) | 0, s: .5 + Math.random() * .8, ph: Math.random() * 6.28 });
    function size_() { dpr = Math.min(2, devicePixelRatio || 1); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function frame(now) {
      if (!run) return;
      const t = (now - t0) / 1000, dt = 1 / 60, sp = .2 + speed * 1.8;
      const want = Math.round(14 + dens * 150); while (P.length < want) P.push(spawn()); if (P.length > want) P.length = want;
      boT += ((bo ? 1 : 0) - boT) * .08;
      g.globalCompositeOperation = "source-over"; g.fillStyle = `rgba(0,0,0,${look === 3 ? .35 : .22})`; g.fillRect(0, 0, W, H);
      const base = Math.min(W, H) * (.05 + size * .11);
      for (const p of P) {
        if (look === 0) { p.vx += Math.sin(t * .3 + p.ph) * .00004 * sp; p.vy += -.00003 * sp; }
        else if (look === 1) { p.vy += .00022 * sp; p.vx += Math.sin(t + p.ph) * .00002; }
        else if (look === 2) { const dx = p.x - .5, dy = p.y - .5, r = Math.hypot(dx, dy) + .001; p.vx += (-dy / r) * .00018 * sp - dx * .00006; p.vy += (dx / r) * .00018 * sp - dy * .00006; }
        else { p.vx += (Math.random() - .5) * .0016 * sp; p.vy += (Math.random() - .5) * .0016 * sp; }
        p.vx *= .965; p.vy *= .965; p.x += p.vx * sp * 3; p.y += p.vy * sp * 3; p.a += p.spin * sp;
        if (p.y > 1.1) p.y = -.1; if (p.y < -.1) p.y = 1.1; if (p.x > 1.1) p.x = -.1; if (p.x < -.1) p.x = 1.1;
        const gl = glyphs[p.g]; if (!gl || !gl.tints.length) continue;
        const sz = base * p.s * (look === 3 ? 1 + .25 * Math.sin(t * 8 + p.ph) : 1);
        g.save(); g.translate(p.x * W, p.y * H); g.rotate(p.a); g.globalAlpha = .92; g.drawImage(gl.tints[p.c], -sz / 2, -sz / 2, sz, sz); g.restore();
      }
      if (title && titleC) { const th = Math.min(H * .62, W * .5 * titleC.height / titleC.width), tw = th * titleC.width / titleC.height;
        g.save(); g.globalAlpha = .96; g.shadowColor = PALS[pal][1][0]; g.shadowBlur = 24; g.globalCompositeOperation = "lighter"; g.drawImage(titleC, (W - tw) / 2, (H - th) / 2, tw, th); g.restore(); }
      if (boT > .01) { g.fillStyle = `rgba(0,0,0,${boT})`; g.fillRect(0, 0, W, H); }
      requestAnimationFrame(frame);
    }
    const check = () => { const want = vis && root && root.classList.contains("open") && !reduce; if (want && !run) { run = true; size_(); requestAnimationFrame(frame); } else if (!want) run = false; };
    new IntersectionObserver(([e]) => { vis = e.isIntersecting; check(); }, { root, threshold: .1 }).observe(A);
    addEventListener("hashchange", () => setTimeout(check, 60));
    addEventListener("resize", () => run && size_());
    if (reduce) { // one still frame
      const still = () => { size_(); run = true; frame(performance.now()); run = false; };
      setTimeout(() => sheet && still(), 800);
    }
  });

  /* ── keyboard shortcuts ── */
  const sheet = document.createElement("div"); sheet.className = "kb-sheet"; sheet.setAttribute("role", "dialog"); sheet.setAttribute("aria-label", "Keyboard shortcuts");
  sheet.innerHTML = '<div><h4>Keyboard shortcuts</h4><dl>' + [
    ["<kbd>J</kbd><kbd>K</kbd>", "Next or previous section"], ["<kbd>1</kbd>–<kbd>9</kbd>", "Jump to a section"], ["<kbd>←</kbd><kbd>→</kbd>", "Previous or next project, or step inside a viewer"],
    ["<kbd>Esc</kbd>", "Close the page"], ["<kbd>W</kbd>", "Work"], ["<kbd>P</kbd>", "Playground"], ["<kbd>A</kbd>", "About"], ["<kbd>H</kbd>", "Home"], ["<kbd>T</kbd>", "Black or white"], ["<kbd>?</kbd>", "This list"]
  ].map(([k, d]) => `<dt>${k}</dt><dd>${d}</dd>`).join("") + "</dl></div>";
  document.body.appendChild(sheet);
  sheet.addEventListener("click", () => sheet.classList.remove("open"));
  const hint = document.createElement("button"); hint.type = "button"; hint.className = "kb-hint"; hint.innerHTML = "<kbd>?</kbd> Shortcuts"; hint.onclick = () => sheet.classList.add("open");
  document.body.appendChild(hint);
  const secs = (c) => $$(".c-nav a", c).map((a) => document.getElementById(a.dataset.to.slice(1))).filter(Boolean);
  const goSec = (c, k) => { const s = secs(c); if (!s[k]) return; s[k].scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); };
  const curSec = (c) => { const s = secs(c); let on = 0; s.forEach((x, i) => { if (x.getBoundingClientRect().top < innerHeight * .4) on = i; }); return on; };
  addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.target.closest("input, textarea, select, [contenteditable]")) return;
    const c = openCase(), k = e.key;
    if (k === "?") { e.preventDefault(); sheet.classList.toggle("open"); return; }
    if (k === "Escape" && sheet.classList.contains("open")) { sheet.classList.remove("open"); e.stopImmediatePropagation(); return; }
    if (sheet.classList.contains("open")) sheet.classList.remove("open");
    const go = (h) => { location.hash = h; };
    if (k === "w" || k === "W") return go("work");
    if (k === "p" || k === "P") return go("playground");
    if (k === "a" || k === "A") return go("about");
    if (k === "h" || k === "H") return go("top");
    if (k === "t" || k === "T") { const b = $(".tabs .theme"); if (b) b.click(); return; }
    if (!c || c.classList.contains("view")) return;
    if (k === "j" || k === "J") { e.preventDefault(); goSec(c, curSec(c) + 1); }
    if (k === "k" || k === "K") { e.preventDefault(); goSec(c, Math.max(0, curSec(c) - 1)); }
    if (/^[1-9]$/.test(k)) { e.preventDefault(); goSec(c, +k - 1); }
  }, true);

  /* ── section rail ── */
  const rail = document.createElement("nav"); rail.className = "vrail"; rail.setAttribute("aria-label", "Sections"); document.body.appendChild(rail);
  let railFor = null;
  const buildRail = () => {
    const c = openCase();
    if (!c || c.classList.contains("view")) { rail.classList.remove("on"); railFor = null; return; }
    if (railFor === c) return; railFor = c;
    const links = $$(".c-nav a", c);
    rail.innerHTML = links.map((a, i) => `<a href="#${c.id}" data-i="${i}"><span>${a.textContent}</span></a>`).join("");
    rail.classList.toggle("on", links.length > 2);
    $$("a", rail).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); goSec(c, +a.dataset.i); }));
    c.addEventListener("scroll", () => { if (railFor !== c) return; const on = curSec(c); $$("a", rail).forEach((a, i) => a.classList.toggle("on", i === on)); }, { passive: true });
  };
  addEventListener("hashchange", () => setTimeout(buildRail, 80)); setTimeout(buildRail, 200);

  /* ── buttons that lean toward the pointer ── */
  if (fine && !reduce) {
    const sel = ".btn, .c-next b, .vtabs-b button, .vy-tog button, .or2-b button, .jk-b button, .atl-row button, .chip, .tabs a, [data-mag]";
    document.addEventListener("pointermove", (e) => {
      const el = e.target.closest(sel); if (!el) return;
      const r = el.getBoundingClientRect(), dx = (e.clientX - (r.left + r.width / 2)) / r.width, dy = (e.clientY - (r.top + r.height / 2)) / r.height;
      el.style.transform = `translate(${dx * 6}px, ${dy * 5}px)`; el.dataset.mag = "";
    }, { passive: true });
    document.addEventListener("pointerout", (e) => { const el = e.target.closest(sel); if (el && !el.contains(e.relatedTarget)) el.style.transform = ""; }, { passive: true });
  }

  /* bigger pictures open in the lightbox too */
  document.addEventListener("click", (e) => {
    const f = e.target.closest(".v31 .vg-i, .v31 .vgrid figure, .v31 .gd-p, .v31 .cmp2 figure, .v31 .hdc figure, .v31 .bcl figure, .v31 .rl figure, .v31 .pp-i, .v31 .vsteps .st-p, .v31 .gl2 figure, .v31 .ipad-i, .v31 .atl-sheet figure, .v31 .or-r, .v31 .trio figure");
    if (!f || f.closest(".vg.drag")) return;
    const img = $("img", f), lb = $(".lb"); if (!img || !lb) return;
    $("img", lb).src = img.currentSrc || img.src; $("img", lb).alt = img.alt; const cap = $("figcaption", f); $("p", lb).textContent = cap ? cap.textContent : img.alt; lb.classList.add("open");
  });
})();
