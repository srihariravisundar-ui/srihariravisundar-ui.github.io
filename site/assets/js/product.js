/* PayDay: the pay run, rebuilt. Stepper (shipped) and accordion (rejected). */
(function () {
  document.querySelectorAll("[data-payrun]").forEach((r) => {
    const tabs = [...r.querySelectorAll(".pr-steps button")], panes = [...r.querySelectorAll(".pr-pane")];
    const pos = r.querySelector(".pr-pos"), prev = r.querySelector("[data-prev]"), next = r.querySelector(".pr-nav [data-next]");
    let at = 0, done = 0;
    function show(i) {
      at = Math.max(0, Math.min(i, done));
      tabs.forEach((t, j) => { t.parentElement.className = j < done && j !== at ? "done" : j === at ? "now" : j > done ? "locked" : "done"; t.disabled = j > done; });
      panes.forEach((p, j) => (p.hidden = j !== at));
      pos.textContent = "Step " + (at + 1) + " of " + panes.length;
      prev.disabled = at === 0;
      const last = at === panes.length - 1;
      next.hidden = at === 2;  /* pre-payment has its own two buttons */
      next.textContent = last ? "Start over" : "Finalize & continue";
    }
    function advance() {
      if (at === panes.length - 1) { done = 0; return show(0); }
      done = Math.max(done, at + 1); show(at + 1);
    }
    tabs.forEach((t, j) => t.addEventListener("click", () => show(j)));
    prev.addEventListener("click", () => show(at - 1));
    r.querySelectorAll("[data-next]").forEach((b) => b.addEventListener("click", advance));
    const rb = r.querySelector("[data-rollback]");
    if (rb) rb.addEventListener("click", () => { done = 1; show(1); });
    show(0);

    /* accordion: anything can be opened, in any order, which is the problem */
    const modes = [...r.querySelectorAll("[data-mode]")], step = r.querySelector(".pr-step"), accs = r.querySelector(".pr-accs");
    modes.forEach((m) => m.addEventListener("click", () => {
      const a = m.dataset.mode === "acc";
      modes.forEach((x) => { x.classList.toggle("on", x === m); x.setAttribute("aria-pressed", x === m); });
      step.hidden = a; accs.hidden = !a;
    }));
    const ds = [...r.querySelectorAll(".pr-acc")];
    ds.forEach((d, j) => d.addEventListener("toggle", () => {
      const w = d.querySelector(".pr-warn"); if (!w) return;
      const earlierClosed = j > 0 && !ds[j - 1].dataset.seen;
      w.hidden = !(d.open && earlierClosed);
      if (d.open) d.dataset.seen = 1;
    }));
  });
})();
