/* Case studies: drag (or use the arrow keys) to compare before and after. */
(function () {
  document.querySelectorAll("[data-cmp]").forEach((c) => {
    const r = c.querySelector("input");
    const set = () => c.style.setProperty("--p", r.value + "%");
    r.addEventListener("input", set);
    set();
  });
})();

/* Breakthroughs: pick a mode to see its home. */
(function () {
  document.querySelectorAll("[data-modes]").forEach((m) => {
    const bs = [...m.querySelectorAll('[role="tab"]')], ps = [...m.querySelectorAll('[role="tabpanel"]')];
    const go = (i) => {
      bs.forEach((b, j) => b.setAttribute("aria-selected", String(j === i)));
      ps.forEach((p, j) => p.classList.toggle("on", j === i));
      ps[i].querySelectorAll("img[loading=lazy]").forEach((im) => { im.loading = "eager"; });
    };
    const row = m.querySelector(".md-t"), sel = m.querySelector('[aria-selected="true"]');
    if (row && sel && row.scrollWidth > row.clientWidth) row.scrollLeft = Math.max(0, sel.offsetLeft - row.offsetLeft - 16);
    bs.forEach((b, i) => {
      b.addEventListener("click", () => go(i));
      b.addEventListener("keydown", (e) => {
        const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (!d) return; e.preventDefault(); const n = (i + d + bs.length) % bs.length; go(n); bs[n].focus();
      });
    });
  });
})();

/* Show Caller: the page runs like the tool. Space takes the next cue (section), Shift+Space goes back. */
(function () {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  addEventListener("keydown", (e) => {
    if (e.key !== " " || e.altKey || e.ctrlKey || e.metaKey) return;
    const c = document.querySelector("#show-caller.open"); if (!c) return;
    if (c.querySelector(".vx-sim.inview")) return;
    if (e.target.closest && e.target.closest("input, textarea, select, button, a, [contenteditable]")) return;
    if (document.querySelector("div.lb.open")) return;
    const secs = [...c.querySelectorAll(".cs-s")]; if (!secs.length) return;
    const top = c.getBoundingClientRect().top, pos = secs.map((s) => s.getBoundingClientRect().top - top);
    let i;
    if (e.shiftKey) { i = 0; pos.forEach((p, k) => { if (p < -10) i = k; }); }
    else { i = pos.findIndex((p) => p > 70); if (i < 0) return; }
    e.preventDefault();
    secs[i].scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
  });
})();

/* v34 showcase: scroll stories, switches, the simulator's keys, the card that opens. */
(function () {
  const eager = (el) => el.querySelectorAll("img[loading=lazy]").forEach((im) => { im.loading = "eager"; });
  const show = (root, k) => {
    root.querySelectorAll(".vx-f, .vx-say").forEach((f) => {
      const on = f.dataset.k === k; f.classList.toggle("on", on); if (!on) return; eager(f);
      const bar = f.dataset.url && f.closest(".vx-browser"); if (bar) bar.querySelector(".vx-bar span").innerHTML = f.dataset.url;
    });
  };

  /* scroll stories: the step in the middle of the screen picks the real screen beside it */
  document.querySelectorAll("[data-story]").forEach((st) => {
    const steps = [...st.querySelectorAll(".vx-step")], stick = st.querySelector(".vx-stick");
    const set = (s) => { steps.forEach((x) => x.classList.toggle("on", x === s)); show(stick, s.dataset.k); };
    if (steps[0]) set(steps[0]);
    const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && set(e.target)), { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach((s) => io.observe(s));
  });

  /* switches: buttons change the real screen; some also listen to keys while on screen */
  document.querySelectorAll("[data-sw]").forEach((sw) => {
    const bs = [...sw.querySelectorAll("[data-go]")];
    const go = (k) => { bs.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.go === k))); show(sw, k); };
    bs.forEach((b) => b.addEventListener("click", () => go(b.dataset.go)));
    if (!sw.dataset.keys) return;
    const map = JSON.parse(sw.dataset.keys);
    new IntersectionObserver(([e]) => sw.classList.toggle("inview", e.isIntersecting), { threshold: 0.35 }).observe(sw);
    addEventListener("keydown", (e) => {
      if (!sw.classList.contains("inview") || !sw.closest(".case.open")) return;
      if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
      if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
      if (document.querySelector("div.lb.open")) return;
      const k = map[e.key] || map[e.key.toLowerCase()]; if (!k) return;
      e.preventDefault(); e.stopImmediatePropagation(); go(k);
      const b = bs.find((x) => x.dataset.go === k); if (b) { b.classList.add("hit"); setTimeout(() => b.classList.remove("hit"), 160); }
    }, true);
  });

  /* the Osai card opens and closes */
  document.querySelectorAll(".vx-flip").forEach((f) => f.addEventListener("click", () => { f.classList.toggle("open"); f.setAttribute("aria-pressed", String(f.classList.contains("open"))); }));
})();

/* v37 scroll scenes: --p runs 0..1 through each scene; children [data-i] get .in up to the step and .now on it. */
(function () {
  const sc = [...document.querySelectorAll("[data-scrub]")];
  if (!sc.length) return;
  let busy = false;
  const run = () => {
    busy = false;
    const vh = innerHeight;
    sc.forEach((el) => {
      if (!el.closest(".case.open")) return;
      const r = el.getBoundingClientRect();
      if (r.bottom < -vh || r.top > vh * 2) return;
      if (!el.dataset.ok) { el.dataset.ok = 1; el.querySelectorAll("img[loading=lazy]").forEach((im) => { im.loading = "eager"; }); }
      const span = r.height - vh;
      const p = Math.max(0, Math.min(1, span > 0 ? -r.top / span : 0));
      el.style.setProperty("--p", p.toFixed(4));
      const n = +el.dataset.n;
      if (!n) return;
      const st = Math.min(n - 1, Math.floor(p * n * 0.999));
      if (el.dataset.step === String(st)) return;
      el.dataset.step = st;
      el.querySelectorAll("[data-i]").forEach((c) => { const i = +c.dataset.i; c.classList.toggle("in", i <= st); c.classList.toggle("now", i === st); });
    });
  };
  const ask = () => { if (!busy) { busy = true; requestAnimationFrame(run); } };
  document.addEventListener("scroll", ask, true);
  addEventListener("resize", ask);
  addEventListener("hashchange", () => setTimeout(run, 900));
  sc.forEach((el) => { el.dataset.step = "-1"; });
  setTimeout(run, 900);
})();
