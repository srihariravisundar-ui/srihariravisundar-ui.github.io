/* v18: Work filters, "What I do" links into a filtered Work list, copy email. */
(function () {
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => [...el.querySelectorAll(q)];
  const grid = $(".wk-grid"); if (!grid) return;
  const cards = $$(".wk-c", grid), chips = $$("#work .chip"), only = $("#only-cases"), empty = $("#work .empty");
  let f = "all";
  function apply() {
    let n = 0;
    cards.forEach((c) => { const ok = (f === "all" || c.dataset.cat.split(" ").includes(f)) && (!only.checked || c.dataset.case === "1"); c.hidden = !ok; if (ok) { n++; c.classList.add("in"); } });
    chips.forEach((b) => { const on = b.dataset.f === f; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });
    empty.hidden = n > 0;
  }
  chips.forEach((b) => b.addEventListener("click", () => { f = b.dataset.f; apply(); }));
  only.addEventListener("change", apply);
  document.addEventListener("click", (e) => { const a = e.target.closest("[data-filter]"); if (a) { f = a.dataset.filter; only.checked = false; apply(); } });
  apply();

  document.addEventListener("click", async (e) => {
    const b = e.target.closest(".copy"); if (!b) return;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Copied"; }
    catch (er) { const m = b.previousElementSibling; const r = document.createRange(); r.selectNodeContents(m); const s = getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = "Selected"; }
    setTimeout(() => (b.textContent = "Copy"), 1800);
  });
})();

/* More work: a carousel that drifts on its own, stops while you hover, touch or tab into it, and can be scrolled by hand. */
(function () {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-car]").forEach((car) => {
    const sc = car.querySelector(".car-t"); if (!sc) return;
    let on = false, hold = 0, last = 0, acc = 0, raf = 0;
    const half = () => sc.scrollWidth / 2;
    const item = () => { const c = sc.querySelector(".card"); return c ? c.getBoundingClientRect().width + 16 : 300; };
    const pause = (ms) => { hold = ms === Infinity ? Infinity : performance.now() + ms; };
    const step = (now) => {
      raf = 0; if (!on) return;
      const dt = Math.min(64, now - (last || now)); last = now;
      if (!reduce && now > hold && !document.body.classList.contains("in-case")) {
        acc += dt * .04; const px = Math.floor(acc);
        if (px) { acc -= px; sc.scrollLeft += px; if (sc.scrollLeft >= half()) sc.scrollLeft -= half(); }
      }
      raf = requestAnimationFrame(step);
    };
    const go = () => { if (!raf) { last = 0; raf = requestAnimationFrame(step); } };
    new IntersectionObserver(([e]) => { on = e.isIntersecting; if (on) go(); }).observe(sc);
    sc.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") pause(Infinity); });
    sc.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") pause(900); });
    ["touchstart", "wheel", "pointerdown"].forEach((t) => sc.addEventListener(t, () => pause(4000), { passive: true }));
    sc.addEventListener("focusin", () => pause(Infinity));
    sc.addEventListener("focusout", () => pause(1500));
    sc.addEventListener("scroll", () => { if (performance.now() < hold && hold !== Infinity) { if (sc.scrollLeft >= half()) sc.scrollLeft -= half(); else if (sc.scrollLeft <= 0) sc.scrollLeft += half(); } }, { passive: true });
    const move = (dir) => { pause(5000); if (dir < 0 && sc.scrollLeft < item()) sc.scrollLeft += half(); sc.scrollBy({ left: dir * item(), behavior: reduce ? "auto" : "smooth" }); };
    const p = car.querySelector(".prev"), n = car.querySelector(".next");
    if (p) p.addEventListener("click", () => move(-1));
    if (n) n.addEventListener("click", () => move(1));
  });
})();
