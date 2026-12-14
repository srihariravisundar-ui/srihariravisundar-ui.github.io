/* ISF on the web: runs single-pass ISF generators (.fs, unchanged) through ONE shared WebGL2 context,
   copying each frame into ordinary 2D canvases, so a page can show many shaders at once.
   ISF.mount(canvas, url, {res, fps, alpha}) -> tile {inputs, set(name,v), meta, ready}  */
(function () {
  const TYPES = { float: "float", long: "int", bool: "bool", event: "bool", color: "vec4", point2D: "vec2", int: "int" };
  const VS = "#version 300 es\nin vec2 p;out vec2 isf_FragNormCoord;void main(){isf_FragNormCoord=p*.5+.5;gl_Position=vec4(p,0.,1.);}";
  function parse(text) {
    const m = text.match(/\/\*\s*(\{[\s\S]*?\})\s*\*\//); if (!m) return null;
    let meta; try { meta = JSON.parse(m[1]); } catch (e) { return null; }
    return { meta, body: text.slice(m.index + m[0].length) };
  }
  let gl = null, glc = null, MAXW = 1600, MAXH = 1000;
  function ctx() {
    if (gl) return gl;
    glc = document.createElement("canvas"); glc.width = MAXW; glc.height = MAXH;
    gl = glc.getContext("webgl2", { antialias: false, alpha: false, preserveDrawingBuffer: true });
    if (!gl) return null;
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    return gl;
  }
  const cache = {};
  function program(text) {
    const g = ctx(); if (!g) throw new Error("no webgl2");
    const P = parse(text); if (!P) throw new Error("not ISF");
    const ins = (P.meta.INPUTS || []).filter((i) => TYPES[i.TYPE]);
    const fs = "#version 300 es\nprecision highp float;precision highp int;\nin vec2 isf_FragNormCoord;out vec4 isf_out;\n#define gl_FragColor isf_out\n#define texture2D texture\n#define varying in\n" +
      "uniform float TIME;uniform float TIMEDELTA;uniform vec2 RENDERSIZE;uniform int FRAMEINDEX;uniform vec4 DATE;const int PASSINDEX=0;\n" + ins.map((i) => `uniform ${TYPES[i.TYPE]} ${i.NAME};`).join("\n") + "\n" + P.body;
    const mk = (t, s) => { const o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(o)); return o; };
    const pr = g.createProgram(); g.attachShader(pr, mk(g.VERTEX_SHADER, VS)); g.attachShader(pr, mk(g.FRAGMENT_SHADER, fs)); g.bindAttribLocation(pr, 0, "p"); g.linkProgram(pr);
    if (!g.getProgramParameter(pr, g.LINK_STATUS)) throw new Error(g.getProgramInfoLog(pr));
    const U = (n) => g.getUniformLocation(pr, n);
    return { pr, meta: P.meta, ins: ins.map((i) => ({ ...i, loc: U(i.NAME) })), u: { T: U("TIME"), D: U("TIMEDELTA"), R: U("RENDERSIZE"), F: U("FRAMEINDEX"), DATE: U("DATE") } };
  }
  const defVal = (i) => i.DEFAULT !== undefined ? JSON.parse(JSON.stringify(i.DEFAULT)) : i.TYPE === "color" ? [1, 1, 1, 1] : i.TYPE === "point2D" ? [0, 0] : (i.TYPE === "bool" || i.TYPE === "event") ? false : (i.MIN !== undefined ? i.MIN : 0);

  function draw(P, vals, w, h, t, dt, frame) {
    const g = gl; g.useProgram(P.pr); g.viewport(0, 0, w, h);
    P.ins.forEach((i) => {
      const v = vals[i.NAME]; if (!i.loc) return;
      if (i.TYPE === "float") g.uniform1f(i.loc, +v);
      else if (i.TYPE === "long" || i.TYPE === "int") g.uniform1i(i.loc, Math.round(+v));
      else if (i.TYPE === "bool" || i.TYPE === "event") g.uniform1i(i.loc, v ? 1 : 0);
      else if (i.TYPE === "color") g.uniform4f(i.loc, v[0], v[1], v[2], v[3] === undefined ? 1 : v[3]);
      else if (i.TYPE === "point2D") g.uniform2f(i.loc, v[0], v[1]);
    });
    g.uniform1f(P.u.T, t); g.uniform1f(P.u.D, dt); g.uniform2f(P.u.R, w, h); g.uniform1i(P.u.F, frame);
    const d = new Date(); g.uniform4f(P.u.DATE, d.getFullYear(), d.getMonth() + 1, d.getDate(), d.getHours() * 3600 + d.getMinutes() * 60 + d.getSeconds());
    g.drawArrays(g.TRIANGLES, 0, 3);
  }

  const tiles = [];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let loop = 0, last = performance.now();
  function tick(now) {
    loop = 0; const dt = Math.min(.1, (now - last) / 1000); last = now; let any = false;
    for (const T of tiles) {
      if (!T.P || !T.on) continue; any = true;
      if (now - T.lastDraw < 1000 / T.fps - 2) continue; T.lastDraw = now;
      const c = T.canvas, d = Math.min(1.5, devicePixelRatio || 1) * T.res;
      const w = Math.min(MAXW, Math.max(2, Math.round(c.clientWidth * d))), h = Math.min(MAXH, Math.max(2, Math.round(c.clientHeight * d)));
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
      draw(T.P, T.vals, w, h, T.time(), dt, T.frame++);
      T.c2.drawImage(glc, 0, MAXH - h, w, h, 0, 0, w, h);
      T.ins.forEach((i) => { if (i.TYPE === "event") T.vals[i.NAME] = false; });
    }
    if (any && !reduce) loop = requestAnimationFrame(tick);
  }
  const wake = () => { if (!loop) { last = performance.now(); loop = requestAnimationFrame(tick); } };
  const io = new IntersectionObserver((es) => es.forEach((e) => { const T = tiles.find((x) => x.canvas === e.target); if (T) { T.on = e.isIntersecting; if (T.on) { if (reduce) T.drawOnce(); wake(); } } }), { rootMargin: "60px" });

  function mount(canvas, url, opt = {}) {
    const T = { canvas, c2: canvas.getContext("2d"), res: opt.res || .55, fps: opt.fps || 30, speed: opt.speed || 1, on: false, frame: 0, lastDraw: 0, t0: performance.now() - (opt.offset || Math.random() * 20000), vals: {}, ins: [], ready: null };
    T.time = () => ((performance.now() - T.t0) / 1000) * T.speed;
    T.set = (n, v) => { T.vals[n] = v; if (reduce) T.drawOnce(); };
    T.drawOnce = () => { if (!T.P) return; const c = T.canvas, d = Math.min(1.5, devicePixelRatio || 1) * T.res; const w = Math.min(MAXW, Math.round(c.clientWidth * d)), h = Math.min(MAXH, Math.round(c.clientHeight * d)); c.width = w; c.height = h; draw(T.P, T.vals, w, h, 8, .016, 1); T.c2.drawImage(glc, 0, MAXH - h, w, h, 0, 0, w, h); };
    T.ready = (cache[url] ||= fetch(url).then((r) => r.text())).then((text) => {
      T.P = program(text); T.meta = T.P.meta; T.ins = T.P.ins;
      T.ins.forEach((i) => (T.vals[i.NAME] = defVal(i)));
      Object.assign(T.vals, opt.values || {});
      tiles.push(T); io.observe(canvas); return T;
    }).catch((e) => { canvas.classList.add("isf-fail"); console.warn(url, e.message); });
    return T;
  }
  function unmount(canvas) { const i = tiles.findIndex((x) => x.canvas === canvas); if (i >= 0) { io.unobserve(canvas); tiles.splice(i, 1); } }
  window.ISF = { parse, mount, unmount, defVal };
})();
