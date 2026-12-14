/* Case studies: a numbered pin on an element and its note light up together,
   on hover, on keyboard focus of the note, or on tap. */
(function () {
  function light(dec, p) {
    document.querySelectorAll(".dec .on[data-p]").forEach((x) => x.classList.remove("on"));
    if (!dec || !p) return;
    dec.querySelectorAll('[data-p="' + p + '"]').forEach((x) => x.classList.add("on"));
  }
  function from(e) {
    const t = e.target.closest && e.target.closest(".dec [data-p]");
    return t ? [t.closest(".dec"), t.dataset.p] : [null, null];
  }
  document.addEventListener("pointerover", (e) => { if (e.pointerType === "mouse") light(...from(e)); });
  document.addEventListener("click", (e) => { const [d, p] = from(e); if (d) { e.stopPropagation(); light(d, p); } }, true);
  document.querySelectorAll(".dec-pins li").forEach((li) => {
    li.tabIndex = 0;
    li.addEventListener("focus", () => light(li.closest(".dec"), li.dataset.p));
    li.addEventListener("blur", () => light());
  });
})();
