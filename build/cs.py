"""Product case studies (v31). Each product gets a shape that fits what it is, not one template:
PayDay is told as a system, Handdy as a redesign, Breakthroughs through its modes, Osai Kekkudho as a record
(side A, side B, liner notes), Beacon as a friction audit, Standby as a run sheet, OutReach as a concept study.
Every picture is a whole thing: a whole screen, a whole region of a screen, or one element with its own corners."""

from cases import img
from art import wsize


# ── pictures ─────────────────────────────────────────────────────────────────

def stage(layers, tone="lt", pad=5):
    """A composed shot: real UI pieces laid out on the product's colour.
    layers: (src, alt, x, y, w[, cls]) in units of a stage 100 wide; height follows each image's real ratio.
    On phones the pieces stack; very wide pieces get a sideways pan so their text stays readable."""
    L, H = [], 0
    for la in layers:
        src, alt, x, y, w = la[:5]; cls = la[5] if len(la) > 5 else ""
        iw, ih = wsize(src); h = w * ih / iw
        if iw / ih > 2.2 and iw >= 1200: cls += " pan"
        L.append((src, alt, x, y, w, cls)); H = max(H, y + h)
    H += pad
    out = "".join(f'<figure class="lyr {c}" style="left:{x}%;top:{y / H * 100:.3f}%;width:{w}%"><div class="lyr-i">{img(s, a)}</div></figure>' for s, a, x, y, w, c in L)
    return f'<div class="stg t-{tone}" style="--ar:{100 / H:.4f}">{out}</div>'


def compare(before, after, tone="lt", mw=None):
    """Drag to compare two versions of the same thing. Very wide pairs stack on phones instead."""
    (bs, bt), (as_, at) = before, after
    w, h = wsize(bs)
    st = f";--mw:{mw}px" if mw else ""
    wide = " wide" if w / h > 2.2 else ""
    return (f'<div class="stg cmpw t-{tone}{wide}"><div class="cmp" style="--ar:{w / h:.4f}{st}" data-cmp>'
            f'{img(bs, bt)}<div class="cmp-b">{img(as_, at)}</div><span class="cmp-h" aria-hidden="true"></span>'
            f'<span class="cmp-l">Before</span><span class="cmp-r">After</span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="Drag to compare {bt} and {at}"></div>'
            f'<p class="cmp-tip">Drag to compare · {bt} → {at}</p>'
            f'<div class="cmp-m"><figure>{img(bs, bt)}<figcaption>Before · {bt}</figcaption></figure><figure>{img(as_, at)}<figcaption>After · {at}</figcaption></figure></div></div>')


def thumbs(items, cols, tone="lt"):
    """A row of small pictures: iterations, slides, options."""
    return (f'<div class="thm rv" style="--c:{cols}">' + "".join(
        f'<figure class="t-{tone}"><div class="thm-i">{img(s, t)}</div><figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>")


# ── text pieces ──────────────────────────────────────────────────────────────

def _sec(slug, sid, label, html, cls=""):
    return (sid, label, f'<section class="cs-s {cls}" id="{slug}-{sid}">{html}</section>')


def head(kicker, title, text=""):
    t = f'<p class="t">{text}</p>' if text else ""
    return f'<div class="rv cs-h"><span class="lbl">{kicker}</span><h3>{title}</h3>{t}</div>'


def paras(items):
    return "".join(f'<p>{f"<b class=cf-l>{k}</b>" if k else ""}{v}</p>' for k, v in items)


def row(rid, tag, title, items, visual, split=False):
    """One idea, its words and its picture. tag is the small line above the title."""
    tx = f'<div class="cf-h"><span class="cf-n">{tag}</span><h3>{title}</h3></div><div class="cf-p">{paras(items)}</div>'
    i = f' id="{rid}"' if rid else ""
    if split:
        return f'<article class="cf sp"{i}><div class="w cf-sp"><div class="cf-tx rv">{tx}</div><div class="cf-v rv">{visual}</div></div></article>'
    return f'<article class="cf"{i}><div class="w cf-tx rv">{tx}</div><div class="w cf-v rv">{visual}</div></article>'


def impact(items, note=""):
    """The product's weight in a few real figures, first thing on the page."""
    n = f'<p class="im-n">{note}</p>' if note else ""
    return '<div class="w im-w rv"><div class="im">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items) + f"</div>{n}</div>"


def role(items):
    """What I did on this one, discipline by discipline."""
    return '<div class="w rl-w rv"><p class="k">My part</p><div class="rl">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items) + "</div></div>"


def explorer(items, start=0):
    """Click through the work: (tab, kicker, title, [(label, text)], visual)."""
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == start else "false"}" data-md="{i}"><i>{i+1:02d}</i>{it[0]}</button>' for i, it in enumerate(items))
    panes = "".join(f'<div class="xp-p{" on" if i == start else ""}" role="tabpanel" data-md="{i}"><div class="xp-tx"><span class="cf-n">{k}</span><h4>{ti}</h4>{paras(ps)}</div><div class="xp-v">{v}</div></div>'
                    for i, (tb, k, ti, ps, v) in enumerate(items))
    return f'<div class="xp rv" data-modes><div class="md-t" role="tablist">{tabs}</div><div class="xp-ps">{panes}</div></div>'


def hero(slug, statement, text, facts):
    """The design problem in one line, the product in two sentences, the facts in one row."""
    f = "".join(f"<span><i>{k}</i>{v}</span>" for k, v in facts)
    return _sec(slug, "overview", "Overview", f'<div class="w hx"><h2 class="hx-s rv">{statement}</h2><p class="hx-t rv">{text}</p><div class="hx-f rv">{f}</div></div>')


def beat(slug, bid, label, kicker, title, text, visual, split=False):
    """One design decision: what kind of design it is, the decision, one or two lines, and the work, big."""
    tx = f'<span class="bt-k">{kicker}</span><h3>{title}</h3><p>{text}</p>'
    if split:
        inner = f'<div class="w bt-sp"><div class="bt-tx rv">{tx}</div><div class="bt-v rv">{visual}</div></div>'
    else:
        inner = f'<div class="w bt-tx rv">{tx}</div><div class="bt-w rv">{visual}</div>'
    return _sec(slug, bid, label, f'<div class="bt">{inner}</div>')


def result(slug, title, text, extra=""):
    return _sec(slug, "result", "Result", f'<div class="w bt rs"><span class="bt-k">Result</span><h3>{title}</h3><p class="rs-t">{text}</p>{extra}</div>')


def intro(slug, lede, facts, band=""):
    meta = '<dl class="gl-meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts) + "</dl>"
    return _sec(slug, "overview", "Overview", f'<div class="w gl"><p class="gl-lede rv">{lede}</p><div class="rv">{meta}</div></div>{band}')


def cards(items, cls=""):
    """(title, text[, small]) as a grid of plain cards."""
    out = ""
    for it in items:
        sm = f"<i>{it[2]}</i>" if len(it) > 2 and it[2] else ""
        out += f"<li>{sm}<b>{it[0]}</b><span>{it[1]}</span></li>"
    return f'<ul class="cd rv {cls}">{out}</ul>'


def flowmap(groups, cls=""):
    """A left-to-right chain: (name, [items], note)."""
    out = []
    for name, items, note in groups:
        li = "".join(f"<span>{x}</span>" for x in items)
        nt = f"<em>{note}</em>" if note else ""
        out.append(f'<div class="fm-n"><b>{name}</b>{li}{nt}</div>')
    return f'<div class="fm rv {cls}">' + '<i class="fm-a" aria-hidden="true">→</i>'.join(out) + "</div>"


def log(items):
    """A dated decision log: (date, what, why)."""
    return '<ol class="lg rv">' + "".join(f"<li><time>{d}</time><b>{a}</b><span>{b}</span></li>" for d, a, b in items) + "</ol>"


def table(heads, rows):
    th = "".join(f"<th>{h}</th>" for h in heads)
    tr = "".join("<tr>" + "".join(f'<td data-l="{h}">{c}</td>' for h, c in zip(heads, r)) + "</tr>" for r in rows)
    return f'<div class="tb rv"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def smap(tree, cls=""):
    return f'<div class="smap rv {cls}">' + "".join(f'<div class="sm-col"><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for a, b in tree) + "</div>"


def outcome_block(nums=(), changed=()):
    nr = ('<div class="oc-n rv">' + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div>") if nums else ""
    ch = ('<ul class="oc-c rv">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in changed) + "</ul>") if changed else ""
    return nr + ch


# ───────────────────────── showcase parts (v34) ─────────────────────────
# Each product page is themed in that product's own look (see the #slug rules in cs.css) and built from these.

def vhero(slug, kicker, title, text, facts, art):
    f = "".join(f"<div><i>{k}</i><span>{v}</span></div>" for k, v in facts)
    return _sec(slug, "overview", "Overview",
        f'<div class="w vx-hero"><div class="vx-hl rv"><span class="vx-k">{kicker}</span><h2>{title}</h2><p>{text}</p></div><div class="vx-ha rv">{art}</div></div>'
        f'<div class="w vx-facts rv">{f}</div>')


def brief_as(kind, need, done):
    """Each product tells its brief and outcome in its own form."""
    n, d = len(need), len(done)
    if kind == "ledger":   # PayDay: a payroll register
        rows = lambda xs, p: "".join(f'<tr class="rv"><td>{p}-{i+1:02d}</td><th>{a}</th><td>{b}</td></tr>' for i, (a, b) in enumerate(xs))
        return (f'<div class="w b-ledger"><div><span class="vx-k">Brief</span><h3>What 4iApps needed</h3><table>{rows(need, "REQ")}</table></div>'
                f'<div><span class="vx-k">Delivered</span><h3>What shipped</h3><table>{rows(done, "OUT")}</table></div></div>')
    if kind == "versus":   # Handdy: the old app against the live one
        col = lambda xs: "".join(f'<li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in xs)
        return (f'<div class="w b-versus"><div class="b-old"><span class="vx-k">Before</span><h3>A plethora of pages</h3><ul>{col(need)}</ul></div>'
                f'<div class="b-arrow" aria-hidden="true">&rarr;</div><div class="b-new"><span class="vx-k">Live today</span><h3>The answer first</h3><ul>{col(done)}</ul></div></div>')
    if kind == "journey":  # Breakthroughs: along the participant's path
        items = [("Need", a, b) for a, b in need] + [("Live", a, b) for a, b in done]
        li = "".join(f'<li class="rv {"is-live" if t == "Live" else ""}"><i>{t}</i><b>{a}</b><p>{b}</p></li>' for t, a, b in items)
        return f'<div class="w b-journey"><div class="vx-ch"><span class="vx-k">From the brief to the live app</span><h3>Where participants needed help, and what they have now.</h3></div><ol>{li}</ol></div>'
    if kind == "sleeve":   # Osai: the back of a record sleeve
        side = lambda xs, k: "".join(f'<li class="rv"><i>{k}{i+1}</i><div><b>{a}</b><p>{b}</p></div></li>' for i, (a, b) in enumerate(xs))
        return (f'<div class="w b-sleeve"><div class="b-sl-h"><span>Osai Kekkudho</span><span>Edition 1 · 2025</span></div>'
                f'<div class="b-sl-c"><div><h4>Side A <em>The brief</em></h4><ol>{side(need, "A")}</ol></div><div><h4>Side B <em>What it became</em></h4><ol>{side(done, "B")}</ol></div></div></div>')
    if kind == "order":    # Beacon: an order summary
        st = "".join(f'<li class="rv"><i>{i+1}</i><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(need))
        tk = "".join(f'<li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in done)
        return (f'<div class="w b-order"><div><span class="vx-k">The brief</span><h3>Three questions to answer.</h3><ol class="b-steps">{st}</ol></div>'
                f'<aside class="b-sum"><p class="b-sum-h">Delivered <span>May&ndash;June 2025</span></p><ul>{tk}</ul><p class="b-sum-t">Handed over <b>Ready to build</b></p></aside></div>')
    if kind == "cues":     # Standby: a cue list
        rows = [("STBY", "Need", a, b) for a, b in need] + [(f"Q{i+1:02d}", "Done", a, b) for i, (a, b) in enumerate(done)]
        li = "".join(f'<li class="rv{" live" if k == "Q01" else ""}" style="--n:{i}"><i>{k}</i><span>{t}</span><b>{a}</b><p>{b}</p></li>' for i, (k, t, a, b) in enumerate(rows))
        return f'<div class="w b-cues"><div class="b-cues-h"><span>#</span><span>State</span><span>Cue</span><span>Detail</span></div><ol>{li}</ol></div>'
    if kind == "sides":    # OutReach: two people, one app
        a, b = need[:2], need[2:]
        side = lambda xs: "".join(f'<li class="rv"><b>{x}</b><span>{y}</span></li>' for x, y in xs)
        out = "".join(f'<span class="rv"><b>{x}</b>{y}</span>' for x, y in done)
        return (f'<div class="b-sides"><div class="w b-sides-g"><div><span class="vx-k">Someone in trouble</span><ul>{side(a)}</ul></div>'
                f'<div><span class="vx-k">Someone ready to help</span><ul>{side(b)}</ul></div></div><div class="w b-sides-o">{out}</div></div>')
    return ""


def needs(items, title="What was needed"):
    """The brief as the client and the users had it."""
    li = "".join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(items))
    return f'<div class="vx-chap"><div class="w vx-ch rv"><span class="vx-k">The need</span><h3>{title}</h3></div><div class="w vx-need">{li}</div></div>'


def achieved(items, title="What was achieved"):
    """What the work delivered. True facts only, no sales figures."""
    li = "".join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(items))
    return f'<div class="vx-won"><div class="w"><span class="vx-k">Outcome</span><h3 class="rv">{title}</h3><div class="vx-wl">{li}</div></div></div>'


def brief(items):
    """The case in three lines an interviewer wants first: who, what was hard, what I did."""
    return '<div class="w vx-brief">' + "".join(f'<div class="rv"><i>{a}</i><b>{b}</b><p>{c}</p></div>' for a, b, c in items) + "</div>"


def chap(slug, sid, label, kicker, title, text="", body="", cls=""):
    t = f"<p>{text}</p>" if text else ""
    return _sec(slug, sid, label, f'<div class="vx-chap {cls}"><div class="w vx-ch rv"><span class="vx-k">{kicker}</span><h3>{title}</h3>{t}</div>{body}</div>')


def _size(src):
    """Width and height of a WebP on disk, read from its header (no Pillow needed, so the build runs anywhere)."""
    import os, struct
    with open(os.path.join(os.path.dirname(__file__), "..", "site", "assets", "img", src), "rb") as f:
        d = f.read(40)
    kind = d[12:16]
    if kind == b"VP8X":
        return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    if kind == b"VP8L":
        b = int.from_bytes(d[21:25], "little")
        return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
    w, h = struct.unpack("<HH", d[26:30])
    return w & 0x3FFF, h & 0x3FFF


def _ar(src):
    """width / height of a picture on disk, so a frame takes the screen's own shape."""
    w, h = _size(src)
    return f"{w} / {h}"


def browser(inner, url="", ar=None):
    st = f' style="aspect-ratio:{ar}"' if ar else ""
    return f'<div class="vx-browser"><div class="vx-bar"><i></i><i></i><i></i><span>{url}</span></div><div class="vx-scr"{st}>{inner}</div></div>'


def phone(inner):
    return f'<div class="vx-phone"><div class="vx-pscr">{inner}</div></div>'


def shot(src, alt, fit="cover", pos="top left"):
    return f'<img src="assets/img/{src}" alt="{alt}" loading="lazy" style="object-fit:{fit};object-position:{pos}">'


def modal(screen, dialog, alt_s, alt_d, w=46):
    """A dialog over its screen, the way it appears in the product."""
    return f'<div class="vx-modal">{shot(screen, alt_s)}<i></i><img class="vx-dlg" src="assets/img/{dialog}" alt="{alt_d}" loading="lazy" style="width:{w}%"></div>'


def _roll(src, ar):
    """How far a tall page scrolls inside a frame of aspect ar, as a share of the page's own height."""
    w, h = _size(src)
    return f"-{(1 - (1 / ar) / (h / w)) * 100:.2f}%"


def frames(items, start=0):
    return "".join(f'<div class="vx-f{" on" if i == start else ""}" data-k="{k}">{h}</div>' for i, (k, h) in enumerate(items))


def story(steps, frame="browser", url="", ar=None):
    """Scroll through the decisions; the real screen beside them changes with each one.
    steps: (key, tag, title, text, visual[, address]). In a browser frame the address bar follows the step."""
    def wrap(v, u):
        return browser(v, u, ar) if frame == "browser" else phone(v) if frame == "phone" else v
    fr = "".join(f'<div class="vx-f{" on" if i == 0 else ""}" data-k="{st[0]}"{f' data-url="{st[5]}"' if len(st) > 5 else ""}>{st[4]}</div>' for i, st in enumerate(steps))
    first = steps[0][5] if len(steps[0]) > 5 else url
    holder = browser(fr, first, ar) if frame == "browser" else phone(fr) if frame == "phone" else f'<div class="vx-panel">{fr}</div>'
    sm = "".join(f'<article class="vx-step" data-k="{st[0]}"><div class="vx-tx"><span class="vx-n">{i+1:02d}</span><span class="vx-k">{st[1]}</span><h4>{st[2]}</h4><p>{st[3]}</p></div>'
                 f'<div class="vx-sm vx-sm-{frame}">{wrap(st[4], st[5] if len(st) > 5 else url)}</div></article>' for i, st in enumerate(steps))
    return f'<div class="w vx-story" data-story><div class="vx-steps">{sm}</div><div class="vx-stick"><div class="vx-stk vx-stk-{frame}">{holder}</div></div></div>'


def switch(buttons, items, holder="panel", url="", keys=None, say=None, cls="", ar=None, box=None):
    """Buttons that switch the real screen. buttons: (key, label[, kbd]); items: (key, visual)."""
    fr = frames(items)
    box = box.replace("{frames}", fr) if box else browser(fr, url, ar) if holder == "browser" else phone(fr) if holder == "phone" else f'<div class="vx-panel">{fr}</div>'
    bt = "".join(f'<button type="button" data-go="{b[0]}" aria-pressed="{"true" if i == 0 else "false"}">{f"<kbd>{b[2]}</kbd>" if len(b) > 2 else ""}{b[1]}</button>' for i, b in enumerate(buttons))
    k = f" data-keys='{keys}'" if keys else ""
    sy = "".join(f'<p class="vx-say{" on" if i == 0 else ""}" data-k="{a}">{b}</p>' for i, (a, b) in enumerate(say or []))
    return f'<div class="vx-swc {cls}" data-sw{k}><div class="vx-btns" role="group">{bt}</div>{box}{sy}</div>'


def gallery(items, cls=""):
    """A sideways strip of real pieces."""
    return f'<div class="vx-gal {cls}">' + "".join(f'<figure>{img(s, t)}<figcaption>{t}</figcaption></figure>' for s, t in items) + "</div>"


def vres(slug, title, text, extra=""):
    return _sec(slug, "result", "Result", f'<div class="vx-chap vx-res"><div class="w vx-ch rv"><span class="vx-k">Result</span><h3>{title}</h3><p>{text}</p></div>{extra}</div>')


# ───────────────────────── scroll scenes (v37) ─────────────────────────
# A scene is a tall block with a pinned stage; cs.js sets --p (0..1) as you scroll through it,
# and marks children [data-i] .in / .now by step. Each product uses a different one.

def scene(cls, h, inner, n=0):
    return f'<div class="sc {cls}" style="--h:{h}" data-scrub data-n="{n}"><div class="sc-in">{inner}</div></div>'


def hscroll(steps, ar):
    """PayDay: the month scrolls sideways."""
    lab = "".join(f'<span data-i="{i}">{st[1].split(" · ")[-1]}</span>' for i, st in enumerate(steps))
    pan = "".join(f'<article class="hz-p"><div class="hz-t"><i>{i+1:02d}</i><span class="vx-k">{st[1]}</span><h4>{st[2]}</h4><p>{st[3]}</p></div>'
                  f'{browser(st[4], st[5] if len(st) > 5 else "", ar)}</article>' for i, st in enumerate(steps))
    return scene("sc-hz", 4.2, f'<div class="w hz-top"><div class="hz-bar"><b></b></div><div class="hz-lab">{lab}</div></div><div class="hz-track">{pan}</div>', len(steps))


def zoom(center, tiles):
    """Handdy: the screen pulls back into the map of the app."""
    t = "".join(f'<div class="zm-t" style="--k:{i}"><i>{i+1:02d}</i><b>{a}</b><span>{" · ".join(b)}</span></div>' for i, (a, b) in enumerate(tiles))
    return scene("sc-zm", 2.6, f'<div class="zm-g">{t[:0]}{t}<div class="zm-c">{center}</div></div>')


def stack(items):
    """Handdy: three people, three cards that stack as you scroll."""
    c = "".join(f'<article class="stk-c" style="--i:{i}"><div class="stk-tx"><span class="vx-k">{st[1]}</span><h4>{st[2]}</h4><p>{st[3]}</p></div><div class="stk-v">{st[4]}</div></article>' for i, st in enumerate(items))
    return f'<div class="w stk">{c}</div>'


def modes_scrub(modes):
    """Breakthroughs: the phone holds still while the programme moves under it."""
    names = "".join(f'<li data-i="{i}"><i>{i+1:02d}</i>{n}</li>' for i, (n, d, k) in enumerate(modes))
    big = "".join(f'<span data-i="{i}">{n}</span>' for i, (n, d, k) in enumerate(modes))
    fr = "".join(f'<div class="ms-f" data-i="{i}">{img(f"cs-bt/m-{k}.webp", n + " mode")}</div>' for i, (n, d, k) in enumerate(modes))
    say = "".join(f'<p data-i="{i}">{d}</p>' for i, (n, d, k) in enumerate(modes))
    return scene("sc-ms", 4.5, f'<div class="ms-big" aria-hidden="true">{big}</div><div class="w ms-g"><ol class="ms-l">{names}</ol><div class="ms-ph">{fr}</div><div class="ms-say">{say}</div></div>', len(modes))


def swipe(items):
    """Breakthroughs: the event day as a strip you drag through."""
    c = "".join(f'<figure class="sw-c"><div class="sw-v">{st[4]}</div><figcaption><span class="vx-k">{st[1]}</span><b>{st[2]}</b>{st[3]}</figcaption></figure>' for st in items)
    return f'<div class="sw" tabindex="0" aria-label="The event day, drag sideways">{c}</div>'


def flip_scene(front, back):
    """Osai: the card opens as you scroll."""
    return scene("sc-fl", 2.4, f'<div class="fl-card"><span class="fl-f">{img(front, "Outside of the card")}</span><span class="fl-b">{img(back, "Inside of the card")}</span></div>'
                 '<p class="fl-cap"><span>Outside: the record&rsquo;s art</span><span>Inside: the steps, the key, the recovery phrase</span></p>')


def deck(steps, ar):
    """Osai: the portal screens land one on another, like records on a pile."""
    tx = "".join(f'<div class="dk-t" data-i="{i}"><i>{i+1:02d}</i><span class="vx-k">{st[1]}</span><h4>{st[2]}</h4><p>{st[3]}</p></div>' for i, st in enumerate(steps))
    fr = "".join(f'<div class="dk-f" data-i="{i}" style="--i:{i}">{browser(st[4], st[5] if len(st) > 5 else "", ar)}</div>' for i, st in enumerate(steps))
    return scene("sc-dk", 4, f'<div class="w dk-g"><div class="dk-tx">{tx}</div><div class="dk-st">{fr}</div></div>', len(steps))


def checkout(items):
    """Beacon: the checkout fills its progress as you scroll."""
    st = "".join(f'<li data-i="{i}"><i>{i+1}</i><div><b>{a}</b><p>{b}</p></div></li>' for i, (a, b, v) in enumerate(items))
    fr = "".join(f'<div class="co-f" data-i="{i}">{img(v, a)}</div>' for i, (a, b, v) in enumerate(items))
    return scene("sc-co", 3.6, f'<div class="w co-g"><ol class="co-l"><span class="co-fill"></span>{st}</ol><div class="co-v">{fr}</div></div>', len(items))


def drift(a, b):
    """OutReach: two rows of wireframes slide past each other."""
    return scene("sc-dr", 2.2, f'<div class="dr-r dr-a">{img(a, "Request flow wireframes")}</div><div class="dr-r dr-b">{img(b, "Browse wireframes")}</div>')


# ───────────────────────── PAYDAY ─────────────────────────

def payday(slug):
    t = "lt"
    G = "cs-pd/grades.webp"
    system = flowmap([
        ("The client's HRMS", ["Employees", "Grades and jobs", "Locations"], "Already exists"),
        ("Set up · once", ["Import, or create", "Legislations", "Payroll rules"], "Every record dated"),
        ("Run · every month", ["Retro pay", "Pay run", "Pre-payment", "Approval"], "In this order"),
        ("Pay out", ["Bank transfer", "Cheque", "Cash"], "Seen before it moves"),
    ], "vx-fm")
    roles = cards([("Super admin", "Builds roles from menus and gives access.", "Role"), ("Admin", "Employee records, payroll, compliance.", "Role"),
                   ("Finance manager", "Checks the money and authorises.", "Role"), ("Analyst", "Reads payroll data and reports.", "Role")], "c4")
    steps = [
        ("data", "UX · setup", "Bring the data in, don't retype it.",
         "Grades, jobs, locations: every setup module has Import beside Add New, and the same list to check what arrived.", shot(G, "Grades"), "payday · Manage › Grades"),
        ("dated", "UX · records", "Every record has a date.",
         "Pay rules change on a date, so every record carries effective dates and applies to all business units or only some.", modal(G, "cs-pd/add-grade.webp", "Grades", "Add New Grade", 40), "payday · Add New Grade"),
        ("safe", "Usability", "Mistakes stopped before payday.",
         "A grade in use can't be deleted. The dialog says why, in plain words, and Take Me There goes straight to the cause.", modal(G, "cs-pd/delete-blocked.webp", "Grades", "Grade cannot be deleted", 46), "payday · Grades"),
        ("due", "UX · every month", "Start with what's due.",
         "The dashboard opens on a card per run with money and headcount, the next payday pinned above the calendar. The run itself is a stepper that can't go out of order.", shot("pd/payday-2.webp", "PayDay dashboard"), "payday · Dashboard"),
        ("lists", "UI", "Exceptions, one tap away.",
         "Status tabs carry their counts, filters sit beside search, actions live in each row. Admins come looking for what's pending or rejected.", shot("pd/payday-3.webp", "Manage Loans and Advances"), "payday · Loans &amp; Advances"),
    ]
    return [
        vhero(slug, "Product · 4iApps · 2024–25", "Payroll that runs on someone else&rsquo;s data.",
              "Payroll for any company, of any size. It plugs into the HR system a company already runs, or runs on its own. It&rsquo;s now the payroll core of Payday Suite, an HR platform for the UAE, the GCC and India. I led its design, from the name to every screen.",
              [("Role", "Senior UI/UX designer"), ("Team", "Led a small design team"), ("Built on", "Minimal UI (MUI) + our components"), ("Platform", "Web app"), ("Status", "Live")],
              browser(shot("pd/payday-2.webp", "PayDay dashboard"), "payday · Dashboard", _ar("pd/payday-2.webp"))),
        _sec(slug, "brief", "Brief", brief_as("ledger", [('Payroll without a platform move', 'Companies already running a basic HCM needed payroll that works beside it, not a switch to a full HR suite.'), ('No wrong salaries', 'Payroll admins needed dated records, a fixed run order and sign-offs, with country rules like GOSI, WPS and PF/ESI built in.'), ('One product for every client', '4iApps needed one product it could set up for any client, in its own brand, with access controlled down to each menu entry.')], [('Shipped and live', 'PayDay&rsquo;s payroll runs for B2B clients today, each in its own brand.'), ('The core of a suite', 'It became the payroll core of Payday Suite, an HR platform for the UAE, the GCC and India.'), ('One system across every screen', 'Setup, run and access patterns repeat across every module, on Minimal UI (MUI) with our own components.'), ('A brand from zero', 'I named the product, drew the logo and designed the four-page sales brochure, leading a small design team.')])),
        chap(slug, "system", "System", "Product thinking", "Set up once. Run every month.",
             "Data flows left to right, and so does the product.", f'<div class="w">{system}</div>'),
        chap(slug, "screens", "The month", "The design", "A month of payroll, set up to paid.", "Scroll: the screens move in the order an admin meets them.", hscroll(steps, "1.48")),
        chap(slug, "access", "Access", "UX · roles", "Four roles. Access down to each menu entry.",
             "Payroll touches salaries, so access is designed, not assumed. Roles are built from menus, users get dates and a security PIN.", f'<div class="w">{roles}</div>'),
        chap(slug, "brand", "Brand", "Brand", "A name, a logo, a sales story.",
             "I named it PayDay, drew the logo and designed the brochure. Each client&rsquo;s sign-in wears its own brand.",
             gallery([(f"pd/brochure-{i}.webp", n) for i, n in enumerate(["Brochure cover", "What PayDay does", "Modules", "Back cover"], 1)]
                     + [("cs-pd/login-9a.webp", "Sign-in"), ("cs-pd/login-9c.webp", "Sign-up")])),
    ]


# ───────────────────────── HANDDY ─────────────────────────

def handdy(slug):
    t = "lt"
    mods = [("Insights", ["Me", "Team"]), ("Time &amp; attendance", ["Timesheets", "Attendance", "Who is working today", "Project tracker", "Task tracker"]),
            ("Monitoring", ["Applications", "Websites", "Keystroke &amp; mouse", "File transfer", "Screenshots", "Geolocation", "USB device log"]),
            ("Productivity", ["Applications", "Websites", "Categories"]), ("Manage", ["Teams", "Clients", "Projects", "Tasks", "Shift", "Schedule"]),
            ("Classification", ["Apps &amp; websites", "Categories", "Default"]), ("Leave", ["Leave management"]), ("Settings", ["General settings"])]
    sm = '<div class="w"><div class="vx-mods">' + "".join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(mods)) + "</div></div>"
    me_team = switch([("me", "Me"), ("team", "Team")],
                     [("me", shot("cs-hd/insights-me.webp", "Insights for me")), ("team", shot("cs-hd/insights-team.webp", "Insights for my team"))],
                     "browser", "handdy · Insights", ar=_ar("cs-hd/insights-me.webp"),
                     say=[("me", "Your week: time worked, productive and unproductive hours, productivity."), ("team", "The same screen, for the whole team. One switch, on every module.")],
                     cls="vx-toggle")
    steps = [
        ("emp", "Employee", "“How did my week go?”", "A week reads like a timeline: a thin coloured edge for the kind of time, Week Off on weekends, totals under every day.",
         f'<div class="vx-pic">{img("cs-hd/ts-final.webp", "Timesheet week view")}</div>'),
        ("mgr", "Team manager", "“Who&rsquo;s in, and is anyone late?”", "Each person is measured against their own shift, so nobody is judged against nine o&rsquo;clock. Status is a colour and a word.",
         f'<div class="vx-pic">{img("cs-hd/working-status.webp", "Who is working today (names blurred)")}</div>'),
        ("adm", "Admin", "“What counts as work here?”", "Every app and website is marked productive, unproductive, neutral or unclassified, per business unit.",
         f'<div class="vx-pic">{img("cs-hd/classification.webp", "Productivity classification (names blurred)")}</div>'),
        ("set", "Admin", "Rules in plain sight.", "Settings fall into four plain groups, and individual settings override global ones.",
         f'<div class="vx-pic">{img("cs-hd/settings-ia.webp", "The four settings groups")}</div>'),
    ]
    return [
        vhero(slug, "Product · Handdy · 2024", "The answer, before the detail.",
              "Handdy tracks how a company&rsquo;s day is spent: a desktop tracker, a mobile app that clocks people in by geofence and GPS, and the web app where it&rsquo;s all read. That web app had grown page by page. I redesigned it end to end.",
              [("Role", "UI/UX designer"), ("Scope", "Full web-app redesign"), ("Platform", "Web app"), ("Status", "Live")],
              browser(shot("cs-hd/insights-me.webp", "Insights"), "handdy · Insights", _ar("cs-hd/insights-me.webp"))),
        chap(slug, "switch", "Me / Team", "Interactive", "One switch: me, or my team.",
             "Every module answers for you or for your whole team with the same switch, on the same screen.", f'<div class="w">{me_team}</div>'),
        _sec(slug, "brief", "Brief", brief_as("versus", [('Order in a sprawl', 'The web app had grown into a plethora of pages with no structure, so people struggled to reach what they came for.'), ('Data that reads at a glance', 'Dense tracking data was shown small and flat; nothing stood out.'), ('Three people, three questions', 'Employees, team managers and admins each needed their own answer first.')], [('The redesign is the live product', 'Handdy runs on this design today, with minor updates since.'), ('Eight modules, one home per feature', 'Every page found a place; inside a module, pages sit as tabs under one filter bar.'), ('Me or my team, everywhere', 'One switch answers every module for the person or the whole team.'), ('Bigger, bolder formats', 'Headline numbers set large, and custom timeline sheets and blocks for reading a week at a glance.')])),
        chap(slug, "map", "Structure", "Information architecture", "From a sprawl to eight modules.", "Every feature got one home. Keep scrolling and the screen pulls back into the map.", zoom(browser(shot("cs-hd/insights-me.webp", "Insights"), "handdy · Insights", _ar("cs-hd/insights-me.webp")), mods)),
        chap(slug, "people", "Three people", "The design", "Each person gets their answer first.", "", stack(steps)),
    ]


# ───────────────────────── BREAKTHROUGHS ─────────────────────────

def breakthroughs(slug):
    t = "dk"
    modes = [("Locked", "Access is paused: an alert and the support number, nothing else.", "locked"),
             ("Journey Support", "About to join: book the journey call, RSVP for programmes.", "support"),
             ("Preparation", "Getting ready: learning by theme and the programme&rsquo;s video.", "preparation"),
             ("Installation Event", "Arriving: a welcome to the arena and live snippets.", "installation"),
             ("Event", "On the day: the day&rsquo;s timing, RSVP cards and the queue.", "event"),
             ("Integration", "Just after: congratulations and a curated playlist.", "integration"),
             ("Investment", "Next stage: the journey payments, made clear.", "investment"),
             ("Performance", "Practising: streaks, goals and the next level.", "performance"),
             ("Defaulted", "Access limited: an alert and the support number.", "defaulted")]
    mode_sw = switch([(k, n) for n, d, k in modes], [(k, img(f"cs-bt/m-{k}.webp", n + " mode")) for n, d, k in modes], "panel",
                     say=[(k, f"<b>{n}</b>{d}") for n, d, k in modes], cls="vx-modes")
    steps = [
        ("rsvp", "Weeks before", "Answer once. Change your mind later.", "Programmes ask one question per card: are you coming? Cities and dates, Not attending any, and Revert choice once answered.",
         phone(img("cs-bt/rsvp.webp", "RSVP cards"))),
        ("eve", "The evening before", "A nudge, at the right time.", "A notification says when consultations start and to come rested.",
         phone(img("cs-bt/lock-notify.webp", "The notification on the lock screen"))),
        ("queue", "On the day", "The queue moves onto the phone.", "Confirming turns the stage card into a token and a place in the queue. Miss your turn and you stay on top.",
         f'<div class="vx-pic">{img("cs-bt/queue.webp", "Ready For Consultation, queue position 12")}</div>'),
    ]
    return [
        vhero(slug, "Product · Antano &amp; Harini · 2022–24", "A home that changes with you.",
              "Breakthroughs is the A&amp;H community app on iPhone, iPad and Mac: share what changed for you, follow your programme, confirm events. I redesigned it around one idea: the home should know where you are.",
              [("Role", "UI/UX designer"), ("Scope", "App redesign"), ("Platform", "iOS, iPadOS, macOS"), ("Status", "Live")],
              phone(img("cs-bt/v3-home.webp", "The live home"))),
        chap(slug, "modes", "Nine modes", "Product thinking", "Nine modes. One next step.", "Scroll: the home changes with the participant&rsquo;s stage.", modes_scrub(modes)),
        _sec(slug, "brief", "Brief", brief_as("journey", [('Guidance that follows the programme', 'Participants need different things before an event, on the day and months after.'), ('A next step, not a feed', 'The old home was a feed with a button; it couldn&rsquo;t tell anyone what to do next.'), ('A post people can write', 'The app is named after its main post, and sharing a breakthrough had to be easy.')], [('Live on iPhone, iPad and Mac', 'My redesign is the app participants use today.'), ('A home with nine modes', 'The home changes with the participant&rsquo;s stage, with one next step each time.'), ('The event day on the phone', 'RSVP by city and date, a timely nudge, then a token and a live place in the queue.'), ('A post with a shape', 'Old pattern, then new behaviour: two prompts that do half the writing.')])),
        chap(slug, "day", "Event day", "The design", "The event day, on the phone.", "Drag through the day.", swipe(steps)),
        chap(slug, "post", "The post", "UI", "A post with a shape.",
             "The app is named after its main post. A breakthrough has two parts, the old pattern and the new behaviour, so two prompts do half the writing.",
             f'<div class="w vx-one rv">{img("cs-bt/post-pattern.webp", "A breakthrough post")}</div>'),
        chap(slug, "before", "Before / after", "Before and after", "From a feed with a button to a home that knows you.", "",
             f'<div class="w">{compare(("cs-bt/v1-home.webp", "before"), ("cs-bt/v3-home.webp", "now, live"), t, 380)}</div>'),
    ]


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def osai(slug):
    t = "dk"
    vinyl = f'<div class="vx-vinyl" role="img" aria-label="The record, spinning"><div class="vx-disc"><div class="vx-lab">{img("ok/album-art.webp", "Album art")}</div></div></div>'
    card = ('<button type="button" class="vx-flip" aria-label="Open or close the card"><span class="vx-face vx-front">'
            f'{img("cs-ok/card-outside.webp", "Outside of the card")}</span><span class="vx-face vx-back">{img("cs-ok/card-inside.webp", "Inside of the card")}</span></button>')
    roads = flowmap([("Hears about it", ["Instagram", "YouTube", "Friends", "A listening session"], ""), ("Online", ["osaikekkudho.com", "The shop"], "Shopify ships the record"),
                     ("With the vinyl", ["Opens the card", "Scans the QR code"], "Lands on the portal"), ("Owns it", ["Mints the imprint", "Plays it anywhere"], "Held on the Internet Computer")], "vx-fm")
    steps = [
        ("key", "Getting in", "Scan it, or type six digits.", "The QR code comes first; the 6-digit key is an equal second way. A passkey signs people in: no wallet app, no seed phrase.",
         shot("cs-ok/portal-key.webp", "Scan the QR code or enter the key", "cover", "center"), "osaikekkudho.com/portal"),
        ("mint", "The one warning", "Say the one real risk, once.", "Keep your recovery phrase, in the card. Then one button: Mint your digital imprint.",
         shot("cs-ok/mint-state.webp", "Mint your digital imprint", "cover", "center"), "osaikekkudho.com/portal"),
        ("play", "Listening", "It still plays like a record.", "The player is a disc, the album art in motion, with a pause button and a scrubber.",
         shot("cs-ok/player.webp", "The player", "cover", "center"), "osaikekkudho.com/portal"),
        ("sleeve", "Owning", "A page like a sleeve.", "Token ID, soulbound token and full credits, with Play under the art.",
         shot("cs-ok/credits.webp", "The record's page", "cover", "center"), "osaikekkudho.com/portal"),
    ]
    return [
        vhero(slug, "Album · edition · platform · 2025–26", "A record you own twice.",
              "Pradeep Kumar&rsquo;s album on vinyl. Every copy mints its owner a digital imprint, so the record plays on their phone too. Most buyers had never touched a crypto wallet, so it had to feel as simple as dropping the needle.",
              [("Role", "Experience, UX, web, packaging, art"), ("For", "Pradeep Kumar · Poorvaa"), ("Development", "Zaytrics"), ("Status", "Live")], vinyl),
        chap(slug, "side-a", "Side A", "Side A · the object", "The card is the manual.", "Scroll to open it. The steps are printed inside, next to that copy&rsquo;s own key; the facing page keeps the recovery phrase.", flip_scene("cs-ok/card-outside.webp", "cs-ok/card-inside.webp")),
        _sec(slug, "brief", "Brief", brief_as("sleeve", [('A record you own twice', 'Pradeep Kumar wanted every vinyl to carry a digital licence that plays on the owner&rsquo;s phone.'), ('Web3 for music fans', 'Most buyers had never used a crypto wallet, and listening had to feel as simple as the record.'), ('Two systems, one path', 'Shopify sells and ships the vinyl; the Internet Computer holds the licence. Buyers had to see one journey.')], [('Edition 1 found its owners', 'Sold online and at listening sessions in Chennai, Bengaluru and Auroville from July 2025.'), ('No wallet, no seed phrase', 'Owners sign in with a passkey and mint with one button, from a QR code or a six-digit key.'), ('Paper to screen, one design', 'The card, the portal, the player, the packaging, the art and the Instagram walkthrough.'), ('Built from my designs', 'Zaytrics developed the platform; I led the experience, UX, web, packaging and art.')])),
        chap(slug, "side-b", "Side B", "Side B · the screen", "As simple as the card.", "", deck(steps, _ar("cs-ok/player.webp"))),
        chap(slug, "roads", "Two roads", "Product thinking", "Two systems, one record.",
             "Shopify sells and ships the vinyl; the Internet Computer holds the licence. The path had to read as one.", f'<div class="w">{roads}</div>'),
        chap(slug, "teach", "Walkthrough", "Content", "Taught on Instagram.", "One action per slide, in the same words as the buttons.",
             gallery([("cs-ok/mint-1.webp", "The title"), ("cs-ok/mint-3.webp", "Connect wallet"), ("cs-ok/mint-5.webp", "Save your identity"),
                      ("cs-ok/mint-8.webp", "Minted"), ("cs-ok/mint-9.webp", "Identity settings"), ("cs-ok/mint-10.webp", "Recovery phrase")], "tall")),
        chap(slug, "art", "Art", "Art", "The album&rsquo;s world.", "Album art, campaign art and the listening sessions.", gallery([("ok/album-art.webp", "Album art"), ("ok/art-1.webp", "Campaign art"), ("ok/sessions.webp", "Listening sessions")])),
    ]


# ───────────────────────── BEACON ─────────────────────────

def beacon(slug):
    t = "lt"
    tree = [("Home", []), ("Form your company", ["Form an LLC", "Form a C Corp", "Form an S Corp", "Compare packages"]),
            ("Business services", ["Registered agent", "Worry-free compliance", "EIN / Tax ID", "Business name reservation", "Annual report", "Certificate of good standing"]),
            ("Help &amp; advice", ["Plan your business · 6 guides", "Grow your business · 7 guides", "Run your business · 4 guides", "Blog"]),
            ("About", ["Company overview", "Team", "Reviews", "Partnership"]), ("Formation module", ["After purchase"])]
    sm = '<div class="w"><div class="vx-mods six">' + "".join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(tree)) + "</div></div>"
    flow = switch([("name", "1 · Name"), ("agent", "2 · Agent"), ("address", "3 · Address"), ("extras", "4 · Extras")],
                  [("name", f'<div class="vx-pic">{img("cs-bc/designator.webp", "Company name and its designator")}</div>'),
                   ("agent", f'<div class="vx-pic">{img("cs-bc/agent.webp", "Appoint your registered agent")}</div>'),
                   ("address", f'<div class="vx-pic">{img("cs-bc/address-record.webp", "Address on record")}</div>'),
                   ("extras", f'<div class="vx-pic">{img("cs-bc/addons.webp", "Additional offers and the order summary")}</div>')],
                  "panel", say=[("name", "<b>Founders rarely know the legal endings.</b>So the designator is a list right beside the name: CORP., INC., LTD. and the rest."),
                                ("agent", "<b>“Registered agent” stops people.</b>One line on what it is, three ticks on what to know, then the choice."),
                                ("address", "<b>Typing an address again is where mistakes happen.</b>A choice of three, two already filled in."),
                                ("extras", "<b>Nobody likes a surprise at the end.</b>A short list with one Add each, and the running total beside every step.")],
                  cls="vx-steps-sw")
    return [
        vhero(slug, "Website · UX · 2025", "One legal question at a time.",
              "Beacon helps people in the US form a company online. The hard part is legal words at the moment of paying. I made a website template their own, mapped the whole site and designed the formation flow.",
              [("Role", "UI/UX designer, freelance"), ("Client", "Beacon Inc"), ("Scope", "Website, IA, formation flow"), ("Delivered", "Figma, decisions PDF, handoff notes")],
              browser(f'<div class="vx-roll" style="--roll:{_roll("bc/home.webp", 1.6)}">{img("bc/home.webp", "The Beacon home page")}</div>', "beacon · Home", "1.6")),
        _sec(slug, "brief", "Brief", brief_as("order", [('Legal words, made answerable', 'Founders forming a US company meet designators, registered agents and addresses right at checkout.'), ('A site of its own', 'Beacon needed an existing template made its own, with 30-plus pages organised.'), ('What happens after paying', 'A formation module to carry the founder past purchase.')], [('A 30-plus page site map', 'Guides grouped by where the founder is: planning, growing or running the business.'), ('A checkout, one question at a time', 'Help where it&rsquo;s asked, two of three addresses prefilled, the total always in view.'), ('A template made theirs', 'A new palette and components across the site.'), ('Handed over in 2&ndash;3 weeks', 'A Figma file for every page, a design-decisions PDF and notes for development.')])),
        chap(slug, "flow", "The checkout", "The design", "One legal question at a time.", "Scroll through the checkout.", checkout([
            ("Name and designator", "Founders rarely know the legal endings, so CORP., INC., LTD. and the rest sit in a list right beside the name.", "cs-bc/designator.webp"),
            ("Registered agent", "One line on what it is, three ticks on what to know, then the choice.", "cs-bc/agent.webp"),
            ("Address on record", "A choice of three addresses, two already filled in, so nobody retypes.", "cs-bc/address-record.webp"),
            ("Extras and total", "A short list with one Add each, and the running total beside every step.", "cs-bc/addons.webp")])),
        chap(slug, "before", "Before / after", "UX", "Four steps on one card, or one question at a time.", "",
             f'<div class="w"><div class="ba"><figure><div class="ba-i">{img("cs-bc/v1-checkout.webp", "Before")}</div><figcaption><b>Before</b>Four steps on one card</figcaption></figure>'
             f'<figure><div class="ba-i">{img("cs-bc/address-record.webp", "After")}</div><figcaption><b>After</b>One question per step, the total beside it</figcaption></figure></div></div>'),
        chap(slug, "site", "The site", "Information architecture", "Thirty-plus pages, mapped first.",
             "Guides are grouped by where the founder is: planning, growing or running the business.", sm),
        chap(slug, "packages", "Packages", "UI", "Three packages, read in a glance.", "",
             f'<div class="w vx-one narrow rv">{img("cs-bc/packages.webp", "Standard, Premium and All-inclusive compared")}</div>'),
    ]


# ───────────────────────── SHOW CALLER ─────────────────────────

def show_caller(slug):
    t = "dk"
    def kc(*k):
        return "".join(f"<kbd>{x}</kbd>" for x in k)
    heads = [("standby", img("cs-sc/standby-head.webp", "Standby")), ("go", img("cs-sc/live-head.webp", "Live cue")),
             ("hold", img("cs-sc/vamp-head.webp", "Holding")),
             ("lock", img("cs-sc/live-head.webp", "Live cue") + f'<span class="vx-lock">{img("cs-sc/locked-bar.webp", "Show mode, editing locked")}</span>')]
    laptop = f'<div class="vx-laptop"><div class="vx-lscr">{img("cs-sc/full-live.webp", "The caller view")}{{frames}}</div></div>'
    sim = switch([("standby", "Standby", "Esc"), ("go", "Go", "Space"), ("hold", "Hold", "V"), ("lock", "Lock", "L")], heads,
                 keys='{"Escape":"standby"," ":"go","v":"hold","l":"lock"}', box=laptop,
                 say=[("standby", "Standby. Nothing is live until the first Go."), ("go", "GO. The live cue at display size, what to listen for, who to frame, the next cue beside it."),
                      ("hold", "HOLD. The band is looping: the cue turns yellow and the instruction runs across the screen."), ("lock", "LOCKED. Nothing can be edited mid-set; the transport still works.")],
                 cls="vx-sim")
    keymap = [("Transport", [(kc("Space"), "Go: next cue"), (kc("Shift", "Space"), "Back"), (kc("]"), "Next song"), (kc("V"), "Hold"), (kc("Esc"), "Standby")]),
              ("Views", [(kc("1"), "Caller view"), (kc("2"), "Cue list"), (kc("3"), "Stage plot"), (kc("P"), "Plot in its own window")]),
              ("Safety", [(kc("L"), "Lock the show"), (kc("Ctrl", "Z"), "Undo"), (kc("Ctrl", "S"), "Export the show"), (kc("?"), "Every shortcut")])]
    keys = '<div class="w"><div class="kb kb3">' + "".join(f'<div><p class="k">{g}</p><ul>' + "".join(f"<li><span>{k}</span>{a}</li>" for k, a in it) + "</ul></div>" for g, it in keymap) + "</div></div>"
    return [
        vhero(slug, "Cue software · 2026", "Read it in a second. Drive it with one key.",
              "When a concert is filmed, a spotter beside the camera director calls shots from the music. I designed and built Standby for our camera desk at Pradeep Kumar&rsquo;s shows. One laptop, no network.",
              [("Role", "Product design and front-end"), ("Stack", "React, TypeScript, Vite, Zustand"), ("Used at", "The Ireland show"), ("Scale", "285 cues, 38 songs")],
              f'<div class="vx-pic">{img("cs-sc/full-live.webp", "The caller view")}</div>'),
        chap(slug, "sim", "Run it", "Interactive", "Run the show.", "Press Esc, Space, V and L, or tap the buttons. These are the real screens.", f'<div class="w">{sim}</div>'),
        _sec(slug, "brief", "Brief", brief_as("cues", [('Read in a second', 'The spotter glances at the screen for about a second while listening to the band.'), ('No wrong keys', 'A mistimed call is a shot nobody gets back.'), ('No network', 'It had to run on one laptop at the camera desk, with nothing to go wrong between devices.')], [('It ran the Ireland show', '285 cues across 38 songs and 8 players, called live from one laptop.'), ('Designed and built by me', 'React, TypeScript, Vite and Zustand, with a drag-and-drop stage plot.'), ('Safe by default', 'Space can&rsquo;t fire twice, hold is a state, L locks the show, and closing the laptop loses nothing.'), ('Who, not just what', 'The stage plot lights who the cue calls, and flags anyone not on the plot.')])),
        chap(slug, "plot", "Stage plot", "UI", "Point at the person.", "The plot lights who the current cue calls and outlines who&rsquo;s next. It can pop out onto a screen the director sees.",
             f'<div class="w vx-one narrow rv">{img("cs-sc/plot.webp", "Stage plot")}</div>'),
        chap(slug, "keys", "Keys", "Usability", "The safe thing is the default.",
             "Space can&rsquo;t fire twice, keys stand down while typing, L locks the show, and closing the laptop loses nothing.", keys),
    ]


# ───────────────────────── OUTREACH ─────────────────────────

def outreach(slug):
    t = "dk"
    tree = [("News", ["Current disaster updates", "News articles", "Bookmark / share", "Upcoming / forecast"]),
            ("Seek help", ["Report emergency", "Emergency contact", "Preventive measures", "Reach out to a source"]),
            ("Volunteer / donate", ["Relief funds", "Various NGOs", "Volunteer", "Donation links"])]
    sm = '<div class="w"><p class="smh rv">Home screen</p><div class="vx-mods three">' + "".join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b>' + "".join(f"<span>{x}</span>" for x in b) + "</div>" for i, (a, b) in enumerate(tree)) + "</div></div>"
    app = switch([("home", "Home"), ("news", "News"), ("help", "Volunteer"), ("map", "On the map")],
                 [("home", img("cs-or/home.webp", "Home")), ("news", img("cs-or/news.webp", "News")), ("help", img("cs-or/live.webp", "Volunteer")), ("map", img("cs-or/map.webp", "A relief drive on the map"))],
                 "phone", say=[("home", "News, what to do before it hits, and numbers that call in one tap, on one screen."), ("news", "Current disaster news, with Donate right under the story."),
                               ("help", "Live relief drives nearby, each with one button: Volunteer."), ("map", "Every drive on a map, with Volunteer and Donate on its card.")], cls="vx-app")
    return [
        vhero(slug, "UX study · app concept", "Help exists. Finding it is the hard part.",
              "OutReach is my concept for disaster response, started from the Chennai floods and the Turkey–Syria earthquake appeal. One app connects people who need help with people ready to give it.",
              [("Type", "UX study, concept"), ("Scope", "Research, structure, wireframes, UI"), ("For", "Anyone aged 16–65")],
              phone(img("cs-or/home.webp", "OutReach home"))),
        chap(slug, "app", "The app", "Interactive", "Four buttons hold the whole app.", "Tap through the screens.", f'<div class="w">{app}</div>'),
        _sec(slug, "brief", "Brief", brief_as("sides", [("Reach help in one tap", "Emergency numbers that call without data, on big, close targets for a stressful moment."), ("Know what to do", "Current disaster news and what to do before it hits."), ("Find where help is needed", "Live relief drives nearby, on a list or on a map."), ("Give without searching", "Volunteer or donate from the drive&rsquo;s own card.")], [('An end-to-end concept', 'Research, structure, wireframes and UI.'), ('Four buttons hold the app', 'News, help, volunteering and the map, one tap each.'), ('Asking, one question per screen', 'Short steps instead of one long form, then the outcome as a list or a map.'), ('Not built', 'It remains a study.')])),
        chap(slug, "map", "Structure", "Information architecture", "Home branches three ways.", "", sm),
        chap(slug, "wire", "Wireframes", "UX", "Asking for help, one question per screen.", "Short steps instead of one long form, then the outcome as a list or on a map.", drift("cs-or/wf-request.webp", "cs-or/wf-browse.webp")),
    ]
