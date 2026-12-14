/* Playground art: a lightbox that shows each piece whole, with its caption,
   and steps through the section with arrows, keys or a swipe. */
(function () {
  const all = [...document.querySelectorAll(".aw-i")];
  if (!all.length) return;
  const box = document.createElement("div");
  box.className = "alb"; box.hidden = true;
  box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Artwork");
  box.innerHTML = '<button type="button" class="alb-x" aria-label="Close">×</button>' +
    '<button type="button" class="alb-p" aria-label="Previous">←</button>' +
    '<figure><img alt=""><figcaption><b></b><span></span><i></i></figcaption></figure>' +
    '<button type="button" class="alb-n" aria-label="Next">→</button>';
  document.body.appendChild(box);
  const im = box.querySelector("img"), tt = box.querySelector("figcaption b"), mt = box.querySelector("figcaption span"), ct = box.querySelector("figcaption i");
  let set = [], at = 0, from = null;

  function show(i) {
    at = (i + set.length) % set.length;
    const f = set[at], src = f.querySelector("img");
    im.src = src.currentSrc || src.src; im.alt = src.alt;
    tt.textContent = f.querySelector("figcaption b").textContent;
    const m = f.querySelector("figcaption span"); mt.textContent = m ? m.textContent : "";
    const g = f.closest(".aw-g"), gn = g ? g.querySelector(".aw-gh b").textContent : "";
    ct.textContent = (gn ? gn + " · " : "") + (at + 1) + " / " + set.length;
  }
  function open(f) {
    set = all.filter((x) => x.dataset.sec === f.dataset.sec); from = document.activeElement;
    show(set.indexOf(f)); box.hidden = false; requestAnimationFrame(() => box.classList.add("on"));
    box.querySelector(".alb-x").focus();
  }
  function close() { box.classList.remove("on"); box.hidden = true; if (from) from.focus(); }

  document.addEventListener("click", (e) => { const b = e.target.closest(".aw-im"); if (b) open(b.closest(".aw-i")); });
  box.querySelector(".alb-x").addEventListener("click", close);
  box.querySelector(".alb-p").addEventListener("click", () => show(at - 1));
  box.querySelector(".alb-n").addEventListener("click", () => show(at + 1));
  box.addEventListener("click", (e) => { if (e.target === box) close(); });
  addEventListener("keydown", (e) => {
    if (box.hidden) return;
    if (e.key === "Escape") { e.stopPropagation(); close(); }
    if (e.key === "ArrowRight") { e.preventDefault(); show(at + 1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); show(at - 1); }
  }, true);
  let x0 = null;
  box.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener("touchend", (e) => { if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(at + (dx < 0 ? 1 : -1)); x0 = null; });
})();
