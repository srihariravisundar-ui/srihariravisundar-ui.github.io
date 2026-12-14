/* Case studies: drag (or use the arrow keys) to compare before and after. */
(function () {
  document.querySelectorAll("[data-cmp]").forEach((c) => {
    const r = c.querySelector("input");
    const set = () => c.style.setProperty("--p", r.value + "%");
    r.addEventListener("input", set);
    set();
  });
})();
