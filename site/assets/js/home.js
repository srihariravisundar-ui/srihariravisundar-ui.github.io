/* Home: Work dropdown, black/white switch, live shader tiles. */
(function () {
  const $ = (q, el = document) => el.querySelector(q);
  const $$ = (q, el = document) => [...el.querySelectorAll(q)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Work dropdown (opens above the tab bar) */
  const wk = $(".tabs .wk"), dd = $("#workmenu");
  if (wk && dd) {
    const set = (o) => { dd.classList.toggle("open", o); dd.hidden = !o; wk.setAttribute("aria-expanded", o); };
    wk.addEventListener("click", (e) => { e.preventDefault(); set(!dd.classList.contains("open")); });
    dd.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
    document.addEventListener("click", (e) => { if (!dd.contains(e.target) && !wk.contains(e.target)) set(false); });
    addEventListener("keydown", (e) => { if (e.key === "Escape") set(false); });
    addEventListener("hashchange", () => set(false));
  }

  /* black / white */
  const th = $(".tabs .theme");
  if (th) th.addEventListener("click", () => {
    const light = document.documentElement.dataset.theme !== "light";
    if (light) document.documentElement.dataset.theme = "light"; else delete document.documentElement.dataset.theme;
    try { localStorage.setItem("yaali-theme", light ? "light" : "dark"); } catch (e) {}
  });

  /* light the right tab on discipline / playground pages */
  const tabsA = $$('.tabs a[href^="#"]'), pill = $(".tabs .pill");
  const lit = (a) => { if (!a) return; tabsA.forEach((x) => x.classList.toggle("on", x === a)); pill.style.left = a.offsetLeft + "px"; pill.style.width = a.offsetWidth + "px"; };
  const syncTab = () => { const id = location.hash.slice(1), el = id && document.getElementById(id); if (el && el.classList.contains("view")) lit($(`.tabs a[href="#${id}"]`)); else if (!el || !el.classList.contains("case")) lit($('.tabs a[href="#top"]')); };
  addEventListener("hashchange", () => setTimeout(syncTab, 30)); setTimeout(syncTab, 60);

  /* live shader tiles */
  const VS = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
  const HEAD = "precision mediump float;uniform vec2 r;uniform float t;uniform vec2 m;uniform float s;" +
    "float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7))+s)*43758.5453);}" +
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}" +
    "float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}";
  const FS = {
    flow: "void main(){vec2 u=gl_FragCoord.xy/r;vec2 p=u*vec2(r.x/r.y,1.)*2.2;float k=fbm(p+vec2(t*.05,-t*.03)+fbm(p*1.4-t*.04)*1.6+m*.6);" +
      "float b=smoothstep(.25,.95,sin(k*9.+u.y*3.-t*.4)*.5+.5);vec3 c=mix(vec3(.01,.02,.04),vec3(.05,.55,.45),b);c=mix(c,vec3(.55,.35,.95),smoothstep(.55,.9,k)*.7);c+=vec3(.9,1.,.7)*pow(b,8.)*.25;c*=1.-.6*length(u-.5);gl_FragColor=vec4(c,1.);}",
    rings: "void main(){vec2 u=(gl_FragCoord.xy-.5*r)/r.y;vec2 a=vec2(sin(t*.3),cos(t*.23))*.35,b=vec2(cos(t*.27+1.),sin(t*.19))*.35,c=(m-.5)*vec2(r.x/r.y,1.);" +
      "float w=sin(length(u-a)*60.-t*2.)+sin(length(u-b)*60.-t*2.3)+sin(length(u-c)*60.-t*2.6);float v=w/3.;" +
      "vec3 col=.5+.5*cos(6.28*(vec3(.0,.33,.67)+v*.35+t*.05));col*=smoothstep(-.2,1.,v)*.9+.1;col*=1.-.9*smoothstep(.3,.8,length(u));gl_FragColor=vec4(col*.95,1.);}",
    weave: "void main(){vec2 u=gl_FragCoord.xy/r;float acc=0.;vec3 col=vec3(0.);for(int i=0;i<14;i++){float fi=float(i);float y=.5+.32*sin(u.x*(3.+fi*.37)+t*(.3+fi*.03)+fi*1.7+s*3.)*cos(u.x*1.3-t*.2+fi);" +
      "y+=(m.y-.5)*.25*sin(fi+u.x*6.);float d=abs(u.y-y);float l=.0018/(d+.0018);vec3 c=.55+.45*cos(6.28*(fi/14.+vec3(0.,.15,.3)));col+=c*l*.22;}col=1.-exp(-col*1.6);gl_FragColor=vec4(col,1.);}"
  };
  $$("canvas[data-shader]").forEach((cv) => {
    const gl = cv.getContext("webgl", { antialias: false, preserveDrawingBuffer: false });
    if (!gl) { cv.style.background = "#111"; return; }
    const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.warn(gl.getShaderInfoLog(o)); return o; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, HEAD + FS[cv.dataset.shader])); gl.linkProgram(pr); gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const lp = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
    const U = (k) => gl.getUniformLocation(pr, k), ur = U("r"), ut = U("t"), um = U("m"), us = U("s");
    let mx = .5, my = .5, tx = .5, ty = .5, seed = Math.random() * 10, on = false, t0 = performance.now(), raf;
    const size = () => { const d = Math.min(1.5, devicePixelRatio || 1); cv.width = Math.round(cv.clientWidth * d); cv.height = Math.round(cv.clientHeight * d); gl.viewport(0, 0, cv.width, cv.height); };
    size(); addEventListener("resize", size);
    cv.addEventListener("pointermove", (e) => { const b = cv.getBoundingClientRect(); tx = (e.clientX - b.left) / b.width; ty = 1 - (e.clientY - b.top) / b.height; });
    cv.addEventListener("click", () => { seed = Math.random() * 10; });
    const draw = (now) => {
      mx += (tx - mx) * .06; my += (ty - my) * .06;
      gl.uniform2f(ur, cv.width, cv.height); gl.uniform1f(ut, reduce ? 4 : (now - t0) / 1000); gl.uniform2f(um, mx, my); gl.uniform1f(us, seed);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      if (on && !reduce) raf = requestAnimationFrame(draw);
    };
    new IntersectionObserver(([e]) => { on = e.isIntersecting; cancelAnimationFrame(raf); if (on) { size(); raf = requestAnimationFrame(draw); } }).observe(cv);
  });

  /* my ISF shaders, used as the site's own surfaces */
  if (window.ISF) $$("canvas[data-isf]").forEach((c) => ISF.mount(c, c.dataset.isf, { res: +c.dataset.res || .5, fps: +c.dataset.fps || 30 }));

  /* stage: open a shader full screen with its own controls, generated from the ISF inputs */
  const st = $("#stage");
  if (st && window.ISF) {
    const cv = $(".st-cv", st), ctl = $(".st-ctl", st); let T = null;
    const hex = (v) => "#" + v.slice(0, 3).map((x) => Math.round(Math.max(0, Math.min(1, x)) * 255).toString(16).padStart(2, "0")).join("");
    const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).concat(1);
    const nice = (n) => n.replace(/^[a-z]{1,3}_/, "").replace(/([a-z])([A-Z])/g, "$1 $2").replace(/_/g, " ").toLowerCase();
    async function open(url, name) {
      st.hidden = false; requestAnimationFrame(() => st.classList.add("open")); document.body.classList.add("staged");
      $(".st-name", st).textContent = name; ctl.innerHTML = "";
      T = ISF.mount(cv, url, { res: .75, fps: 60 }); await T.ready; if (!T.meta) return;
      $(".st-desc", st).textContent = (T.meta.DESCRIPTION || "").split(". ")[0];
      T.ins.forEach((i) => {
        const row = document.createElement("label"); row.className = "st-row"; const lab = `<span>${nice(i.LABEL || i.NAME)}</span>`;
        if (i.TYPE === "float" || ((i.TYPE === "long" || i.TYPE === "int") && !i.VALUES)) {
          const mn = i.MIN ?? 0, mx = i.MAX ?? 1; row.innerHTML = lab + `<input type="range" min="${mn}" max="${mx}" step="${i.TYPE === "float" ? (mx - mn) / 200 : 1}" value="${T.vals[i.NAME]}">`;
          $("input", row).addEventListener("input", (e) => T.set(i.NAME, +e.target.value));
        } else if (i.TYPE === "long" && i.VALUES) {
          row.innerHTML = lab + `<select>${i.VALUES.map((v, k) => `<option value="${v}"${v == T.vals[i.NAME] ? " selected" : ""}>${(i.LABELS || [])[k] || v}</option>`).join("")}</select>`;
          $("select", row).addEventListener("change", (e) => T.set(i.NAME, +e.target.value));
        } else if (i.TYPE === "color") {
          row.innerHTML = lab + `<input type="color" value="${hex(T.vals[i.NAME])}">`;
          $("input", row).addEventListener("input", (e) => T.set(i.NAME, rgb(e.target.value)));
        } else if (i.TYPE === "bool" || i.TYPE === "event") {
          row.innerHTML = lab + `<button type="button" class="tg${T.vals[i.NAME] ? " on" : ""}">${i.TYPE === "event" ? "Trigger" : "On / off"}</button>`;
          $("button", row).addEventListener("click", (e) => { e.preventDefault(); if (i.TYPE === "event") T.set(i.NAME, true); else { const v = !T.vals[i.NAME]; T.set(i.NAME, v); e.target.classList.toggle("on", v); } });
        } else if (i.TYPE === "point2D") {
          row.innerHTML = lab + `<em>Drag on the picture</em>`;
          const mv = (e) => { if (e.buttons !== 1 && e.type !== "pointerdown") return; const r = cv.getBoundingClientRect(); T.set(i.NAME, [(e.clientX - r.left) / r.width * cv.width, (1 - (e.clientY - r.top) / r.height) * cv.height]); };
          cv.onpointerdown = mv; cv.onpointermove = mv;
        } else return;
        ctl.appendChild(row);
      });
      const reset = document.createElement("button"); reset.className = "st-reset"; reset.textContent = "Reset";
      reset.onclick = () => { T.ins.forEach((i) => (T.vals[i.NAME] = ISF.defVal(i))); const u = T.canvas; close(true); open(url, name); };
      ctl.appendChild(reset);
    }
    function close(keep) { if (T) { ISF.unmount(cv); T = null; } if (keep === true) return; st.classList.remove("open"); document.body.classList.remove("staged"); setTimeout(() => (st.hidden = true), 400); }
    document.addEventListener("click", (e) => { const b = e.target.closest("[data-sh]"); if (b) open(b.dataset.sh, b.dataset.name); });
    $(".st-x", st).addEventListener("click", () => close());
    addEventListener("keydown", (e) => { if (e.key === "Escape" && st.classList.contains("open")) close(); });
  }

  /* résumé: a plain download link on the real site; inside the Claude viewer, saved through its downloads capability */
  const dlp = (window.claude && typeof window.claude.use === "function") ? window.claude.use("downloads").catch(() => null) : null;
  document.addEventListener("click", async (e) => {
    const a = e.target.closest("a[download]"); if (!a || !dlp) return;
    e.preventDefault();
    const dl = await dlp;
    if (!dl) { window.open(a.href, "_blank", "noopener"); return; }
    try { const blob = await (await fetch(a.href)).blob(); await dl.save({ filename: a.href.split("/").pop(), data: blob }); }
    catch (er) { if (er && er.code !== "declined") console.warn("download", er.code || er); }
  });
})();
