/* Live rebuilds: record player, gatefold card, Osai mint flow, OutReach app. */
(function () {
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => [...el.querySelectorAll(q)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* QR-like code: real finder patterns, seeded modules */
  $$("svg[data-qr]").forEach((svg, k) => {
    let s = 7 + k * 13; const rnd = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
    const N = 25, on = [];
    const finder = (x, y) => { for (let i = 0; i < 7; i++) for (let j = 0; j < 7; j++) { const e = i === 0 || j === 0 || i === 6 || j === 6, c = i >= 2 && i <= 4 && j >= 2 && j <= 4; if (e || c) on.push([x + i, y + j]); } };
    const inF = (x, y) => (x < 8 && y < 8) || (x > N - 9 && y < 8) || (x < 8 && y > N - 9);
    finder(0, 0); finder(N - 7, 0); finder(0, N - 7);
    for (let x = 0; x < N; x++) for (let y = 0; y < N; y++) if (!inF(x, y) && rnd() > .52) on.push([x, y]);
    svg.innerHTML = on.map(([x, y]) => `<rect x="${x}" y="${y}" width="1.02" height="1.02"/>`).join("");
    svg.setAttribute("fill", "#16271b");
  });

  /* record player */
  $$("[data-tt]").forEach((tt) => {
    const now = $("[data-tt-now]", tt); let side = "a";
    const label = () => (now.textContent = tt.classList.contains("play") ? `Playing · Side ${side.toUpperCase()}` : `Paused · Side ${side.toUpperCase()}`);
    $("[data-tt-play]", tt).addEventListener("click", () => { tt.classList.toggle("play"); label(); });
    $$("[data-side]", tt).forEach((b) => b.addEventListener("click", () => {
      side = b.dataset.side; tt.dataset.side = side; $$("[data-side]", tt).forEach((x) => x.classList.toggle("on", x === b));
      if (tt.classList.contains("play")) { tt.classList.remove("play"); setTimeout(() => { tt.classList.add("play"); label(); }, 700); }
      label();
    }));
  });

  /* gatefold card */
  const typeInto = (spans, digits, delay = 140) => { spans.forEach((s) => (s.textContent = "")); [...digits].forEach((d, i) => setTimeout(() => (spans[i].textContent = d), reduce ? 0 : 400 + i * delay)); };
  $$("[data-gate]").forEach((g) => {
    const btn = g.parentElement.querySelector("[data-gate-btn]");
    const toggle = () => { const o = g.classList.toggle("open"); if (btn) btn.textContent = o ? "Close card" : "Open card"; if (o) typeInto($$("[data-key] span", g), "481927", 120); };
    g.addEventListener("click", (e) => { if (!g.classList.contains("open")) toggle(); });
    g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
    if (btn) btn.addEventListener("click", toggle);
  });

  /* Osai mint prototype */
  $$("[data-proto].ok-proto").forEach((p) => {
    const sc = $$(".m-sc", p), dots = $$(".m-dots i", p), steps = $$(".proto-steps li", p); let cur = -1, timers = [];
    const clear = () => { timers.forEach(clearTimeout); timers.forEach(clearInterval); timers = []; };
    function go(i) {
      i = Math.max(0, Math.min(sc.length - 1, i)); if (i === cur) return; clear();
      sc.forEach((s, j) => { s.classList.toggle("on", j === i); s.classList.toggle("gone", j < i); });
      dots.forEach((d, j) => d.classList.toggle("on", j === i)); steps.forEach((d, j) => d.classList.toggle("on", j === i)); cur = i;
      const s = sc[i], k = s.dataset.sc;
      if (k === "key") { const sp = $$(".m-key span", s); sp.forEach((x) => { x.textContent = ""; x.classList.remove("cur"); });
        [..."481927"].forEach((d, j) => timers.push(setTimeout(() => { sp.forEach((x) => x.classList.remove("cur")); sp[j].textContent = d; if (sp[j + 1]) sp[j + 1].classList.add("cur"); }, 350 + j * 230))); }
      if (k === "mint") { s.classList.remove("minted"); const c = $("circle.p", s), n = $("[data-ring-n]", s); let v = 0;
        const t = setInterval(() => { v = Math.min(100, v + 2.5); c.style.strokeDashoffset = 327 * (1 - v / 100); n.textContent = Math.round(v) + "%"; if (v >= 100) { clearInterval(t); n.textContent = "✓"; s.classList.add("minted"); } }, reduce ? 1 : 40); timers.push(t); }
      if (k === "play") { const bar = $("[data-bar]", s), pp = $("[data-pp]", s); let v = 0, on = false;
        pp.onclick = () => { on = !on; pp.textContent = on ? "❚❚" : "▶"; };
        const t = setInterval(() => { if (on) { v = (v + .4) % 100; bar.style.width = v + "%"; } }, 100); timers.push(t); }
    }
    $$("[data-next]", p).forEach((b) => b.addEventListener("click", () => go(cur + 1)));
    steps.forEach((li, j) => li.addEventListener("click", () => go(j)));
    dots.forEach((d, j) => { d.style.cursor = "pointer"; d.addEventListener("click", () => go(j)); });
    let x0 = null; const ph = $(".phone-in", p);
    ph.addEventListener("pointerdown", (e) => (x0 = e.clientX));
    ph.addEventListener("pointerup", (e) => { if (x0 === null) return; const dx = e.clientX - x0; if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1)); x0 = null; });
    go(0);
  });

  /* OutReach app */
  const orPhone = $(".or-phone");
  if (orPhone) {
    const scs = $$(".o-sc", orPhone), dock = $$(".o-dock button", orPhone), toastBox = $("[data-toast-box]", orPhone);
    const parent = { article: "news", map: "volunteer", sos: "home" };
    const doorOf = { home: "home", news: "news", article: "news", volunteer: "volunteer", map: "volunteer", sos: "sos", menu: "" };
    let tt;
    function show(k, fromOutside) {
      toastBox.classList.remove("on");
      scs.forEach((s) => { const on = s.dataset.osc === k; s.classList.toggle("on", on); if (on) s.scrollTop = 0; });
      const tab = parent[k] || k; dock.forEach((b) => b.classList.toggle("on", b.dataset.or === tab));
      $$(".or-doors li").forEach((li) => li.classList.toggle("on", li.dataset.or === doorOf[k]));
      $$(".o-tree button").forEach((b) => b.classList.toggle("on", b.dataset.or === k));
      const sos = $(".o-hold", orPhone); if (k === "sos") sos.classList.remove("sent");
      if (fromOutside) { const r = orPhone.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) orPhone.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" }); }
    }
    document.addEventListener("click", (e) => {
      const t = e.target.closest("[data-or]"); if (t) { show(t.dataset.or, !orPhone.contains(t)); return; }
      const m = e.target.closest("[data-toast]"); if (m && orPhone.contains(m)) { toastBox.textContent = m.dataset.toast; toastBox.classList.add("on"); clearTimeout(tt); tt = setTimeout(() => toastBox.classList.remove("on"), 2600); }
    });
    // hold to send
    const hb = $("[data-hold]", orPhone);
    if (hb) {
      const c = $("circle.p", hb), box = hb.closest(".o-hold"); let raf, t0;
      const stop = () => { cancelAnimationFrame(raf); if (!box.classList.contains("sent")) c.style.strokeDashoffset = 340; };
      const step = (now) => { const k = Math.min(1, (now - t0) / 1400); c.style.strokeDashoffset = 340 * (1 - k); if (k < 1) raf = requestAnimationFrame(step); else { box.classList.add("sent"); $("b", hb).textContent = "SENT"; if (navigator.vibrate) navigator.vibrate(60); } };
      hb.addEventListener("pointerdown", (e) => { e.preventDefault(); if (box.classList.contains("sent")) { box.classList.remove("sent"); $("b", hb).textContent = "HOLD"; c.style.strokeDashoffset = 340; return; } t0 = performance.now(); raf = requestAnimationFrame(step); });
      ["pointerup", "pointerleave", "pointercancel"].forEach((ev) => hb.addEventListener(ev, stop));
      hb.addEventListener("contextmenu", (e) => e.preventDefault());
    }
    show("home");
  }

  /* copy swatches */
  document.addEventListener("click", (e) => { const b = e.target.closest("[data-copy]"); if (!b) return; try { navigator.clipboard.writeText(b.dataset.copy); } catch (er) {} b.classList.add("copied"); setTimeout(() => b.classList.remove("copied"), 1600); });

  /* counters and bars */
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return; const el = e.target; io.unobserve(el);
    if (el.classList.contains("split-bar")) { el.classList.add("in"); return; }
    const to = +el.dataset.count, t0 = performance.now();
    const f = (now) => { const k = Math.min(1, (now - t0) / 1400), v = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(to * v); if (k < 1) requestAnimationFrame(f); };
    reduce ? (el.textContent = to) : requestAnimationFrame(f);
  }), { threshold: .4 });
  $$("[data-count], .split-bar").forEach((el) => io.observe(el));
})();

