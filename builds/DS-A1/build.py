#!/usr/bin/env python3
"""Build the DS-A1-A and DS-A1-B HyperFrames projects from one spec.

Everything after the opener (8s onward) is shared, so the A/B test differs
only in the opener. Script words are copied from scripts/data-angle-scripts.html
(Angle 1, 30s) and must not be edited here without flagging.

Usage: python3 build.py            -> writes work/DS-A1-A and work/DS-A1-B
"""
import html, json, os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SHARED = os.path.join(ROOT, "work", "DS-A1", "shared")
W, H, DUR = 1080, 1920, 30.0

SRC_PHILLY = "Source: Philadelphia Fed, 2025"
END_CARD = ("Alinea Advisory Services LLC, SEC-registered adviser. AI Generated Content. "
            "Investing involves risk, incl. loss of principal. Past performance \u2260 future results. "
            "Not a recommendation or advice. No guarantee. Screens and $100 are examples, not actual "
            "accounts or results. The Claude playlist uses Claude to research and set weights. All "
            "playlists rebalance automatically on the first Friday of every month, with no human review. "
            "Alinea is the adviser. Portfolios are standard. Names/logos belong to their owners; not "
            "affiliated with or endorsed by Alinea. App use = Terms & Privacy acceptance. "
            "www.alinea-invest.com/legal/home")

# ---- shots: (id, src, start, dur, media_start) -------------------------------
SHARED_SHOTS = [
    ("sh3", "assets/s3.mp4", 8.0, 5.0, 0.4),
    ("sh4", "assets/s3b.mp4", 13.0, 6.0, 0.0),
    ("sh5", "assets/s4.mp4", 19.0, 8.3, 0.0),
]
# ---- text beats: (id, start, end, lines, source_chip or None) -----------------
SHARED_BEATS = [
    ("b3", 8.0, 13.0, ["The #1 reason people", "don't invest? 44% say", "it's money. So that's",
                       "two walls: money,", "and understanding."], SRC_PHILLY),
    ("b4", 13.0, 19.0, ["Here's the part the", "number leaves out:", "more jargon doesn't fix it.",
                        "Knowing why does."], None),
    ("b5", 19.0, 25.0, ["With Alinea, you pick", "a portfolio. Each month,", "AI updates it and tells",
                        "you what changed and why."], None),
]

VARIANTS = {
    "A": {
        "shots": [("sh1", "assets/s1.mp4", 0.0, 4.0, 0.3), ("sh2", "assets/s2.mp4", 4.0, 4.0, 0.3)],
        "beats": [
            ("b1", 0.0, 4.0, ["Nearly 4 in 10 Americans", "who don't own stock say", "they don't understand",
                              "the stock market."], SRC_PHILLY),
            ("b2", 4.0, 8.0, ["So you open another tab.", "And another."], None),
        ],
        "close": ("b6", 25.0, 30.0, ["4 in 10 say they don't get it.", "Start where every change",
                                      "comes with a why.", "Start with $100."], SRC_PHILLY),
        "behind": ("sh1", 0.0, 4.0, "assets/s1_matte.webm", 0.3),   # stat word behind the person
        "progress": [(0.0, "1/3"), (8.0, "2/3"), (13.0, "3/3")],
        "phone": None,
    },
    "B": {
        "shots": [("sh1", "assets/s1.mp4", 2.0, 2.0, 0.3), ("sh2", "assets/s2.mp4", 4.0, 4.0, 0.3)],
        "beats": [
            ("b1", 0.0, 4.0, ["It's 11:40 PM.", "Third thread on index funds.", "Still no idea what to buy."],
             None),
            ("b2", 4.0, 8.0, ["You're not alone.", "Nearly 4 in 10 who don't", "own stock say the same."],
             SRC_PHILLY),
        ],
        "close": ("b6", 25.0, 30.0, ["11:41 PM. One portfolio.", "Every change explained.", "Start with $100."],
                  None),
        "behind": ("sh2", 4.0, 4.0, "assets/s2_matte.webm", 0.3),
        "progress": [(4.0, "1/3"), (8.0, "2/3"), (13.0, "3/3")],
        "phone": (0.0, 2.0),
    },
}

WHIP = 0.2  # 6 frames at 30 fps
E = html.escape


def word_times(beat_start, beat_end, n):
    t0, t1 = beat_start + 0.25, beat_end - 0.45
    step = (t1 - t0) / max(n, 1)
    return [round(t0 + i * step, 3) for i in range(n)], round(step, 3)


def build(variant):
    v = VARIANTS[variant]
    shots = v["shots"] + SHARED_SHOTS
    beats = v["beats"] + SHARED_BEATS + [v["close"]]
    out = os.path.join(ROOT, "work", f"DS-A1-{variant}")
    os.makedirs(os.path.join(out, "assets", "fonts"), exist_ok=True)

    # ---- assets ----------------------------------------------------------------
    for f in ["gsap.min.js", "app-store-badge.svg", "holdings_slow.mp4"]:
        shutil.copy(os.path.join(SHARED, f), os.path.join(out, "assets", f))
    for f in ["s1.mp4", "s2.mp4", "s3.mp4", "s3b.mp4", "s4.mp4", "s1_matte.webm", "s2_matte.webm"]:
        p = os.path.join(SHARED, "footage", f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(out, "assets", f))
    for f in ["InstrumentSans-Medium.ttf", "InstrumentSans-SemiBold.ttf", "InstrumentSans-Bold.ttf",
              "InstrumentSans_Condensed-Bold.ttf", "tiktok-sans-latin-700-normal.woff2"]:
        shutil.copy(os.path.join(ROOT, "brand", "fonts", f), os.path.join(out, "assets", "fonts", f))
    shutil.copy(os.path.join(ROOT, "brand", "logos", "mark-white.svg"), os.path.join(out, "assets", "mark-white.svg"))

    els, js = [], []

    # ---- footage + whip pans ------------------------------------------------------
    for i, (sid, src, st, du, ms) in enumerate(shots):
        els.append(f'<video id="{sid}" class="clip footage" src="{src}" muted playsinline '
                   f'data-start="{st}" data-duration="{du}" data-media-start="{ms}" data-track-index="0"></video>')
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        if nxt and abs(nxt[2] - (st + du)) < 1e-6:
            js.append(f'tl.fromTo("#{sid}", {{x: 0}}, {{x: -{0.08*W:.0f}, duration: {WHIP}, ease: "power2.in"}}, {st+du-WHIP:.3f});')
            js.append(f'tl.fromTo("#{nxt[0]}", {{x: {0.08*W:.0f}}}, {{x: 0, duration: {WHIP}, ease: "power3.out"}}, {nxt[2]:.3f});')

    # ---- B opener: coded phone at 11:40 PM with tabs stacking (no words beyond the script) ----
    if v["phone"]:
        st, du = v["phone"]
        tabs = "".join(
            f'<div class="tab" id="tab{k}"><div class="tab-bar"></div><div class="tab-line w90"></div>'
            f'<div class="tab-line w70"></div><div class="tab-line w80"></div><div class="tab-line w50"></div></div>'
            for k in range(3))
        els.append(f'<div id="phone-scene" class="clip" data-start="{st}" data-duration="{du}" data-track-index="0">'
                   f'<div id="phone"><div id="phone-time">11:40 PM</div>{tabs}</div></div>')
        for k in range(3):
            js.append(f'tl.fromTo("#tab{k}", {{y: 260, opacity: 0}}, {{y: {k*-30}, opacity: 1, duration: 0.3, ease: "power3.out"}}, {st+0.15+k*0.45:.3f});')
        js.append(f'tl.fromTo("#phone", {{x: 0}}, {{x: -{0.08*W:.0f}, duration: {WHIP}, ease: "power2.in"}}, {st+du-WHIP:.3f});')
        js.append(f'tl.fromTo("#sh1", {{x: {0.08*W:.0f}}}, {{x: 0, duration: {WHIP}, ease: "power3.out"}}, {st+du:.3f});')

    # ---- stat word behind the person (between footage and its cut-out matte) ----------
    bshot, bst, bdu, bmatte, bms = v["behind"]
    els.append(f'<div id="behind" class="clip" data-start="{bst}" data-duration="{bdu}" data-track-index="1">'
               f'<div class="behind-line" id="behind1">4 in 10</div></div>')
    js.append(f'tl.fromTo("#behind1", {{opacity: 0, y: {0.02*H:.0f}}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, {bst+0.1:.3f});')
    if os.path.exists(os.path.join(out, bmatte)):
        els.append(f'<video id="matte" class="clip" src="{bmatte}" muted playsinline data-start="{bst}" '
                   f'data-duration="{bdu}" data-media-start="{bms}" data-track-index="2"'
                   + (' style="-webkit-mask-image:linear-gradient(to bottom,transparent 560px,#000 625px);mask-image:linear-gradient(to bottom,transparent 560px,#000 625px)"' if variant == "A" else '')
                   + '></video>')
        js.append(f'tl.fromTo("#matte", {{x: {0.08*W if variant=="B" else 0:.0f}}}, {{x: 0, duration: {WHIP if variant=="B" else 0.01}, ease: "power3.out"}}, {bst:.3f});')
        js.append(f'tl.fromTo("#matte", {{x: 0}}, {{x: -{0.08*W:.0f}, duration: {WHIP}, ease: "power2.in"}}, {bst+bdu-WHIP:.3f});')
    js.append(f'tl.fromTo("#behind", {{x: 0}}, {{x: -{0.08*W:.0f}, duration: {WHIP}, ease: "power2.in"}}, {bst+bdu-WHIP:.3f});')

    # ---- 44% glass stat card (shared, 8-13s) ----------------------------------------
    els.append('<div id="stat44" class="clip glass stat" data-start="8.0" data-duration="5.0" data-track-index="1">'
               '<div class="stat-num">44%</div><div class="stat-label">say it\'s money</div>'
               f'<div class="chip">{E(SRC_PHILLY)}</div></div>')
    js.append('tl.fromTo("#stat44", {opacity: 0, y: 38}, {opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}, 9.2);')

    # ---- product beat: real screen card --------------------------------------------
    els.append('<video id="screencard" class="clip" src="assets/holdings_slow.mp4" muted playsinline '
               'data-start="19.0" data-duration="6.0" data-media-start="0" data-track-index="3"></video>')
    js.append('tl.fromTo("#screencard", {opacity: 0, y: 38}, {opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}, 19.2);')

    # ---- text beats: frosted card, line-by-line build, current word highlighted ------
    for bid, st, en, lines, chip in beats:
        words = [w for ln in lines for w in ln.split(" ")]
        times, step = word_times(st, en, len(words))
        k, rows = 0, []
        line_first = []
        for li, ln in enumerate(lines):
            spans = []
            line_first.append(times[k])
            for w in ln.split(" "):
                spans.append(f'<span class="w" id="{bid}w{k}">{E(w)}</span>')
                k += 1
            rows.append(f'<div class="ln" id="{bid}l{li}">{" ".join(spans)}</div>')
        chip_html = f'<div class="chip">{E(chip)}</div>' if chip else ""
        els.append(f'<div id="{bid}" class="clip glass card" data-start="{st}" data-duration="{en-st}" '
                   f'data-track-index="4">{"".join(rows)}{chip_html}</div>')
        for li, t in enumerate(line_first):
            js.append(f'tl.fromTo("#{bid}l{li}", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.2, ease: "power3.out"}}, {t:.3f});')
        for i, t in enumerate(times):
            js.append(f'tl.set("#{bid}w{i}", {{backgroundColor: "#8C60D2"}}, {t:.3f});')
            js.append(f'tl.set("#{bid}w{i}", {{backgroundColor: "rgba(140,96,210,0)"}}, {(times[i+1] if i+1 < len(times) else en - 0.05):.3f});')

    # ---- progress counter -----------------------------------------------------------
    prog = v["progress"]
    for i, (t, label) in enumerate(prog):
        end = prog[i + 1][0] if i + 1 < len(prog) else 19.0
        els.append(f'<div id="prog{i}" class="clip progress" data-start="{t}" data-duration="{end-t}" data-track-index="5">{label}</div>')

    # ---- AI label: on from 0s until the end card (which repeats it in its text) ---
    els.append('<div id="ailabel" class="clip label" data-start="0" data-duration="27.3" data-track-index="6">AI Generated Content</div>')

    # ---- end card -----------------------------------------------------------------
    els.append('<div id="endcard" class="clip" data-start="27.3" data-duration="2.7" data-track-index="7">'
               '<img id="end-mark" src="assets/mark-white.svg" alt="Alinea">'
               '<img id="end-badge" src="assets/app-store-badge.svg" alt="Download on the App Store">'
               f'<p id="end-legal">{E(END_CARD)}</p></div>')
    js.append('tl.fromTo("#end-mark", {opacity: 0, scale: 0.9}, {opacity: 1, scale: 1, duration: 0.35, ease: "power3.out"}, 27.35);')
    js.append('tl.fromTo("#end-badge", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}, 27.5);')

    doc = TEMPLATE.replace("__ELEMENTS__", "\n      ".join(els)).replace("__JS__", "\n      ".join(js))
    doc = doc.replace("__DUR__", str(DUR))
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(doc)
    if not os.path.exists(os.path.join(out, "hyperframes.json")):
        shutil.copy(os.path.join(ROOT, "work", "setup-test", "hyperframes.json"), os.path.join(out, "hyperframes.json"))
    print("wrote", out)


TEMPLATE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-Medium.ttf") format("truetype"); font-weight: 500; }
      @font-face { font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-SemiBold.ttf") format("truetype"); font-weight: 600; }
      @font-face { font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-Bold.ttf") format("truetype"); font-weight: 700; }
      @font-face { font-family: "Instrument Sans Condensed"; src: url("assets/fonts/InstrumentSans_Condensed-Bold.ttf") format("truetype"); font-weight: 700; }
      @font-face { font-family: "TikTok Sans"; src: url("assets/fonts/tiktok-sans-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
      :root { --ink: #0B0B0B; --purple: #8C60D2; --purple-light: #A885E0; --grey: #D9D9D9; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }
      #root { width: 100%; height: 100%; position: relative; overflow: hidden; }
      #ground { position: absolute; inset: 0; background: var(--ink); }
      .footage { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #matte { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 3; }
      #behind { position: absolute; left: 0; right: 0; top: 340px; z-index: 2; text-align: center; }
      .behind-line { font-family: "Instrument Sans Condensed"; font-weight: 700; font-size: 380px; line-height: 0.9;
                     color: var(--purple-light); letter-spacing: -0.02em; text-shadow: 0 8px 40px rgba(0,0,0,0.35); }
      .glass { background: rgba(255,255,255,0.14); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px);
               border: 1px solid rgba(255,255,255,0.25); border-radius: 32px; }
      .card { position: absolute; left: 100px; right: 130px; top: 960px; z-index: 6; padding: 36px 40px 34px; }
      #b6 { top: 640px; z-index: 10; }
      #b5 { top: 1040px; }
      .ln { font-family: "TikTok Sans"; font-weight: 700; font-size: 50px; line-height: 1.24; color: #fff;
            -webkit-text-stroke: 6px #000; paint-order: stroke fill; white-space: nowrap; }
      .w { border-radius: 8px; padding: 0 6px; margin: 0 -6px; background-color: rgba(140,96,210,0); }
      .chip { display: inline-block; margin-top: 18px; padding: 8px 16px; border-radius: 999px; background: rgba(11,11,11,0.55);
              font-family: "Instrument Sans"; font-weight: 500; font-size: 26px; color: var(--grey); }
      .stat { position: absolute; left: 100px; right: 130px; top: 360px; z-index: 5; padding: 40px 44px; }
      .stat-num { font-family: "Instrument Sans"; font-weight: 700; font-size: 150px; line-height: 1; color: #fff; }
      .stat-label { font-family: "Instrument Sans"; font-weight: 500; font-size: 44px; color: #fff; margin-top: 8px; }
      #screencard { position: absolute; left: 100px; width: 850px; top: 390px; height: 620px; z-index: 5; border-radius: 40px;
                    overflow: hidden; box-shadow: 0 30px 80px rgba(0,0,0,0.55); background: #000; object-fit: cover; object-position: top center; }
      .progress { position: absolute; top: 290px; right: 130px; z-index: 8; padding: 10px 20px; border-radius: 999px;
                  background: rgba(11,11,11,0.6); color: #fff; font-family: "Instrument Sans"; font-weight: 600; font-size: 28px; }
      .label { position: absolute; top: 290px; left: 100px; z-index: 8; padding: 10px 18px; border-radius: 12px;
               background: rgba(11,11,11,0.7); color: #fff; font-family: "Instrument Sans"; font-weight: 500; font-size: 30px; }
      #phone-scene { position: absolute; inset: 0; z-index: 1;
                     background: radial-gradient(ellipse at 50% 35%, rgba(140,96,210,0.35), rgba(11,11,11,1) 65%); }
      #phone { position: absolute; left: 330px; top: 380px; width: 420px; height: 540px; border-radius: 64px;
               border: 10px solid #1c1c1e; background: #101014; box-shadow: 0 40px 120px rgba(0,0,0,0.6); overflow: hidden; }
      #phone-time { position: absolute; top: 44px; left: 0; right: 0; text-align: center; color: #fff;
                    font-family: "Instrument Sans"; font-weight: 600; font-size: 64px; }
      .tab { position: absolute; left: 26px; right: 26px; top: 220px; height: 320px; border-radius: 26px; background: #f2f2f5;
             padding: 0 0 20px; box-shadow: 0 -8px 30px rgba(0,0,0,0.45); overflow: hidden; }
      #tab1 { top: 250px; } #tab2 { top: 280px; }
      .tab-bar { height: 54px; background: #dcdce2; margin-bottom: 26px; }
      .tab-line { height: 22px; border-radius: 11px; background: #c4c4cc; margin: 0 28px 20px; }
      .w90 { width: 85%; } .w70 { width: 65%; } .w80 { width: 75%; } .w50 { width: 45%; }
      #endcard { position: absolute; inset: 0; z-index: 9; background: var(--purple); }
      #end-mark { position: absolute; top: 330px; left: 50%; width: 260px; margin-left: -130px; }
      #end-badge { position: absolute; top: 1110px; left: 50%; width: 420px; margin-left: -210px; }
      #end-legal { position: absolute; left: 70px; right: 70px; top: 1290px; color: #fff; text-align: center;
                   font-family: "Instrument Sans"; font-weight: 500; font-size: 22px; line-height: 1.4; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920" data-fps="30" data-motion-blur="on">
      <div id="ground"></div>
      __ELEMENTS__
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      __JS__
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

if __name__ == "__main__":
    for v in (sys.argv[1:] or ["A", "B"]):
        build(v)
