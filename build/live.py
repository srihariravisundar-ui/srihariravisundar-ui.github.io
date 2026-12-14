"""Live, interactive rebuilds of project UI, instead of screenshots."""
from cases import sec, intro, head, notes, credits, mosaic, img, numrow, osai_flow, ledger


# ───────────────────────── OSAI KEKKUDHO ─────────────────────────

def _osai_turntable():
    return '''<div class="tt-wrap">
  <div class="tt" data-tt>
    <div class="tt-plinth">
      <div class="tt-platter"><div class="tt-disc" style="--disc:url(../img/ok/centre-label.webp)"></div><div class="tt-spindle"></div></div>
      <div class="tt-arm"><i></i><b></b></div>
      <div class="tt-knob"></div>
    </div>
    <div class="tt-ui">
      <button class="tt-play" data-tt-play aria-label="Play">▶</button>
      <div class="tt-side" role="group" aria-label="Side"><button class="on" data-side="a">Side A</button><button data-side="b">Side B</button></div>
      <span class="tt-now" data-tt-now>Tap play</span>
    </div>
  </div>
  <div class="tt-tx rv"><span class="lbl">The record</span><h3>Every record is also a key.</h3>
    <p class="t">Pradeep Kumar's album on vinyl. Inside every sleeve is a card with a key that mints its owner a personal listening licence, so the record lives on their phone too.</p>
    <p class="t dim">I worked on the album art, the packaging, the minting experience and the website. Try the record player, then open the card below.</p>
  </div>
</div>'''


def _osai_card():
    steps = [("1", "Scan", "Scan the QR on this card, or open osaikekkudho.com/portal."),
             ("2", "Connect", "Sign in with a passkey: Internet Identity, no wallet app."),
             ("3", "Enter key", "Type the 6-digit key printed below. One key per copy."),
             ("4", "Mint", "Mint your digital imprint and listen anywhere.")]
    st = "".join(f'<li><span class="n">{n}</span><b>{t}</b><span>{d}</span></li>' for n, t, d in steps)
    phrase = "".join(f"<i>{i}</i>" for i in range(1, 25))
    return f'''<div class="gate-wrap">
  <div class="gate" data-gate tabindex="0" role="button" aria-label="Open the card">
    <div class="g-page g-right"><div class="g-in">
      <p class="g-h">How to mint your digital imprint</p><ol class="g-steps">{st}</ol>
      <p class="g-h">Your unique key</p><div class="g-key" data-key>{"".join("<span></span>" for _ in range(6))}</div>
    </div></div>
    <div class="g-leaf">
      <div class="g-face g-front" style="background-image:url(assets/img/ok/card-outside.webp)"><span class="g-tap">Tap to open</span></div>
      <div class="g-face g-back"><div class="g-in">
        <p class="g-h">Internet Identity</p>
        <p class="g-small">Write down your identity number and recovery phrase. Keep this card with the record.</p>
        <div class="g-qr"><svg data-qr viewBox="0 0 25 25" aria-label="QR code"></svg><span>Scan to start</span></div>
        <div class="g-phrase">{phrase}</div>
      </div></div>
    </div>
  </div>
  <p class="gate-cap"><span>The digital imprint card, rebuilt</span><button data-gate-btn>Open card</button></p>
</div>'''


def _osai_phone():
    screens = [
        ("scan", '<div class="m-top"><img src="assets/img/ok/title.webp" alt="Osai Kekkudho" class="m-word"></div>'
                 '<div class="m-view"><svg data-qr viewBox="0 0 25 25"></svg><i class="m-scanline"></i></div>'
                 '<p class="m-p">Point your camera at the QR inside the gatefold.</p><button class="m-btn" data-next>Scan card</button>'),
        ("key", '<p class="m-h">Enter your key</p><p class="m-p">Six digits, printed under the QR. Each copy has its own.</p>'
                '<div class="m-key" data-type="481927">' + "".join("<span></span>" for _ in range(6)) + '</div><button class="m-btn" data-next>Continue</button>'),
        ("id", '<div class="m-ii"><p class="m-ii-h">You\'ve created an Internet Identity!</p><p class="m-ii-p">Save this number by taking a screenshot or writing it on your card.</p>'
               '<div class="m-ii-card"><span>Internet Identity</span><b>2808689</b></div><button class="m-btn m-violet" data-next>I saved it, continue</button>'
               '<p class="m-ii-q">Why save it? The number is unique but not secret. Lose it, and you lose the accounts made with it.</p></div>'),
        ("mint", '<p class="m-h">Minting your digital imprint</p><div class="m-ring" data-ring><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52"/><circle class="p" cx="60" cy="60" r="52"/></svg><b data-ring-n>0%</b></div>'
                 '<p class="m-p m-done">Imprint <b>No. 642</b> · Edition 2<br>It stays with you. It can\'t be resold.</p><button class="m-btn" data-next>Listen now</button>'),
        ("play", '<div class="m-art"><img src="assets/img/ok/album-art.webp" alt=""></div><p class="m-h">Osai Kekkudho</p><p class="m-p">Pradeep Kumar · Side A</p>'
                 '<div class="m-bar"><i data-bar></i></div><div class="m-ctl"><button aria-label="Previous">⏮</button><button class="m-pp" data-pp aria-label="Play">▶</button><button aria-label="Next">⏭</button></div>'),
    ]
    sc = "".join(f'<div class="m-sc" data-sc="{k}">{h}</div>' for k, h in screens)
    side = [("Scan", "The card starts it. No app store, no wallet download."),
            ("Key", "Six digits tie this exact copy to its owner."),
            ("Identity", "A passkey sign-in, with one clear warning about the number."),
            ("Mint", "One imprint per copy. It stays with you."),
            ("Listen", "The album plays on any device.")]
    sl = "".join(f'<li data-go="{i}"><span class="n">{i+1:02d}</span><b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(side))
    return f'''<div class="proto ok-proto" data-proto>
  <div class="proto-side rv"><span class="lbl">Try it</span><h3>From sleeve to phone in five taps.</h3>
    <p class="t">Most buyers had never used a crypto wallet. So the whole thing had to feel like scanning a ticket, not opening a bank account.</p>
    <ol class="proto-steps">{sl}</ol></div>
  <div class="phone"><div class="phone-in ok-phone"><div class="m-status"><span>9:41</span><span>●●●</span></div>{sc}
    <div class="m-dots">{"".join("<i></i>" for _ in screens)}</div></div></div>
</div>'''


def osai2(slug):
    S = []
    S.append(sec(slug, "record", "The record", _osai_turntable()))
    A = [("A1", "The listener", "Mostly streams and has never used a crypto wallet, but wants the record to play on their phone too.", "who"),
         ("A2", "Session hosts", "Run listening sessions in cafés and studios, often without reliable Wi-Fi.", "who"),
         ("A3", "The label", "Needs numbered editions it can track across cities and sales channels.", "who"),
         ("A4", "Wallets scare people off", "Seed phrases and wallet apps lose most buyers at step one.", "challenge")]
    B = [("B1", "Passkeys, not seed phrases", "Sign in with a phone, Google or Apple. No wallet app to install.", "how"),
         ("B2", "The card is the manual", "The steps are printed inside the card next to that copy's own key.", "how"),
         ("B3", "One key per copy", "Each card carries a QR code and a 6-digit key. Edition 2 runs from 501 to 1000.", "how"),
         ("B4", "Check-in without Wi-Fi", "A small offline tool loads the guest list, searches, checks people in and exports.", "how")]
    side = lambda name, rows: f'<div class="side"><h4>{name}</h4>' + "".join(f'<div class="trk rv"><span class="n">{n}</span><div><b>{t}</b><p>{p}</p></div><span class="d">{d}</span></div>' for n, t, p, d in rows) + "</div>"
    S.append(sec(slug, "sides", "Side A / B", '<div class="w pad" style="display:grid;gap:48px">' + side("Side A · What people needed", A) + side("Side B · What we made", B) + "</div>"))
    S.append(sec(slug, "card", "The card", _osai_card()))
    S.append(sec(slug, "mint", "Try the mint", _osai_phone()))
    S.append(osai_flow(slug))
    S.append(sec(slug, "numbers", "Numbers", '''<div class="w pad"><span class="lbl">Edition 1</span><h3 class="nums-h">How Edition 1 found its owners, by 25 Sep 2025.</h3>
  <div class="split-bar rv"><div style="--v:273" class="a"><span>Online</span><b data-count="273">273</b></div><div style="--v:167" class="b"><span>At listening sessions</span><b data-count="167">167</b></div></div>
  <p class="t dim">Listening sessions began on 12 July 2025 in Chennai, then Bengaluru and Auroville, with more in Chennai through April 2026.</p></div>'''))
    S.append(sec(slug, "details", "Details", '<div class="w pad">' + head("Details", "Little things that mattered.") + '<div style="height:28px"></div>' + notes([
        ("A licence, not a collectible.", "The imprint stays with its owner and can't be resold, so it's about listening, not flipping."),
        ("Keep your identity number.", "New buyers have to save their Internet Identity number, so the flow stops once to say so clearly."),
        ("Two systems, one purchase.", "Shopify handles the sale and shipping; the Internet Computer site handles the licence. The card ties them together.")])
        + '<div style="height:56px"></div>' + credits([("Pradeep Kumar", "artist"), ("Poorvaa", "label"), ("Zaytrics", "development"), ("Internet Computer", "platform")]) + "</div>"))
    S.append(sec(slug, "art", "Artwork", mosaic([("ok/album-art.webp", "Album art", ""), ("ok/centre-label.webp", "Centre labels, A and B", "fit"), ("ok/art-1.webp", "Campaign art", ""), ("ok/sessions.webp", "Listening sessions", "")])))
    return S


# ───────────────────────── OUTREACH ─────────────────────────

ICON = {
    "home": '<svg viewBox="0 0 24 24"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
    "news": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 9h6M7 13h10M7 16h10M15 9h2"/></svg>',
    "help": '<svg viewBox="0 0 24 24"><path d="M12 8.5c1-2 4-2 4.5.2.4 2-2.4 3.6-4.5 5.3-2.1-1.7-4.9-3.3-4.5-5.3.5-2.2 3.5-2.2 4.5-.2z"/><path d="M3 15l4 4h7l5-3"/><path d="M3 15l2-1 3 2h4"/></svg>',
    "people": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="3"/><circle cx="5.5" cy="10" r="2.2"/><circle cx="18.5" cy="10" r="2.2"/><path d="M6 19c0-3.3 2.7-5 6-5s6 1.7 6 5"/><path d="M1.5 18c.3-2 1.8-3.2 4-3.2M22.5 18c-.3-2-1.8-3.2-4-3.2"/></svg>',
    "menu": '<svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
    "chev": '<svg viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>',
    "back": '<svg viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6M20 6l-6 6 6 6"/></svg>',
    "mark": '<svg viewBox="0 0 24 24"><path d="M6 4h12v17l-6-4-6 4z"/></svg>',
    "share": '<svg viewBox="0 0 24 24"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8 15.8 6.3M8.2 13.2l7.6 4.5"/></svg>',
    "node": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="17" r="2"/><circle cx="19" cy="17" r="1.6"/><circle cx="5" cy="7" r="1.6"/><path d="M14.3 9.7 17.6 6.4M9.7 14.3 6.4 15.6M14.6 13.7l3 2.2M9.4 10.2 6.3 8"/></svg>',
}


def _or_phone():
    I = ICON
    news = [("or/p-aerial.webp", "Residents of areas in Chennai prone to flooding prep to move out ahead of monsoon"),
            ("or/p-flood.webp", "Floods in Kanchipuram District force communities out of their homes"),
            ("or/p-quake.webp", "Turkey–Syria earthquake")]
    cards = "".join(f'<button class="o-card" data-or="article"><img src="assets/img/{s}" alt=""><span>{t}</span><em>12/12/2024 · WED</em></button>' for s, t in news)
    dock = lambda on: '<nav class="o-dock">' + "".join(f'<button class="{"on" if k == on else ""}" data-or="{k}" aria-label="{lbl}">{I[ic]}</button>' for k, ic, lbl in [("home", "home", "Home"), ("news", "news", "News"), ("volunteer", "help", "Volunteer and donate"), ("menu", "people", "Menu")]) + "</nav>"
    hdr = lambda icon, t, extra="": f'<div class="o-hdr"><span>{I[icon]}{t}</span>{extra}<i>{I["menu"]}</i></div>'
    S = {
        "home": hdr("home", "HOME") + f'''<p class="o-sec">CURRENT NEWS {I["chev"]}</p><div class="o-row">{cards}</div>
<button class="o-sos" data-or="sos"><b>S-O-S</b><span>Report an emergency</span></button>
<p class="o-sec">EMERGENCY NUMBERS {I["chev"]}</p><div class="o-nums"><a>Ambulance<b>{I["phone"]}102</b></a><a>Traffic police<b>{I["phone"]}103</b></a><a>Emergency<b>{I["phone"]}108</b></a></div>
<p class="o-sec">PREVENTIVES {I["chev"]}</p><button class="o-wide" data-or="article"><img src="assets/img/or/p-drought.webp" alt=""><span>Heatwave season: what to keep at home</span></button>''',
        "news": hdr("news", "NEWS") + f'''<p class="o-sec">LATEST {I["chev"]}</p>''' + "".join(f'<button class="o-list" data-or="article"><img src="assets/img/{s}" alt=""><span>{t}<em>12/12/2024 · WED</em></span></button>' for s, t in news),
        "article": f'''<div class="o-hdr"><span>{I["news"]}NEWS</span><i>{I["menu"]}</i></div><div class="o-tools"><button data-or="news">{I["back"]}</button><span>{I["mark"]}{I["share"]}</span></div>
<div class="o-hero"><img src="assets/img/or/p-flood.webp" alt=""></div><div class="o-art"><h5>Floods in Kanchipuram District force communities out of their homes</h5><em>12/12/2024 · WED</em>
<p>Heavy rain hit the Coromandel Coast of Tamil Nadu and Andhra Pradesh. Low-lying areas in Kanchipuram, including major roads, were flooded within a day.</p><button class="o-pill" data-or="volunteer">Donate</button></div>''',
        "volunteer": hdr("help", "VOLUNTEER") + f'''<p class="o-sec" data-or="map">LIVE SUPPORT {I["chev"]}</p>
<div class="o-live" style="background-image:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.85)),url(assets/img/or/p-flood.webp)"><b>Flood Relief Movement · Adyar</b><em>12/12/2024 · WED</em><p>Join now to support the relief effort.</p><button class="o-pill" data-toast="You're on the list for Adyar. We'll message you the meeting point.">Volunteer</button></div>
<p class="o-sec">DONATION CAMPAIGNS {I["chev"]}</p><div class="o-camp"><img src="assets/img/or/p-quake.webp" alt=""><span>Turkey–Syria Earthquake Appeal 2023</span><button class="o-pill" data-toast="Thank you. Your receipt is in your inbox.">Donate</button></div>
<button class="o-maplink" data-or="map">See relief points near you {I["chev"]}</button>''',
        "map": f'''<div class="o-hdr"><span>{I["help"]}VOLUNTEER</span><i>{I["menu"]}</i></div><div class="o-tools"><button data-or="volunteer">{I["back"]}</button><span>LIVE SUPPORT</span></div>
<div class="o-map"><img src="assets/img/or/p-map.webp" alt="Map of relief points near Adyar"><i class="o-pin" style="left:52%;top:58%"></i></div>
<div class="o-sheet"><b>Flood Relief Movement · Adyar</b><em>12/12/2024 · WED</em><p>Food and dry clothes collection at the Theosophical Society gate, 4 – 8 pm.</p><div><button class="o-pill" data-toast="You're on the list for Adyar.">Volunteer</button><button class="o-pill" data-toast="Thank you for donating.">Donate</button></div></div>''',
        "sos": f'''<div class="o-hdr"><span>{I["help"]}SEEK HELP</span><i>{I["menu"]}</i></div><div class="o-tools"><button data-or="home">{I["back"]}</button><span></span></div>
<div class="o-hold"><p>Press and hold to send your location to the nearest responders.</p><button class="o-holdbtn" data-hold><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="54"/><circle class="p" cx="60" cy="60" r="54"/></svg><b>HOLD</b></button>
<p class="o-sent">Help is on the way. Two volunteers near Adyar have your location.</p><div class="o-quick"><span>Flood</span><span>Medical</span><span>Fire</span><span>Trapped</span></div></div>''',
        "menu": f'''<div class="o-menu"><p class="o-brand">{I["menu"]} OUT / <b>REACH</b></p><div class="o-avatar"></div><b class="o-name">JOHN DOE</b>
<ul><li>PROFILE</li><li>SETTINGS</li><li>RESOURCES</li><li data-or="sos">S-O-S</li><li>ABOUT</li><li>HELP</li></ul><span class="o-node">{I["node"]}</span><span class="o-out">LOGOUT</span></div>''',
    }
    sc = "".join(f'<div class="o-sc" data-osc="{k}">{h}{"" if k in ("article", "map", "sos") else ""}</div>' for k, h in S.items())
    return f'<div class="phone or-phone"><div class="phone-in"><div class="m-status"><span>9:41</span><span>●●●</span></div><div class="o-screens">{sc}</div>{dock("home")}<div class="o-toast" data-toast-box></div></div></div>'


def outreach2(slug):
    S = []
    S.append(sec(slug, "brief", "Brief", intro(
        "When a flood hits, help usually exists. Volunteers, NGOs and doctors are ready, but the people who need them can't find them. <em>OutReach is an app concept that connects the two.</em>",
        [("Type", "UI/UX study · mobile app concept"), ("My part", "Research · structure · wireframes · UI"), ("For", "Anyone aged 16 – 65 who needs help or wants to give it"), ("Started from", "The Chennai floods and the Turkey–Syria earthquake appeal")])))
    doors = [("home", "Home", "News, an S-O-S button and emergency numbers on the first screen."),
             ("news", "News", "What's happening now, and what's coming, so people can prepare."),
             ("volunteer", "Volunteer / Donate", "Live relief drives near you and campaigns you can give to."),
             ("sos", "Seek help", "Hold one button to send your location to responders.")]
    dl = "".join(f'<li data-or="{k}"><b>{t}</b><span>{d}</span></li>' for k, t, d in doors)
    S.append(sec(slug, "app", "The app", f'''<div class="proto or-proto" data-or-proto>
  <div class="proto-side rv"><span class="lbl">Try the app</span><h3>Three doors from the home screen.</h3>
    <p class="t">I rebuilt the design so you can use it. Tap through the screens, or pick a door here.</p><ol class="proto-steps or-doors">{dl}</ol></div>
  {_or_phone()}
</div>'''))
    S.append(sec(slug, "people", "People", '<div class="w pad">' + head("Who it's for", "Two kinds of people, one app.") + '<div style="height:28px"></div>' + notes([
        ("People who need help", "Report an emergency, find relief nearby and get clear instructions for what they're facing."),
        ("People who want to help", "Volunteer, donate to a live campaign or join a relief drive in their area."),
        ("Everyone, on a bad signal", "Emergency numbers and guides have to work with weak or no mobile data.")]) + "</div>"))
    cols = [("news", "News", ["Current disaster updates", "News articles", "Bookmark / share", "Upcoming / forecast"]),
            ("sos", "Seek Help", ["Report emergency", "Emergency contacts", "Preventive measures", "Reach out to a source"]),
            ("volunteer", "Volunteer / Donate", ["Relief funds", "NGOs", "Volunteer", "Donation links"])]
    tree = '<div class="o-tree rv"><button class="o-node root" data-or="home">Home screen</button><div class="o-cols">' + "".join(
        f'<div><button class="o-node top" data-or="{k}">{t}</button>' + "".join(f'<span class="o-node">{x}</span>' for x in xs) + "</div>" for k, t, xs in cols) + "</div></div>"
    S.append(sec(slug, "structure", "Structure", '<div class="w pad or-dark">' + head("Site map", "Every emergency action is two taps from home.", "Tap a branch to open it in the app above.") + tree + "</div>"))
    S.append(sec(slug, "research", "Research", '''<div class="w pad"><span class="lbl">Research</span><h3>What I learnt first.</h3>
<div class="o-quotes rv"><blockquote>In a disaster, risk information spreads slowly, and many people don't know what a disaster can do to them until it happens.</blockquote>
<blockquote>Government relief plans exist. Local people can add a faster channel, if someone helps organise them.</blockquote>
<blockquote>Apps like 112 India, Shakthi and the Red Cross tools each serve one group well. I wanted one place for news, help and helping.</blockquote></div></div>'''))
    sw = [("#E6ECA4", "Pale goldenrod"), ("#034039", "Rich black"), ("#5A8C86", "Steel teal"), ("#09CDB7", "Tiffany blue"), ("#FBFCE6", "Cream")]
    S.append(sec(slug, "system", "Look &amp; feel", '<div class="w pad">' + head("Look &amp; feel", "Calm colours for a stressful moment.", "Deep teal and pale goldenrod keep contrast high without alarm-red everywhere. Tap a colour to copy it.")
        + '<div class="o-sw rv">' + "".join(f'<button style="--c:{c}" data-copy="{c}"><i></i><b>{n}</b><span>{c}</span></button>' for c, n in sw) + "</div>"
        + '<div class="o-type rv"><span class="o-aa">Raleway</span><p>abcdefghijklmnopqrstuvwxyz<br>ABCDEFGHIJKLMNOPQRSTUVWXYZ</p><p class="o-big">Floods in Kanchipuram District force communities out of their homes.</p></div></div>'))
    S.append(sec(slug, "wireframes", "Wireframes", '<div class="sheetimg rv"><img src="assets/img/or/wireframes.webp" alt="OutReach wireframes" loading="lazy"></div>'))
    return S

