#!/usr/bin/env python3
"""AN-A2-A / AN-A2-B "Started after 40" animation (storyboards/AN-A2.md v2).

Writes two HyperFrames projects (work/AN-A2/AN-A2-A, work/AN-A2/AN-A2-B), each with
index.html + ledger.json. Seams are stamped afterwards by seam-stamp.mjs.
Usage: python3 build.py [A] [B]
"""
import html, json, os, shutil, sys
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.join(HERE, "shared", "assets")
FONTS = os.path.join(SHARED, "fonts")

INK, PURPLE, LIGHT, MAG = "#0B0B0B", "#8C60D2", "#A885E0", "#FF00EA"

# ---------- layout constants (1080x1920; safe: right 120 px, nothing below 1500) ----------
L, R = 120, 900            # age line span
CR = 780                   # right edge of text/hero column below y 840 (TikTok rail)
CW = CR - L
LINE_Y = 1400              # age line
SCRUB_Y = 1475             # progress scrubber
def age_x(a): return L + (a - 18) * (R - L) / 32.0   # 18 -> 120, 40 -> 656.25, 46 -> 802.5, 50 -> 900

# ---------- text fitting (measure with the real font files) ----------
def fit(text, ttf, start, maxw, pad=0):
    s = start
    while s > 40:
        f = ImageFont.truetype(os.path.join(FONTS, ttf), s)
        if f.getlength(text) + pad <= maxw:
            return s
        s -= 2
    return s

def esc(s): return html.escape(s, quote=False)

# ---------- headline: line 1 plain, line 2 inverted in a pill; *word* = italic accent ----------
def headline(hid, l1, l2, extra_style=""):
    plain2 = l2.replace("*", "")
    s1 = fit(l1.replace("*", "").upper(), "InstrumentSans-Bold.ttf", 92, 650)
    s2 = fit(plain2.upper(), "InstrumentSans-Bold.ttf", 92, 650, pad=48)
    size = min(s1, s2)
    def fmt(t, inpill):
        out, acc = [], False
        for i, part in enumerate(t.split("*")):
            if part:
                out.append(f'<span class="acc{" accp" if inpill else ""}">{esc(part)}</span>' if acc else esc(part))
            acc = not acc
        return "".join(out)
    return (f'<div id="{hid}" class="hl" style="font-size:{size}px;{extra_style}">'
            f'<div class="l1" id="{hid}-1">{fmt(l1, False)}</div>'
            f'<div class="l2" id="{hid}-2"><span class="pill">{fmt(l2, True)}</span></div></div>')

# ---------- word-chip captions ----------
# page = (t_in, t_out, [(t, [pill, ...]), ...]); pill text: plain = white pill,
# "*x*" = purple key pill, "^x^" = magenta pill.
def pill_html(pid, p):
    cls = "cp"
    if p.startswith("*"): cls, p = "cp key", p.strip("*")
    elif p.startswith("^"): cls, p = "cp mag", p.strip("^")
    return f'<span class="{cls}" id="{pid}">{esc(p)}</span>'

def captions(prefix, pages, composed_at=()):
    """Returns (html, js-lines). Pages whose first group time is in composed_at start visible."""
    out, js = [], []
    fnt = ImageFont.truetype(os.path.join(FONTS, "InstrumentSans-SemiBold.ttf"), 42)
    for pi, (tin, tout, groups) in enumerate(pages):
        allp = [p.strip("*^") for _, it in groups for p in it]
        wpx = sum(fnt.getlength(p) + 36 for p in allp) + 10 * (len(allp) - 1)
        assert wpx <= CW, f"caption page {prefix}{pi} is {wpx:.0f}px > {CW}: {allp}"
        pid = f"{prefix}p{pi}"
        pills = []
        for gi, (gt, items) in enumerate(groups):
            ids = []
            for k, p in enumerate(items):
                cid = f"{pid}g{gi}k{k}"
                pills.append(pill_html(cid, p)); ids.append(cid)
            sel = ",".join("#" + i for i in ids)
            if pi == 0 and gi == 0 and tin in composed_at:
                continue  # first frame of a seam: already composed
            js.append(f'tl.fromTo([{",".join(repr("#"+i) for i in ids)}], {{autoAlpha: 0, y: 26}}, '
                      f'{{autoAlpha: 1, y: 0, duration: 0.15, ease: "power4.out", stagger: 0.03, immediateRender: false}}, {gt:.3f});')
        out.append(f'<div class="cap" id="{pid}">{"".join(pills)}</div>')
        # initial visibility of the whole page
        if tin in composed_at:
            js.append(f'gsap.set("#{pid}", {{autoAlpha: 1}});')
        else:
            js.append(f'gsap.set("#{pid}", {{autoAlpha: 0}});')
            js.append(f'tl.set("#{pid}", {{autoAlpha: 1}}, {tin:.3f});')
        if tout is not None:
            js.append(f'tl.to("#{pid}", {{autoAlpha: 0, y: -16, duration: 0.15, ease: "power3.in"}}, {tout-0.15:.3f});')
        # hide every group pill before its own time
        for gi, (gt, items) in enumerate(groups):
            if pi == 0 and gi == 0 and tin in composed_at:
                continue
            for k in range(len(items)):
                js.append(f'gsap.set("#{pid}g{gi}k{k}", {{autoAlpha: 0}});')
    return "\n".join(out), js

# ---------- figure grid (10x10, 23 lit = "nearly 1 in 4", Empower 23%) ----------
def figure_grid(gid, lit_initially=True, cell=52):
    g = []
    for i in range(100):
        r, c = divmod(i, 10)
        x, y = c * 52 + 26, r * 52
        lit = i < 23
        fill = PURPLE if (lit and lit_initially) else "rgba(255,255,255,0.16)"
        cls = "fig lit" if lit else "fig"
        g.append(f'<g class="{cls}" id="{gid}f{i}" fill="{fill}">'
                 f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="9"/>'
                 f'<path d="M{x-15:.0f} {y+47:.0f} v-9 a15 15 0 0 1 30 0 v9 z"/></g>')
    return f'<svg class="figs" id="{gid}" width="{cell*10}" height="{cell*10}" viewBox="0 0 520 520">{"".join(g)}</svg>'

# ---------- ring ----------
def ring(rid, r, stroke, color, pct, num, num_size, num_color, label="", track=True):
    c = 2 * 3.14159265 * r
    size = 2 * r + stroke + 4
    off = c * (1 - pct / 100.0)
    lab = f'<div class="ring-label">{esc(label)}</div>' if label else ""
    return (f'<div class="ring" id="{rid}" style="width:{size}px">'
            f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            + (f'<circle cx="{size/2}" cy="{size/2}" r="{r}" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="{stroke}"/>' if track else "")
            + f'<circle id="{rid}-arc" cx="{size/2}" cy="{size/2}" r="{r}" fill="none" stroke="{color}" stroke-width="{stroke}" '
              f'stroke-linecap="round" stroke-dasharray="{c:.2f}" stroke-dashoffset="{off:.2f}" transform="rotate(-90 {size/2} {size/2})"/></svg>'
            f'<div class="ring-num" id="{rid}-num" style="font-size:{num_size}px;color:{num_color};height:{size}px;line-height:{size}px">{esc(num)}</div>'
            f'{lab}</div>', c)

CSS = f"""
@font-face {{ font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-Medium.ttf") format("truetype"); font-weight: 500; font-style: normal; }}
@font-face {{ font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-SemiBold.ttf") format("truetype"); font-weight: 600; font-style: normal; }}
@font-face {{ font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-Bold.ttf") format("truetype"); font-weight: 700; font-style: normal; }}
@font-face {{ font-family: "Instrument Sans"; src: url("assets/fonts/InstrumentSans-Italic.ttf") format("truetype"); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: "Instrument Sans Condensed"; src: url("assets/fonts/InstrumentSans_Condensed-Bold.ttf") format("truetype"); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {INK}; }}
#root {{ width: 1080px; height: 1920px; position: relative; overflow: hidden; background: {INK}; font-synthesis: none; }}
#ground {{ position: absolute; inset: 0; z-index: 0;
  background: repeating-conic-gradient(rgba(255,255,255,0.04) 0 25%, transparent 0 50%) 0 0 / 192px 192px; }}
#glow {{ position: absolute; left: 0; top: 0; width: 900px; height: 900px; margin: -450px 0 0 -450px; z-index: 1; border-radius: 50%;
  background: radial-gradient(circle, rgba(140,96,210,0.34) 0%, rgba(140,96,210,0.12) 38%, rgba(140,96,210,0) 70%); }}
.scene {{ position: absolute; inset: 0; z-index: 2; }}
.hl {{ position: absolute; left: {L}px; width: {CW}px; top: 380px; text-align: center; font-family: "Instrument Sans"; font-weight: 700;
  color: #fff; line-height: 1.04; letter-spacing: -0.01em; text-transform: uppercase; }}
.hl .l2 {{ margin-top: 12px; }}
.hl .pill {{ display: inline-block; background: #fff; color: {INK}; border-radius: 18px; padding: 2px 24px 6px; }}
.acc {{ font-style: italic; font-weight: 400; color: {LIGHT}; letter-spacing: 0; }}
.acc.accp {{ color: {PURPLE}; }}
.cap {{ position: absolute; left: {L}px; width: {CW}px; top: 1180px; z-index: 5; display: flex; flex-wrap: wrap; justify-content: center;
  gap: 12px 10px; }}
.cp {{ display: inline-block; padding: 6px 18px 9px; border-radius: 14px; background: #fff; color: {INK};
  font-family: "Instrument Sans"; font-weight: 600; font-size: 42px; line-height: 1.12; white-space: nowrap; }}
.cp.key {{ background: {PURPLE}; color: #fff; }}
.cp.mag {{ background: {MAG}; color: #fff; }}
.figs {{ position: absolute; overflow: visible; }}
.fig {{ transform-box: fill-box; transform-origin: 50% 50%; }}
.ring {{ position: absolute; text-align: center; }}
.ring svg {{ display: block; overflow: visible; }}
.ring-num {{ position: absolute; left: 0; right: 0; top: 0; font-family: "Instrument Sans"; font-weight: 700; letter-spacing: -0.02em; }}
.ring-label {{ margin-top: 14px; font-family: "Instrument Sans"; font-weight: 600; font-size: 30px; color: #fff; line-height: 1.2; }}
#src {{ position: absolute; right: 192px; top: 296px; z-index: 9; padding: 8px 18px 9px; border: 2px solid {LIGHT}; border-radius: 12px;
  background: rgba(11,11,11,0.7); font-family: "Instrument Sans Condensed"; font-weight: 700; color: #fff; text-transform: uppercase;
  letter-spacing: 0.08em; text-align: left; }}
#src .s1 {{ font-size: 20px; color: {LIGHT}; }}
#src .s2 {{ font-size: 26px; margin-top: 1px; }}
#ageline {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1500px; z-index: 8; pointer-events: none; }}
.seg {{ position: absolute; top: {LINE_Y-2}px; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.55); }}
.tick {{ position: absolute; top: {LINE_Y-10}px; width: 4px; height: 20px; margin-left: -2px; border-radius: 2px; background: rgba(255,255,255,0.7); }}
.tlab {{ position: absolute; top: {LINE_Y+14}px; width: 120px; margin-left: -60px; text-align: center; font-family: "Instrument Sans";
  font-weight: 600; font-size: 26px; color: rgba(255,255,255,0.6); }}
#marker {{ position: absolute; left: -58px; top: {LINE_Y-60}px; width: 116px; height: 46px; border-radius: 14px; background: {PURPLE};
  color: #fff; font-family: "Instrument Sans"; font-weight: 700; font-size: 28px; line-height: 46px; text-align: center; }}
#marker:after {{ content: ""; position: absolute; left: 50px; bottom: -8px; border: 8px solid transparent; border-bottom: 0;
  border-top: 9px solid {PURPLE}; }}
#marker.wide {{ }}
#scrub {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1500px; z-index: 8; }}
#scrub-track {{ position: absolute; left: {L}px; width: {R-L}px; top: {SCRUB_Y-2}px; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.16); }}
#scrub-fill {{ position: absolute; left: {L}px; width: {R-L}px; top: {SCRUB_Y-2}px; height: 4px; border-radius: 2px; background: {PURPLE};
  transform-origin: 0 50%; }}
#scrub-dot {{ position: absolute; left: {L-9}px; top: {SCRUB_Y-9}px; width: 18px; height: 18px; border-radius: 50%; background: #fff;
  box-shadow: 0 0 0 4px {PURPLE}; }}
.flag {{ position: absolute; top: {SCRUB_Y-30}px; width: 22px; height: 28px; }}
.flag i {{ position: absolute; left: 0; top: 0; width: 3px; height: 28px; background: #fff; border-radius: 2px; }}
.flag b {{ position: absolute; left: 3px; top: 0; width: 17px; height: 12px; background: {LIGHT}; clip-path: polygon(0 0, 100% 50%, 0 100%); }}
.paper {{ position: absolute; left: {L}px; width: {CW}px; top: 660px; padding: 34px 40px 40px; border-radius: 26px; background: #F4F1EA;
  color: {INK}; box-shadow: 0 30px 80px rgba(0,0,0,0.5); }}
.paper .ph {{ display: flex; justify-content: space-between; align-items: baseline; padding-bottom: 18px; border-bottom: 2px solid rgba(11,11,11,0.12);
  font-family: "Instrument Sans Condensed"; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; }}
.paper .ph1 {{ font-size: 28px; color: {PURPLE}; }}
.paper .ph2 {{ font-size: 28px; color: rgba(11,11,11,0.55); }}
.paper .pb {{ margin-top: 26px; font-family: "Instrument Sans"; font-weight: 600; font-size: 46px; line-height: 1.22; }}
.paper .sw {{ position: relative; display: inline-block; }}
.paper .sw .swb {{ position: absolute; left: -8px; right: -8px; top: 8px; bottom: 2px; background: {LIGHT}; border-radius: 8px; z-index: 0;
  transform-origin: 0 50%; }}
.paper .pw {{ display: inline; }}
.card {{ position: absolute; border-radius: 26px; overflow: hidden; box-shadow: 0 30px 80px rgba(0,0,0,0.6); border: 2px solid rgba(255,255,255,0.12); background: #000; }}
.card img {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
.phone {{ position: absolute; left: {L}px; top: 360px; width: 300px; height: 582px; border-radius: 46px; border: 10px solid #1c1c1e; background: #000;
  box-shadow: 0 30px 90px rgba(0,0,0,0.6), 0 0 0 2px rgba(255,255,255,0.1); overflow: hidden; }}
#ph-video {{ position: absolute; left: 130px; top: 370px; width: 280px; height: 562px; border-radius: 38px; object-fit: cover; z-index: 3; }}
#ph-head {{ position: absolute; left: 130px; top: 370px; width: 280px; height: 136px; border-radius: 38px 38px 0 0; z-index: 4; display: block; }}
.step {{ position: absolute; left: 450px; width: 330px; }}
.step .row {{ display: flex; justify-content: space-between; align-items: center; }}
.step .num {{ padding: 4px 14px 5px; border: 2px solid {LIGHT}; border-radius: 12px; font-family: "Instrument Sans Condensed"; font-weight: 700;
  font-size: 30px; color: {LIGHT}; }}
.step .tg {{ position: relative; width: 86px; height: 50px; border-radius: 25px; background: rgba(255,255,255,0.18); }}
.step .kn {{ position: absolute; left: 4px; top: 4px; width: 42px; height: 42px; border-radius: 50%; background: #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.35); }}
.step .lb {{ margin-top: 14px; font-family: "Instrument Sans"; font-weight: 600; font-size: 34px; line-height: 1.15; color: #fff; }}
#endlab {{ position: absolute; left: {L}px; width: {CW}px; top: 470px; text-align: center; }}
#endlab span {{ display: inline-block; padding: 8px 26px 11px; border-radius: 16px; background: #fff; color: {INK}; font-family: "Instrument Sans";
  font-weight: 700; font-size: 44px; letter-spacing: 0.04em; }}
#end100 {{ position: absolute; left: {L}px; width: {CW}px; top: 560px; text-align: center; font-family: "Instrument Sans"; font-weight: 700; font-size: 260px;
  line-height: 1; letter-spacing: -0.03em; color: #fff; }}
#endrow {{ position: absolute; left: {L}px; width: {CW}px; top: 900px; display: flex; justify-content: center; align-items: center; gap: 44px; }}
#endrow img.mk {{ width: 92px; height: 92px; }}
#endrow img.bd {{ width: 270px; height: auto; }}
"""


def build(variant):
    A = variant == "A"
    els = []      # scene markup (persistent + scenes)
    js = []       # timeline lines (before the stamped seams)
    ledger = {"fps": 30, "seams": []}

    # ---------------- persistent: glow ----------------
    js.append('gsap.set("#glow", {x: 450, y: 860});')
    # glow travels with the hero at each scene change (eased slide, no idle loop)
    for t, x, y in [(14.6, 450, 860), (19.4, 295, 640), (25.7, 450, 700)]:
        js.append(f'tl.to("#glow", {{x: {x}, y: {y}, duration: 0.7, ease: "power3.inOut"}}, {t});')

    # ---------------- persistent: source chip ----------------
    src_on = [(0.0, 18.0), (26.0, 27.7)] if A else [(4.4, 18.0)]
    js.append('gsap.set("#src", {autoAlpha: 0});')
    for a, b in src_on:
        if a == 0.0:
            js.append('gsap.set("#src", {autoAlpha: 1});')
        else:
            js.append(f'tl.fromTo("#src", {{autoAlpha: 0, y: -12}}, {{autoAlpha: 1, y: 0, duration: 0.25, ease: "power3.out", immediateRender: false}}, {a});')
        js.append(f'tl.to("#src", {{autoAlpha: 0, duration: 0.2, ease: "none"}}, {b-0.2:.2f});')

    # ---------------- persistent: age line + carrier marker ----------------
    x18, x40, x46 = age_x(18), age_x(40), age_x(46)
    line = [f'<div class="seg" id="seg-a" style="left:{x18:.1f}px;width:{x40-x18:.1f}px"></div>',
            f'<div class="seg" id="seg-b" style="left:{x40:.1f}px;width:{R-x40:.1f}px"></div>',
            f'<div class="tick" id="tk18" style="left:{x18:.1f}px"></div><div class="tlab" id="tl18" style="left:{x18:.1f}px">18</div>',
            f'<div class="tick" id="tk40" style="left:{x40:.1f}px"></div><div class="tlab" id="tl40" style="left:{x40:.1f}px">40</div>',
            f'<div class="tick" id="tk46" style="left:{x46:.1f}px"></div><div class="tlab" id="tl46" style="left:{x46:.1f}px">46</div>']
    if A:
        line.append(f'<div class="tick" id="tkT" style="left:{R}px;background:{MAG}"></div>'
                    f'<div class="tlab" id="tlT" style="left:{R-20}px;color:{MAG}">TODAY</div>')
    line.append('<div id="marker"><span id="mk-t">46</span></div>')
    els.append(f'<div id="ageline">{"".join(line)}</div>')
    if A:
        js.append('gsap.set(["#tkT", "#tlT"], {autoAlpha: 0});')
    # marker: a counter proxy writes the age into the tag (seek-safe: driven by tween progress)
    js.append('const mk = {v: 46}; const mkT = document.getElementById("mk-t");')
    js.append('const mkSet = () => { mkT.textContent = mk.v >= 50 ? "TODAY" : String(Math.round(mk.v)); };')
    js.append('const mkTo = (v, t, d) => tl.to(mk, {v: v, duration: d, ease: "power2.inOut", onUpdate: mkSet}, t);')
    if A:
        js.append(f'gsap.set("#marker", {{x: {x40:.1f}, autoAlpha: 0}}); mk.v = 40; mkSet();')
        # 3.5: the 40 drops onto the line (out of the figure we zoomed through)
        js.append(f'tl.fromTo("#marker", {{y: -90, autoAlpha: 0}}, {{y: 0, autoAlpha: 1, duration: 0.34, ease: "power4.in", immediateRender: false}}, 3.4);')
        js.append('tl.to("#marker", {scaleY: 0.82, scaleX: 1.12, duration: 0.07, ease: "power2.out", transformOrigin: "50% 100%"}, 3.74);')
        js.append('tl.to("#marker", {scaleY: 1, scaleX: 1, duration: 0.3, ease: "back.out(1.6)"}, 3.81);')
        js.append('tl.to("#tk40", {backgroundColor: "#FF00EA", duration: 0.2}, 3.74);')
        js.append('tl.to("#tl40", {color: "#FF00EA", duration: 0.2}, 3.74);')
    else:
        js.append(f'gsap.set("#marker", {{x: {x46:.1f}}}); mk.v = 46; mkSet();')
        js.append('gsap.set(["#tk46"], {backgroundColor: "#FF00EA"}); gsap.set("#tl46", {color: "#FF00EA"});')
    # shared: 10.9 hop back to 18 (the card gives way to the rings), ride 18 -> 40 with the counts
    js.append(f'tl.to("#marker", {{x: {x18:.1f}, duration: 0.3, ease: "power3.inOut"}}, 11.2);')
    js.append('tl.to(mk, {v: 18, duration: 0.3, ease: "power3.inOut", onUpdate: mkSet}, 11.2);')
    js.append(f'tl.to("#marker", {{x: {x40:.1f}, duration: 0.9, ease: "power2.inOut"}}, 11.55);')
    js.append('mkTo(40, 11.55, 0.9);')
    js.append('tl.to("#tl18", {color: "#A885E0", duration: 0.2}, 11.45);')
    js.append('tl.to(["#tk40"], {backgroundColor: "#FF00EA", duration: 0.2}, 12.45);')
    js.append('tl.to(["#tl40"], {color: "#FF00EA", duration: 0.2}, 12.45);')
    # 16.8 "You can't get the years back": the 18-40 stretch greys and drops away
    js.append('tl.to(["#seg-a", "#tk18", "#tl18"], {backgroundColor: "rgba(255,255,255,0.25)", color: "rgba(255,255,255,0.25)", duration: 0.2}, 16.6);')
    js.append('tl.to(["#seg-a", "#tk18", "#tl18"], {y: 70, autoAlpha: 0, duration: 0.55, ease: "power2.in"}, 16.8);')
    # 24.4: third toggle, the marker rides 40 -> 46
    js.append(f'tl.to("#marker", {{x: {x46:.1f}, duration: 0.6, ease: "power2.inOut"}}, 24.5);')
    js.append('mkTo(46, 24.5, 0.6);')
    js.append('tl.to(["#tk46"], {backgroundColor: "#FF00EA", duration: 0.2}, 25.1);')
    js.append('tl.to(["#tl46"], {color: "#FF00EA", duration: 0.2}, 25.1);')
    if A:
        js.append('tl.fromTo(["#tkT", "#tlT"], {autoAlpha: 0, y: -30}, {autoAlpha: 1, y: 0, duration: 0.3, ease: "power4.out", immediateRender: false}, 26.3);')
        js.append(f'tl.to("#marker", {{x: {R}, duration: 0.6, ease: "power2.inOut"}}, 27.7);')
        js.append('tl.to(mk, {v: 50, duration: 0.6, ease: "power2.inOut", onUpdate: mkSet}, 27.7);')
        js.append('tl.to("#marker", {backgroundColor: "#FF00EA", duration: 0.25, ease: "power2.out"}, 28.05);')
    else:
        js.append('tl.to("#marker", {backgroundColor: "#FF00EA", duration: 0.25}, 26.3);')

    # ---------------- persistent: scrubber with 3 flags ----------------
    peaks = [5.1, 12.7, 24.5] if A else [4.5, 12.7, 24.5]
    sc = ['<div id="scrub-track"></div><div id="scrub-fill"></div>']
    for i, p in enumerate(peaks):
        sc.append(f'<div class="flag" id="flag{i}" style="left:{L + (R-L)*p/30.0:.1f}px"><i></i><b></b></div>')
    sc.append('<div id="scrub-dot"></div>')
    els.append(f'<div id="scrub">{"".join(sc)}</div>')
    js.append('tl.fromTo("#scrub-fill", {scaleX: 0}, {scaleX: 1, duration: 30, ease: "none"}, 0);')
    js.append(f'tl.fromTo("#scrub-dot", {{x: 0}}, {{x: {R-L}, duration: 30, ease: "none"}}, 0);')
    for i, p in enumerate(peaks):
        js.append(f'gsap.set("#flag{i}", {{autoAlpha: 0}});')
        js.append(f'tl.fromTo("#flag{i}", {{autoAlpha: 1, y: -40}}, {{autoAlpha: 1, y: 0, duration: 0.3, ease: "power4.out", immediateRender: false}}, {p});')

    els.append('<div id="src"><div class="s1">Source</div><div class="s2">Empower, 2025</div></div>')

    # ======================= SCENES =======================
    scenes = []

    if A:
        # ---- S1 A: 0-3.0 stat first ----
        h, cj = captions("a1", [(0.0, 1.15, [(0.0, ["Nearly", "*1 in 4*", "Americans"])]),
                                (1.15, 2.0, [(1.15, ["didn't start", "investing"])]),
                                (2.0, None, [(2.0, ["until", "^after 40.^"])])], composed_at=(0.0,))
        scenes.append(("s1", f'{headline("h1", "Nearly", "1 in 4")}'
                             f'<div id="g1w" style="position:absolute;left:210px;top:660px">{figure_grid("g1", cell=48)}</div>{h}'))
        js += cj
        js.append('tl.to("#g1 .lit", {scale: 1.28, duration: 0.14, ease: "power3.out", stagger: 0.006}, 2.0);')
        js.append('tl.to("#g1 .lit", {scale: 1, duration: 0.35, ease: "power2.out", stagger: 0.006}, 2.14);')
        js.append('tl.to("#g1 .lit", {fill: "#FF00EA", duration: 0.12, stagger: 0.006}, 2.0);')
        js.append('tl.to("#g1 .lit", {fill: "#8C60D2", duration: 0.4, stagger: 0.006}, 2.5);')

        # ---- S2 A: 3.0-7.5 ----
        h, cj = captions("a2", [(3.0, 4.6, [(3.0, ["So if you're", "just starting now,"])]),
                                (4.6, None, [(4.6, ["you're"]), (5.1, ["*not the exception.*"])])], composed_at=(3.0,))
        scenes.append(("s2", f'{headline("h2", "You\'re not", "the *exception*")}'
                             f'<div id="g2w" style="position:absolute;left:300px;top:760px">{figure_grid("g2", cell=30)}</div>{h}'))
        js += cj
        js.append('gsap.set("#h2-2", {autoAlpha: 0});')
        js.append('tl.fromTo("#h2-2", {autoAlpha: 1, y: 70}, {autoAlpha: 1, y: 0, duration: 0.2, ease: "power4.out", immediateRender: false}, 5.1);')
        ledger["seams"].append({"id": "s1→s2 (into one lit figure)", "cut": 3.0, "technique": "zoom-through (push)",
                                "blur": 10,
                                "exit": {"selector": "#el-s1", "axis": "z", "dir": 1},
                                "entry": {"selector": "#el-s2", "axis": "z", "dir": 1, "scanRoot": "#el-s2"}})
    else:
        # ---- S1 B: 0-3.0 scene first ----
        rg, _ = ring("r46", 250, 18, MAG, 100, "46", 250, MAG, track=False)
        h, cj = captions("b1", [(0.0, 0.8, [(0.0, ["You're 46."])]),
                                (0.8, 1.8, [(0.8, ["You just opened"]), (1.05, ["your first"])]),
                                (1.8, 2.35, [(1.8, ["investing account."])]),
                                (2.35, None, [(2.35, ["*Now what?*"])])], composed_at=(0.0,))
        scenes.append(("s1", f'<div id="r46w" style="position:absolute;left:189px;top:620px">{rg}</div>{h}'))
        js += cj
        js.append('gsap.set("#r46w", {x: 0});')
        # ---- S2 B: 3.0-7.5 ----
        h, cj = captions("b2", [(3.0, 4.3, [(3.0, ["You're not late."])]),
                                (4.3, 5.4, [(4.3, ["Nearly", "*1 in 4*", "Americans"])]),
                                (5.4, 6.25, [(5.4, ["didn't start", "investing"])]),
                                (6.25, None, [(6.25, ["until", "^after 40.^"])])], composed_at=(3.0,))
        scenes.append(("s2", f'{headline("h2", "Nearly", "1 in 4")}'
                             f'<div id="g2w" style="position:absolute;left:210px;top:660px">{figure_grid("g2", lit_initially=False, cell=48)}</div>{h}'))
        js += cj
        js.append('gsap.set("#h2", {autoAlpha: 0});')
        js.append('tl.fromTo("#h2-1", {y: 60}, {y: 0, duration: 0.18, ease: "power4.out", immediateRender: false}, 4.4);')
        js.append('tl.fromTo("#h2-2", {y: 80}, {y: 0, duration: 0.2, ease: "power4.out", immediateRender: false}, 4.45);')
        js.append('tl.set("#h2", {autoAlpha: 1}, 4.4);')
        js.append('tl.to("#g2 .lit", {fill: "#8C60D2", duration: 0.12, stagger: 0.019}, 4.6);')
        ledger["seams"].append({"id": "s1→s2 (46 pulls back into the line)", "cut": 3.0, "technique": "inverse zoom-through (pull)",
                                "blur": 10,
                                "exit": {"selector": "#el-s1", "axis": "z", "dir": -1},
                                "entry": {"selector": "#el-s2", "axis": "z", "dir": -1, "scanRoot": "#el-s2"}})

    ledger["seams"].append({"id": "s2→s3", "cut": 7.5, "technique": "cut-the-curve LEFT",
                            "exit": {"selector": "#el-s2", "axis": "x", "dir": -1},
                            "entry": {"selector": "#el-s3", "axis": "x", "dir": -1}})

    # ---- S3 shared: 7.5-15.0 the gap ----
    r51, c51 = ring("r51", 120, 22, PURPLE, 51, "51%", 76, "#fff", "Started at 18\nor younger")
    r31, c31 = ring("r31", 120, 22, MAG, 31, "31%", 76, "#fff", "Started at 40\nor later")
    r51 = r51.replace("Started at 18\nor younger", "Started at 18<br>or younger")
    r31 = r31.replace("Started at 40\nor later", "Started at 40<br>or later")
    paper = ('<div class="paper" id="paper"><div class="ph"><span class="ph1">Empower · 2025</span>'
             '<span class="ph2">Age you started investing</span></div><div class="pb">'
             '<span class="pw" id="pw0"><span class="sw"><span class="swb" id="swb51"></span><span style="position:relative;z-index:1">51%</span></span></span> '
             '<span class="pw" id="pw1">who started at 18 or younger</span> '
             '<span class="pw" id="pw2">feel confident in their investing skills.</span></div></div>')
    h, cj = captions("c3", [(7.5, 8.6, [(7.5, ["But", "*here's the gap:*"])]),
                            (12.7, 13.4, [(12.7, ["Only", "^31%^"])]),
                            (13.4, None, [(13.4, ["who started at 40", "or later do."])])],
                     composed_at=(7.5,))
    scenes.append(("s3", f'{headline("h3", "But here\'s", "the *gap*")}{paper}'
                         f'<div id="r51w" style="position:absolute;left:152px;top:680px">{r51}</div>'
                         f'<div id="r31w" style="position:absolute;left:482px;top:680px">{r31}</div>{h}'))
    js += cj
    js.append('gsap.set("#paper", {autoAlpha: 0}); gsap.set(["#pw0", "#pw1", "#pw2"], {autoAlpha: 0}); gsap.set("#swb51", {scaleX: 0});')
    js.append('tl.fromTo("#paper", {autoAlpha: 1, y: 90}, {autoAlpha: 1, y: 0, duration: 0.22, ease: "power4.out", immediateRender: false}, 8.05);')
    for i, t in enumerate([8.35, 8.6, 9.0]):
        js.append(f'tl.fromTo("#pw{i}", {{autoAlpha: 1, y: 30}}, {{autoAlpha: 1, y: 0, duration: 0.16, ease: "power4.out", immediateRender: false}}, {t});')
    js.append('tl.to("#swb51", {scaleX: 1, duration: 0.3, ease: "power3.out"}, 8.45);')
    js.append('tl.to("#paper", {y: -60, autoAlpha: 0, duration: 0.26, ease: "power3.in"}, 11.25);')
    js.append('gsap.set(["#r51w", "#r31w"], {autoAlpha: 0});')
    for sel, t, c, num in [("r51", 11.45, c51, 51), ("r31", 11.6, c31, 31)]:
        js.append(f'tl.fromTo("#{sel}w", {{autoAlpha: 1, y: 80}}, {{autoAlpha: 1, y: 0, duration: 0.2, ease: "power4.out", immediateRender: false}}, {t});')
        js.append(f'tl.fromTo("#{sel}-arc", {{strokeDashoffset: {c:.2f}}}, {{strokeDashoffset: {c*(1-num/100):.2f}, duration: 0.75, ease: "power2.out", immediateRender: false}}, {t+0.1});')
        js.append(f'(() => {{ const o = {{v: 0}}; const el = document.getElementById("{sel}-num"); '
                  f'tl.fromTo(o, {{v: 0}}, {{v: {num}, duration: 0.75, ease: "power2.out", immediateRender: false, '
                  f'onUpdate: () => {{ el.textContent = Math.round(o.v) + "%"; }}}}, {t+0.1}); }})();')
    js.append('gsap.set("#r51-arc", {strokeDashoffset: %.2f}); gsap.set("#r31-arc", {strokeDashoffset: %.2f});' % (c51, c31))
    js.append('document.getElementById("r51-num").textContent = "0%"; document.getElementById("r31-num").textContent = "0%";')
    # 12.6 "Only 31%": 51 dims, 31 pushes forward (after 0.4 s stillness)
    js.append('tl.to("#r51w", {autoAlpha: 0.32, duration: 0.3, ease: "power2.out"}, 12.7);')
    js.append('tl.to("#r31w", {scale: 1.12, duration: 0.4, ease: "back.out(1.5)"}, 12.7);')
    # 14.1 camera intent: the 31 ring slides to centre (nudge curve) before we zoom into it
    js.append('tl.to("#r51w", {autoAlpha: 0, x: -60, duration: 0.3, ease: "power3.in"}, 14.0);')
    js.append('tl.to("#r31w", {x: -17, duration: 0.14, ease: "power3.in"}, 14.05);')
    js.append('tl.to("#r31w", {x: -124, duration: 0.13, ease: "none"}, 14.19);')
    js.append('tl.to("#r31w", {x: -165, duration: 0.45, ease: "power4.out"}, 14.32);')
    ledger["seams"].append({"id": "s3→s4 (into the 31 ring)", "cut": 15.0, "technique": "zoom-through (push)", "blur": 10,
                            "exit": {"selector": "#el-s3", "axis": "z", "dir": 1},
                            "entry": {"selector": "#el-s4", "axis": "z", "dir": 1, "scanRoot": "#el-s4"}})

    # ---- S4 shared: 15.0-20.0 look closer -> Claude portfolio ----
    rbig, cbig = ring("rbig", 250, 16, MAG, 31, "31%", 170, MAG)
    h, cj = captions("c4", [(15.0, 16.3, [(15.0, ["Look closer at", "^the 31%.^"])]),
                            (16.3, 17.45, [(16.3, ["You can't get"]), (16.55, ["*the years back.*"])]),
                            (17.45, 18.4, [(17.45, ["You can start with"])]),
                            (18.4, None, [(18.4, ["*the Claude portfolio.*"])])],
                     composed_at=(15.0,))
    fan = (f'<div class="card" id="fan-l" style="left:130px;top:660px;width:254px;height:389px"><img src="assets/fan_l.png" alt=""></div>'
           f'<div class="card" id="fan-r" style="left:526px;top:660px;width:254px;height:389px"><img src="assets/fan_r.png" alt=""></div>'
           f'<div class="phone" id="ph4"><img src="assets/hold0.png" alt="" style="display:block;width:280px;height:562px;border-radius:38px;object-fit:cover"></div>'
           f'<div class="card" id="fan-c" style="left:150px;top:660px;width:600px;height:291px;border-radius:30px"><img src="assets/claude_head.png" alt="Claude portfolio"></div>')
    scenes.append(("s4", f'{headline("h4", "Look closer", "at the *31%*")}{headline("h4b", "Start with the", "*Claude portfolio*")}'
                         f'<div id="rbigw" style="position:absolute;left:190px;top:620px">{rbig}</div>{fan}{h}'))
    js += cj
    js.append('gsap.set(["#h4b", "#fan-l", "#fan-r", "#fan-c", "#ph4"], {autoAlpha: 0});')
    js.append('tl.to("#h4", {y: -40, autoAlpha: 0, duration: 0.2, ease: "power3.in"}, 18.0);')
    js.append('tl.fromTo("#h4b-1", {y: 60}, {y: 0, duration: 0.18, ease: "power4.out", immediateRender: false}, 18.2);')
    js.append('tl.fromTo("#h4b-2", {y: 80}, {y: 0, duration: 0.2, ease: "power4.out", immediateRender: false}, 18.25);')
    js.append('tl.set("#h4b", {autoAlpha: 1}, 18.2);')
    # ring -> fan (hand-authored): the ring contracts and the real screens rise into a fan
    js.append('tl.to("#rbigw", {scale: 0.4, autoAlpha: 0, duration: 0.32, ease: "power3.in"}, 18.0);')
    js.append('tl.fromTo("#fan-l", {autoAlpha: 1, y: 300, rotation: 0}, {autoAlpha: 1, y: 0, rotation: -9, duration: 0.5, ease: "power4.out", immediateRender: false}, 18.3);')
    js.append('tl.fromTo("#fan-r", {autoAlpha: 1, y: 300, rotation: 0}, {autoAlpha: 1, y: 0, rotation: 9, duration: 0.5, ease: "power4.out", immediateRender: false}, 18.36);')
    js.append('tl.fromTo("#fan-c", {autoAlpha: 1, y: 320}, {autoAlpha: 1, y: 0, duration: 0.5, ease: "power4.out", immediateRender: false}, 18.42);')
    # 19.4 dock: side cards fall away, the phone frame appears, the centre card docks into its header slot
    js.append('tl.to("#fan-l", {y: 160, rotation: -20, autoAlpha: 0, duration: 0.35, ease: "power3.in"}, 19.35);')
    js.append('tl.to("#fan-r", {y: 160, rotation: 20, autoAlpha: 0, duration: 0.35, ease: "power3.in"}, 19.35);')
    js.append('tl.to(["#h4b", "#c4p3"], {y: -30, autoAlpha: 0, duration: 0.2, ease: "power3.in"}, 19.65);')
    js.append('tl.fromTo("#ph4", {autoAlpha: 0}, {autoAlpha: 1, duration: 0.3, ease: "none", immediateRender: false}, 19.55);')
    js.append('tl.to("#fan-c", {x: -20, y: -290, scale: 0.46667, borderRadius: "82px 82px 0 0", transformOrigin: "0 0", duration: 0.55, ease: "power3.inOut"}, 19.4);')
    ledger["seams"].append({"id": "s4→s5 (Claude card docks into the phone)", "cut": 20.0, "type": "morph",
                            "technique": "carrier: card docks into phone header",
                            "exit": {"selector": "#el-s4"}, "entry": {"selector": "#el-s5"},
                            "carrier": {"out": "#fan-c", "in": "#ph-head"}})

    # ---- S5 shared: 20.0-26.0 product ----
    steps = [("01", "Pick a portfolio", 400, 21.0), ("02", "AI updates it monthly", 590, 22.4), ("03", "See what changed and why", 780, 24.5)]
    st = "".join(f'<div class="step" id="st{i}" style="top:{y}px"><div class="row"><span class="num">{n}</span>'
                 f'<span class="tg" id="tg{i}"><span class="kn" id="kn{i}"></span></span></div><div class="lb">{esc(lb)}</div></div>'
                 for i, (n, lb, y, t) in enumerate(steps))
    h, cj = captions("c5", [(20.1, 21.0, [(20.1, ["With Alinea,"])]),
                            (21.0, 22.2, [(21.0, ["you pick", "*a portfolio.*"])]),
                            (22.1, 23.6, [(22.1, ["*Each month,*"]), (22.4, ["AI updates it"])]),
                            (23.6, 24.5, [(23.6, ["and tells you"])]),
                            (24.5, None, [(24.5, ["*what changed and why.*"])])])
    scenes.append(("s5", f'<div class="phone" id="ph5"></div>'
                         f'<video id="ph-video" class="clip" src="assets/holdings_an.mp4" muted playsinline data-start="20" data-duration="6" data-track-index="3"></video>'
                         f'<img id="ph-head" src="assets/claude_head.png" alt="">{st}{h}'))
    js += cj
    js.append('tl.to("#ph-head", {autoAlpha: 0, duration: 0.35, ease: "power2.out"}, 20.3);')
    js.append('gsap.set(["#st0", "#st1", "#st2"], {autoAlpha: 0.4});')
    for i, (n, lb, y, t) in enumerate(steps):
        js.append(f'tl.to("#st{i}", {{autoAlpha: 1, duration: 0.15}}, {t});')
        js.append(f'tl.to("#tg{i}", {{backgroundColor: "#8C60D2", duration: 0.2, ease: "power2.out"}}, {t});')
        js.append(f'tl.to("#kn{i}", {{x: 36, duration: 0.3, ease: "back.out(1.6)"}}, {t});')
    ledger["seams"].append({"id": "s5→s6", "cut": 26.0, "technique": "cut-the-curve LEFT",
                            "exit": {"selector": "#el-s5", "axis": "x", "dir": -1},
                            "entry": {"selector": "#el-s6", "axis": "x", "dir": -1}})

    # ---- S6: 26.0-30.0 end beat ----
    if A:
        pages = [(26.0, 26.9, [(26.0, ["Nearly", "*1 in 4*"])]),
                 (26.9, 27.7, [(26.9, ["started", "^after 40.^"])]),
                 (27.7, None, [(27.7, ["Today can be"]), (27.95, ["*your start.*"])])]
    else:
        pages = [(26.0, 26.9, [(26.0, ["You're 46."])]),
                 (26.9, 27.5, [(26.9, ["Day one:"])]),
                 (27.5, None, [(27.5, ["one portfolio,"]), (27.8, ["*$100.*"])])]
    h, cj = captions("c6", pages, composed_at=(26.0,))
    scenes.append(("s6", f'<div id="endlab"><span>START WITH</span></div><div id="end100">$100</div>'
                         f'<div id="endrow"><img class="mk" src="assets/mark-white.svg" alt="Alinea"><img class="bd" src="assets/app-store-badge.svg" alt="Download on the App Store"></div>{h}'))
    js += cj
    js.append('gsap.set(["#endlab", "#end100", "#endrow"], {autoAlpha: 0});')
    js.append('tl.fromTo("#endlab", {autoAlpha: 1, y: 60}, {autoAlpha: 1, y: 0, duration: 0.18, ease: "power4.out", immediateRender: false}, 26.5);')
    js.append('tl.fromTo("#end100", {autoAlpha: 1, y: 90}, {autoAlpha: 1, y: 0, duration: 0.22, ease: "power4.out", immediateRender: false}, 26.6);')
    js.append('tl.fromTo("#endrow", {autoAlpha: 1, y: 50}, {autoAlpha: 1, y: 0, duration: 0.18, ease: "power4.out", immediateRender: false}, 26.82);')

    # ---------------- assemble ----------------
    scene_html = "\n".join(f'      <div id="el-{sid}" class="scene">{body}</div>' for sid, body in scenes)
    body = (f'    <div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="1080" data-height="1920" data-fps="30">\n'
            f'      <div id="ground"></div><div id="glow"></div>\n{scene_html}\n      ' + "\n      ".join(els) + "\n    </div>")
    doc = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>{CSS}
    </style>
  </head>
  <body>
{body}
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + l for l in js).lstrip()}
      // <seams:auto>
      // </seams:auto>
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    out = os.path.join(HERE, f"AN-A2-{variant}")
    os.makedirs(out, exist_ok=True)
    if os.path.exists(os.path.join(out, "assets")):
        shutil.rmtree(os.path.join(out, "assets"))
    shutil.copytree(SHARED, os.path.join(out, "assets"))
    open(os.path.join(out, "index.html"), "w").write(doc)
    json.dump(ledger, open(os.path.join(out, "ledger.json"), "w"), indent=2, ensure_ascii=False)
    if not os.path.exists(os.path.join(out, "hyperframes.json")):
        shutil.copy(os.path.join(HERE, "..", "TH", "TH-A1-A", "hyperframes.json"), out)
    print("wrote", out)


if __name__ == "__main__":
    for v in (sys.argv[1:] or ["A", "B"]):
        build(v)
