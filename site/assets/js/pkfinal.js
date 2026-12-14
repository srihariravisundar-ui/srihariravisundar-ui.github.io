/* PK Final — a browser recreation of the show visuals.
   The real thing is an ISF shader in Resolume driven from an iPad; this rebuilds its idea in Canvas 2D:
   glyphs from the hand-drawn tour atlas, moved as weather, with the same looks, palettes and faders. */
window.PKFinal = function (root) {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cv = root.querySelector("canvas"), g = cv.getContext("2d");
  // glyph cells measured from the atlas (1600 × 900): 4 columns × 4 rows
  const COLS = [[25, 204], [235, 417], [472, 653], [695, 864]];
  const ROWS = [[[53, 167], [243, 434], [468, 651], [753, 815]], [[29, 186], [249, 413], [466, 640], [767, 816]], [[48, 171], [250, 398], [474, 634], [715, 833]], [[25, 152], [250, 416], [479, 651], [717, 821]]];
  const CELLS = [];
  COLS.forEach(([x0, x1], c) => ROWS[c].forEach(([y0, y1]) => CELLS.push({ x: x0, y: y0, w: x1 - x0, h: y1 - y0 })));
  const PALS = {
    SUNDAY: ["#ffd166", "#ef476f", "#06d6a0"], GOLD: ["#ffd700", "#ffb000", "#fff1b0"], SUNSET: ["#ff6b35", "#f7c59f", "#d7263d"], OCEAN: ["#00b4d8", "#0077b6", "#90e0ef"],
    EMBER: ["#ff4800", "#ff9e00", "#9d0208"], PAPER: ["#f5f0e6", "#d6cfc2", "#ffffff"], ICE: ["#e0fbfc", "#98c1d9", "#ffffff"], CUSTOM: ["#ff3d00", "#ffffff", "#00e5ff"],
    FOREST: ["#52b788", "#95d5b2", "#d8f3dc"], ROSE: ["#ff8fab", "#ffc2d1", "#fb6f92"], VIOLET: ["#9d4edd", "#c77dff", "#e0aaff"], AURORA: ["#00f5d4", "#9b5de5", "#f15bb5"],
    CANDLE: ["#ffb703", "#fb8500", "#fff3b0"], MONO: ["#ffffff", "#bbbbbb", "#777777"], CORAL: ["#ff7f50", "#ffb4a2", "#e5989b"], INDIGO: ["#4361ee", "#4cc9f0", "#7209b7"],
  };
  const LOOKS = ["CALM", "RAIN", "SNOW", "ORBIT", "SWIRL", "STORM", "BOUNCE", "BREATHE", "MIRROR", "KALEIDO", "DREAM", "SPARSE"];
  const S = { look: "CALM", pal: "AURORA", energy: .5, density: .5, speed: .45, size: .5, trails: .35, glow: .4, black: false, beat: 0, bpm: 0 };

  /* atlas → white alpha mask → one tinted sheet per colour */
  const SC = 0.5; let mask = null; const tints = {};
  const img = new Image(); img.src = root.dataset.atlas;
  img.onload = () => {
    const m = document.createElement("canvas"); m.width = img.width * SC; m.height = img.height * SC;
    const mg = m.getContext("2d", { willReadFrequently: true }); mg.drawImage(img, 0, 0, m.width, m.height);
    try {
      const d = mg.getImageData(0, 0, m.width, m.height), p = d.data;
      for (let i = 0; i < p.length; i += 4) { const l = (p[i] + p[i + 1] + p[i + 2]) / 3; p[i] = p[i + 1] = p[i + 2] = 255; p[i + 3] = 255 - l; }
      mg.putImageData(d, 0, 0); mask = m; seed(); if (reduce) draw();
    } catch (e) {}
  };
  const tint = (col) => {
    if (tints[col]) return tints[col];
    const t = document.createElement("canvas"); t.width = mask.width; t.height = mask.height;
    const tg = t.getContext("2d"); tg.drawImage(mask, 0, 0); tg.globalCompositeOperation = "source-in"; tg.fillStyle = col; tg.fillRect(0, 0, t.width, t.height);
    return (tints[col] = t);
  };

  let W = 0, H = 0, P = [], t = 0, vis = false, pulse = 0;
  const size = () => { const r = cv.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); };
  const seed = () => {
    const n = Math.round(30 + S.density * 220);
    P = Array.from({ length: n }, (_, i) => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5), vy: (Math.random() - .5), a: Math.random() * 6.283, r: 30 + Math.random() * Math.min(W, H) * .48,
      s: .5 + Math.random(), c: (Math.random() * 16) | 0, k: i % 3, rot: (Math.random() - .5) * .6, ph: Math.random() * 6.283 }));
  };
  function draw() {
    if (!mask) return;
    t += 1;
    const sp = (.2 + S.speed * 2.2) * (.6 + S.energy * .8), L = S.look, cx = W / 2, cy = H / 2;
    g.globalCompositeOperation = "source-over";
    g.fillStyle = `rgba(0,0,0,${S.black ? .25 : 1 - S.trails * .9})`; g.fillRect(0, 0, W, H);
    if (S.black) return;
    pulse *= .9;
    const cols = PALS[S.pal];
    g.globalCompositeOperation = S.glow > .5 ? "lighter" : "source-over";
    const base = (Math.min(W, H) / 900) * (24 + S.size * 70);
    const half = L === "MIRROR" || L === "KALEIDO";
    for (const p of P) {
      if (L === "CALM" || L === "SPARSE" || L === "DREAM") { p.x += Math.cos(p.a + t * .004) * sp * .35 * p.s; p.y += Math.sin(p.a * 1.3 + t * .003) * sp * .35 * p.s; }
      else if (L === "RAIN") { p.y += sp * 2.2 * p.s; p.x += Math.sin(t * .01 + p.ph) * .3; }
      else if (L === "SNOW") { p.y += sp * .7 * p.s; p.x += Math.sin(t * .02 + p.ph) * sp * .6; }
      else if (L === "ORBIT") { p.a += sp * .006 / p.s; p.x = cx + Math.cos(p.a) * p.r * 1.5; p.y = cy + Math.sin(p.a) * p.r * .75; }
      else if (L === "SWIRL") { p.a += sp * .01 / p.s; p.r += Math.sin(t * .01 + p.ph) * .6; p.x = cx + Math.cos(p.a) * p.r; p.y = cy + Math.sin(p.a) * p.r; }
      else if (L === "STORM") { p.x += sp * 3.2 * p.s; p.y += sp * 1.1 * p.s + Math.sin(t * .05 + p.ph) * 2; }
      else if (L === "BOUNCE") { p.x += p.vx * sp * 3; p.y += p.vy * sp * 3; if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1; }
      else if (L === "BREATHE") { const k = 1 + Math.sin(t * .02 * sp) * .3; p.x = cx + Math.cos(p.a) * p.r * 1.4 * k; p.y = cy + Math.sin(p.a) * p.r * .8 * k; }
      else { p.x += p.vx * sp * .8; p.y += p.vy * sp * .8; }
      if (p.x < -80) p.x = W + 60; if (p.x > W + 80) p.x = -60; if (p.y < -80) p.y = H + 60; if (p.y > H + 80) p.y = -60;
      if (L === "SPARSE" && p.k) continue;
      if (half && p.x > cx) continue;
      if (L === "KALEIDO" && p.y > cy) continue;
      const cell = CELLS[p.c], sh = tint(cols[p.k]);
      const sz = base * p.s * (1 + pulse * .6) * (L === "DREAM" ? 1.6 : 1);
      const w = sz * (cell.w / cell.h) * .8, h = sz * .8;
      g.globalAlpha = L === "DREAM" ? .35 : .55 + S.glow * .45;
      g.save(); g.translate(p.x, p.y); g.rotate(p.rot + (L === "SWIRL" ? p.a : 0));
      g.drawImage(sh, cell.x * SC, cell.y * SC, cell.w * SC, cell.h * SC, -w / 2, -h / 2, w, h);
      g.restore();
    }
    g.globalAlpha = 1; g.globalCompositeOperation = "source-over";
    if (half) {
      g.save(); g.translate(W, 0); g.scale(-1, 1); g.drawImage(cv, 0, 0, cv.width / 2, cv.height, 0, 0, W / 2, H); g.restore();
      if (L === "KALEIDO") { g.save(); g.translate(0, H); g.scale(1, -1); g.drawImage(cv, 0, 0, cv.width, cv.height / 2, 0, 0, W, H / 2); g.restore(); }
    }
  }
  const loop = () => { if (vis) draw(); requestAnimationFrame(loop); };
  size(); new ResizeObserver(() => { size(); if (mask) seed(); }).observe(cv);
  new IntersectionObserver((e) => (vis = e[0].isIntersecting)).observe(cv);
  if (!reduce) requestAnimationFrame(loop);

  /* controls */
  const lk = root.querySelector("[data-looks]"), pl = root.querySelector("[data-pals]"), pn = root.querySelector("[data-pname]");
  lk.innerHTML = LOOKS.map((l) => `<button type="button" aria-pressed="${l === S.look}" data-l="${l}">${l}</button>`).join("");
  lk.addEventListener("click", (e) => { const b = e.target.closest("button"); if (!b) return; S.look = b.dataset.l; lk.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b)); seed(); if (reduce) draw(); });
  pl.innerHTML = Object.entries(PALS).map(([n, c]) => `<button type="button" aria-label="${n}" title="${n}" aria-pressed="${n === S.pal}" data-p="${n}" style="background:linear-gradient(135deg,${c[0]} 0 50%,${c[1]} 50% 80%,${c[2]} 80%)"></button>`).join("");
  pn.textContent = "Palette · " + S.pal;
  pl.addEventListener("click", (e) => { const b = e.target.closest("button"); if (!b) return; S.pal = b.dataset.p; pl.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b)); pn.textContent = "Palette · " + S.pal; if (reduce) draw(); });
  root.querySelectorAll("input[data-f]").forEach((r) => { r.value = S[r.dataset.f] * 100; r.addEventListener("input", () => { S[r.dataset.f] = r.value / 100; if (r.dataset.f === "density") seed(); if (reduce) draw(); }); });
  let taps = [];
  root.querySelector("[data-tap]").addEventListener("click", () => { const now = performance.now(); taps = taps.filter((x) => now - x < 3000); taps.push(now); pulse = 1; });
  root.querySelector("[data-burst]").addEventListener("click", () => { pulse = 1.6; P.forEach((p) => { const a = Math.atan2(p.y - H / 2, p.x - W / 2); p.x += Math.cos(a) * 60; p.y += Math.sin(a) * 60; }); });
  const bo = root.querySelector("[data-bo]");
  bo.addEventListener("click", () => { S.black = !S.black; bo.setAttribute("aria-pressed", S.black); });
};
