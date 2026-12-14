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
