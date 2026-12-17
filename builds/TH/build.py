#!/usr/bin/env python3
"""Build the four talking-head edits (TH-A1-A/B Quinn, TH-A2-A/B Greg).

Step 1 (ffmpeg): cut each raw Focal clip on its pauses (> 0.22 s, from
silencedetect), never inside a stat sentence, alternate normal / 1.15x
framing, upscale 720p -> 1080x1920 30 fps, join into one A-roll with audio.
The stat-behind-the-head line gets a "low" framing (presenter dropped 300 px,
top filled with a blurred extension) so the head only clips the bottom of the
stat, plus a rembg cut-out matte.
Step 2: write a HyperFrames page per deliverable (captions, labels, stat
cards, real app screen cards, progress counter, end card).

Caption text = the script (scripts/data-angle-scripts.html) except where the
user's rule "always write Nearly 4 in 10 / Nearly 1 in 4" adds "Nearly", and
Greg's "investing skills" wording (storyboards/TH-A1-A2.md). Both are flagged.

Usage: python3 build.py [aroll] [TH-A1-A ...]
"""
import html, json, os, re, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RAW = os.path.join(ROOT, "media", "th")
WORK = os.path.join(ROOT, "work", "TH")
W, H, FPS = 1080, 1920, 30
PUNCH = 1.15
DROP = {"quinn": 300, "greg": 480}   # px the presenter drops for the stat-behind-head line
PAD_IN, PAD_OUT = 0.05, 0.09
E = html.escape

END_CARD = ("Alinea Advisory Services LLC, SEC-registered adviser. Alinea Employee. Scripted. Not a paid "
            "endorsement. AI Generated Content. Investing involves risk, incl. loss of principal. Past "
            "performance \u2260 future results. Not a recommendation or advice. No guarantee. Screens and $100 "
            "are examples, not actual accounts or results. The Claude playlist uses Claude to research and set "
            "weights. All playlists rebalance automatically on the first Friday of every month, with no human "
            "review. Alinea is the adviser. Portfolios are standard. Names/logos belong to their owners; not "
            "affiliated with or endorsed by Alinea. App use = Terms & Privacy acceptance. "
            "www.alinea-invest.com/legal/home")
SRC_PHILLY = "Source: Philadelphia Fed, 2025"
SRC_EMPOWER = "Source: Empower, 2025"

# Speech segments per raw clip: (start, end, caption text). Times from ffmpeg
# silencedetect (Quinn -34 dB, Greg -30 dB, min pause 0.22 s); text matched to the
# script and to Focal's transcript. "~" marks a word that is shown but not spoken
# (the "Nearly" rule); it is highlighted together with the next word.
CLIPS = {
    "q_openA": [(0.236, 5.713, "~Nearly 4 in 10 Americans who don't own stock say they don't understand the stock market."),
                (6.297, 7.830, "So you open another tab."),
                (8.326, 9.056, "And another.")],
    "q_openB": [(0.000, 1.638, "It's 11:40 PM."),
                (2.177, 3.736, "Third thread on index funds."),
                (4.207, 5.943, "Still no idea what to buy."),
                (6.721, 7.469, "You're not alone."),
                (7.848, 11.072, "Nearly 4 in 10 who don't own stock say the same.")],
    # Quinn body: Focal's transcript of this clip is garbled, so this split is
    # by pause structure only (see storyboard). Verify before upload.
    "q_body": [(0.304, 3.018, "The #1 reason people don't invest?"),
               (3.817, 5.451, "44% say it's money."),
               (6.231, 9.257, "So that's two walls: money, and understanding."),
               (9.511, 10.966, "Here's the part the number leaves out:"),
               (11.549, 13.662, "more jargon doesn't fix it. Knowing why does."),
               (14.310, 17.207, "With Alinea, you pick a portfolio."),
               (17.781, 19.612, "Each month, AI updates it and tells you what changed and why."),
               (19.889, 21.009, "~Nearly 4 in 10 say they don't get it."),
               (21.819, 23.736, "Start where every change comes with a why."),
               (24.311, 26.080, "Start with $100.")],
    "q_closeB": [(0.000, 1.546, "11:41 PM."),
                 (2.006, 3.070, "One portfolio."),
                 (3.478, 4.941, "Every change explained."),
                 (5.398, 7.072, "Start with $100.")],
    "g_openA": [(0.000, 4.615, "Nearly 1 in 4 Americans didn't start investing until after 40."),
                (5.311, 7.292, "So if you're just starting now,"),
                (7.825, 8.795, "you're not the exception.")],
    "g_openB": [(0.000, 1.203, "You're 46."),
                (1.717, 3.694, "You just opened your first investing account."),
                (4.382, 4.759, "Now what?"),
                (5.633, 6.344, "You're not late."),
                (6.835, 10.769, "Nearly 1 in 4 Americans didn't start investing until after 40.")],
    "g_body": [(0.256, 1.001, "But here's the gap:"),
               (1.858, 6.845, "51% who started at 18 or younger feel confident in their investing skills."),
               (7.583, 10.352, "Only 31% who started at 40 or later do."),
               (11.340, 12.916, "Look closer at the 31%."),
               (13.501, 14.611, "You can't get the years back."),
               (15.404, 17.171, "You can start with the Claude portfolio."),
               (17.731, 19.633, "With Alinea, you pick a portfolio."),
               (20.068, 23.546, "Each month, AI updates it and tells you what changed and why."),
               (24.248, 25.984, "~Nearly 1 in 4 started after 40."),
               (26.638, 27.913, "Today can be your start."),
               (28.542, 30.080, "Start with $100.")],
    "g_closeB": [(0.000, 1.182, "You're 46."),
                 (2.099, 2.709, "Day one:"),
                 (3.402, 4.506, "one portfolio,"),
                 (4.974, 5.831, "$100.")],
}

# Deliverables: ordered (clip, segment indices). Beats are keyed by caption text.
D = {
    "TH-A1-A": dict(who="quinn", parts=[("q_openA", [0, 1, 2]), ("q_body", list(range(10)))],
                    behind=("q_openA", 0, ["Nearly", "4 in 10"]),
                    stat_card=("q_body", 1, "44%", "say it's money", SRC_PHILLY),
                    progress=[("q_openA", 0, "1/3"), ("q_body", 0, "2/3"), ("q_body", 3, "3/3")],
                    chips=[("q_openA", 0, SRC_PHILLY), ("q_body", 0, SRC_PHILLY), ("q_body", 1, SRC_PHILLY), ("q_body", 2, SRC_PHILLY), ("q_body", 7, SRC_PHILLY)],
                    product=[("q_body", 5), ("q_body", 6)], claude=None, opener_b=None),
    "TH-A1-B": dict(who="quinn", parts=[("q_openB", [0, 1, 2, 3, 4]), ("q_body", list(range(7))), ("q_closeB", [0, 1, 2, 3])],
                    behind=("q_openB", 4, ["Nearly", "4 in 10"]),
                    stat_card=("q_body", 1, "44%", "say it's money", SRC_PHILLY),
                    progress=[("q_openB", 4, "1/3"), ("q_body", 0, "2/3"), ("q_body", 3, "3/3")],
                    chips=[("q_openB", 4, SRC_PHILLY), ("q_body", 0, SRC_PHILLY), ("q_body", 1, SRC_PHILLY), ("q_body", 2, SRC_PHILLY)],
                    product=[("q_body", 5), ("q_body", 6)], claude=None, opener_b=("phone", "q_openB", [0, 1, 2])),
    "TH-A2-A": dict(who="greg", parts=[("g_openA", [0, 1, 2]), ("g_body", list(range(11)))],
                    behind=("g_openA", 0, ["Nearly", "1 in 4"]),
                    rings=("g_body", [1, 2]),
                    progress=[("g_openA", 0, "1/3"), ("g_body", 0, "2/3"), ("g_body", 3, "3/3")],
                    chips=[("g_openA", 0, SRC_EMPOWER), ("g_body", 8, SRC_EMPOWER)],
                    product=[("g_body", 6), ("g_body", 7)], claude=("g_body", 5), opener_b=None),
    "TH-A2-B": dict(who="greg", parts=[("g_openB", [0, 1, 2, 3, 4]), ("g_body", list(range(8))), ("g_closeB", [0, 1, 2, 3])],
                    behind=("g_openB", 4, ["Nearly", "1 in 4"]),
                    rings=("g_body", [1, 2]),
                    progress=[("g_openB", 4, "1/3"), ("g_body", 0, "2/3"), ("g_body", 3, "3/3")],
                    chips=[("g_openB", 4, SRC_EMPOWER)],
                    product=[("g_body", 6), ("g_body", 7)], claude=("g_body", 5), opener_b=("tag46", "g_openB", [0, 1, 2]),
                    end_cta="Day one: one portfolio, $100."),
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("FAILED: " + " ".join(cmd) + "\n" + r.stderr[-2000:])


def syllables(word):
    w = word.lower().replace("~", "")
    spoken = {"#1": 3, "44%": 5, "51%": 5, "31%": 5, "$100": 5, "$100.": 5, "11:40": 4, "11:41": 4, "pm.": 2, "pm": 2,
              "ai": 2, "46.": 3, "46": 3, "40": 2, "40.": 2, "40,": 2, "18": 2, "10": 1, "4": 1, "1": 1}
    if w in spoken:
        return spoken[w]
    w = re.sub(r"[^a-z']", "", w)
    if not w:
        return 1
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith("le") and n > 1:
        n -= 1
    return max(1, n)


def plan(name):
    """Return the edit list: [{clip, s, e, text, t0, t1, frame}] with output times."""
    d = D[name]
    edits, t = [], 0.0
    for clip, idxs in d["parts"]:
        segs = CLIPS[clip]
        for k, i in enumerate(idxs):
            s, e, text = segs[i]
            dur_clip = segs[-1][1]
            s2 = max(0.0, s - PAD_IN)
            e2 = min(e + PAD_OUT, dur_clip)
            # keep within neighbours
            if k > 0 and idxs[k - 1] == i - 1:
                s2 = max(s2, (segs[i - 1][1] + s) / 2)
            if k + 1 < len(idxs) and idxs[k + 1] == i + 1:
                e2 = min(e2, (e + segs[i + 1][0]) / 2)
            edits.append(dict(clip=clip, idx=i, s=s2, e=e2, ws=s, we=e, text=text, t0=t, t1=t + (e2 - s2)))
            t += e2 - s2
    # framing: alternate normal / punch; the behind-head segment is "low"
    bclip, bidx = d["behind"][0], d["behind"][1]
    alt = 0
    for ed in edits:
        if ed["clip"] == bclip and ed["idx"] == bidx:
            ed["frame"] = "low"
        else:
            ed["frame"] = "punch" if alt % 2 else "normal"
            alt += 1
    return edits


def word_times(ed):
    """Spread the caption words over the spoken part of the segment by syllables."""
    words = ed["text"].split(" ")
    off = ed["t0"] + (ed["ws"] - ed["s"])
    span = (ed["we"] - ed["ws"])
    syl = [0 if w.startswith("~") else syllables(w) for w in words]
    tot = sum(syl) or 1
    out, acc = [], 0
    for w, n in zip(words, syl):
        out.append((w.lstrip("~"), off + span * acc / tot, off + span * (acc + n) / tot))
        acc += n
    # silent "~" words light up with the next word
    for i in range(len(out) - 2, -1, -1):
        if out[i][1] == out[i][2]:
            out[i] = (out[i][0], out[i + 1][1], out[i + 1][2])
    return out


def build_aroll(name):
    edits = plan(name)
    drop = DROP[D[name]["who"]]
    out = os.path.join(WORK, name)
    tmp = os.path.join(WORK, "tmp", name)
    os.makedirs(tmp, exist_ok=True)
    parts = []
    for n, ed in enumerate(edits):
        src = os.path.join(RAW, ed["clip"] + ".mp4")
        p = os.path.join(tmp, f"p{n:02d}.mp4")
        dur = ed["e"] - ed["s"]
        if ed["frame"] == "normal":
            vf = f"[0:v]scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p[v]"
        elif ed["frame"] == "punch":
            cw, ch = round(720 / PUNCH / 2) * 2, round(1280 / PUNCH / 2) * 2
            vf = (f"[0:v]crop={cw}:{ch}:{(720 - cw) // 2}:{round((1280 - ch) * 0.25)},"
                  f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p[v]")
        else:  # low: presenter dropped DROP px, top filled with a blurred, darkened extension
            vf = (f"[0:v]scale={W}:{H}:flags=lanczos,fps={FPS},split[a][b];"
                  f"[a]crop={W}:{H//2}:0:0,scale={W}:{H},gblur=sigma=40,eq=brightness=-0.24:saturation=0.8[bg];"
                  f"[b]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lt(Y,90),255*Y/90,255)'[fg];"
                  f"[bg][fg]overlay=0:{drop},format=yuv420p[v]")
        af = f"[0:a]aresample=48000,afade=t=in:d=0.012,afade=t=out:st={max(0, dur - 0.015):.3f}:d=0.015[a]"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ed['s']:.3f}", "-t", f"{dur:.3f}", "-i", src,
             "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-g", "30", "-c:a", "pcm_s16le",
             "-ar", "48000", p.replace(".mp4", ".mov")])
        parts.append(p.replace(".mp4", ".mov"))
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    joined = os.path.join(tmp, "joined.mov")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
    # loudness: -16 LUFS integrated, -1.5 dBTP
    run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", os.path.join(out, "assets", "aroll.mp4")])
    # cut-out matte for the low-framed stat segment
    b = next(ed for ed in edits if ed["frame"] == "low")
    run([os.path.join(ROOT, "work", "DS-A1", "make_matte.sh"), os.path.join(out, "assets", "aroll.mp4"),
         f"{b['t0']:.3f}", f"{b['t1'] - b['t0']:.3f}", os.path.join(out, "assets", "matte.webm")])
    with open(os.path.join(tmp, "edits.json"), "w") as f:
        json.dump(edits, f, indent=1)
    print("a-roll", name, f"{edits[-1]['t1']:.2f}s")


def find(edits, clip, idx):
    return next(ed for ed in edits if ed["clip"] == clip and ed["idx"] == idx)


def pages(words, maxc=21):
    """Group words into caption pages of up to 2 lines of maxc characters."""
    out, page, line = [], [], []
    def flush_line():
        nonlocal line
        if line:
            page.append(line)
            line = []
    for w in words:
        if line and len(" ".join(x[0] for x in line + [w])) > maxc:
            flush_line()
            if len(page) == 2:
                out.append(page)
                page = []
        line.append(w)
        if w[0].endswith((".", "?", ":")) and len(page) == 1:
            flush_line()
            out.append(page)
            page = []
    flush_line()
    if page:
        out.append(page)
    return out


def build_page(name):
    d = D[name]
    out = os.path.join(WORK, name)
    edits = json.load(open(os.path.join(WORK, "tmp", name, "edits.json")))
    total = edits[-1]["t1"]
    cta = edits[-1]
    end_start = cta["t0"]
    dur = round(max(total, end_start + 2.5) + 0.6, 2)
    A = os.path.join(out, "assets")
    os.makedirs(os.path.join(A, "fonts"), exist_ok=True)
    shared = os.path.join(ROOT, "work", "DS-A1", "shared")
    for f in ["gsap.min.js", "app-store-badge.svg", "holdings_slow.mp4"]:
        shutil.copy(os.path.join(shared, f), os.path.join(A, f))
    for f in ["InstrumentSans-Medium.ttf", "InstrumentSans-SemiBold.ttf", "InstrumentSans-Bold.ttf",
              "InstrumentSans_Condensed-Bold.ttf", "tiktok-sans-latin-700-normal.woff2"]:
        shutil.copy(os.path.join(ROOT, "brand", "fonts", f), os.path.join(A, "fonts", f))
    shutil.copy(os.path.join(ROOT, "brand", "logos", "mark-white.svg"), os.path.join(A, "mark-white.svg"))
    if d.get("claude"):
        shutil.copy(os.path.join(WORK, "claude_header.mp4"), os.path.join(A, "claude_header.mp4"))

    els, js = [], []
    els.append(f'<video id="aroll" class="clip footage" src="assets/aroll.mp4" data-has-audio="true" playsinline '
               f'data-start="0" data-duration="{total:.3f}" data-track-index="0"></video>')

    # stat behind the head (between a-roll and its cut-out)
    b = next(ed for ed in edits if ed["frame"] == "low")
    small, big = d["behind"][2]
    els.append(f'<div id="behind" class="clip" data-start="{b["t0"]:.3f}" data-duration="{b["t1"]-b["t0"]:.3f}" data-track-index="1">'
               f'<div class="behind-small">{E(small)}</div><div class="behind-big">{E(big)}</div></div>')
    js.append(f'tl.fromTo("#behind", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {b["t0"]+0.05:.3f});')
    els.append(f'<video id="matte" class="clip" src="assets/matte.webm" muted playsinline data-start="{b["t0"]:.3f}" '
               f'data-duration="{b["t1"]-b["t0"]:.3f}" data-track-index="2"></video>')

    # captions: one page at a time, current word highlighted
    chips = {(c, i): s for c, i, s in d["chips"]}
    cap_n = 0
    for ed in edits:
        wt = word_times(ed)
        pg = pages(wt)
        for pi, page in enumerate(pg):
            ws = [w for ln in page for w in ln]
            st = ed["t0"] if pi == 0 else ws[0][1]
            en = ed["t1"] if pi == len(pg) - 1 else pg[pi + 1][0][0][1]
            if ed is cta:
                en = min(en, end_start + 0.001)
            if en - st < 0.05:
                continue
            cid = f"c{cap_n}"
            cap_n += 1
            rows, k = [], 0
            for ln in page:
                spans = []
                for w in ln:
                    spans.append(f'<span class="w" id="{cid}w{k}">{E(w[0])}</span>')
                    k += 1
                rows.append(f'<div class="ln">{" ".join(spans)}</div>')
            chip = chips.get((ed["clip"], ed["idx"]))
            chip_html = f'<div class="chip">{E(chip)}</div>' if chip else ""
            els.append(f'<div id="{cid}" class="clip cap" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="4">'
                       f'{"".join(rows)}{chip_html}</div>')
            for wi, w in enumerate(ws):
                js.append(f'tl.set("#{cid}w{wi}", {{backgroundColor: "#8C60D2"}}, {max(w[1], st):.3f});')
                nxt = ws[wi + 1][1] if wi + 1 < len(ws) else en - 0.04
                off = nxt if nxt > w[1] else w[2]   # a silent word shares the next word's slot
                off = min(off, en - 0.04)
                if off > w[1]:
                    js.append(f'tl.set("#{cid}w{wi}", {{backgroundColor: "rgba(140,96,210,0)"}}, {off:.3f});')

    # glass stat card (Quinn)
    if d.get("stat_card"):
        c, i, num, lab, src = d["stat_card"]
        ed = find(edits, c, i)
        prev = find(edits, c, i - 1)
        st, en = ed["t0"] + 0.1, find(edits, c, i + 1)["t1"]
        els.append(f'<div id="statcard" class="clip glass statcard" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5">'
                   f'<div class="stat-num">{E(num)}</div><div class="stat-label">{E(lab)}</div><div class="chip">{E(src)}</div></div>')
        js.append(f'tl.fromTo("#statcard", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {st:.3f});')

    # 51% vs 31% rings (Greg)
    if d.get("rings"):
        c, idxs = d["rings"]
        st = find(edits, c, idxs[0])["t0"] + 0.05
        en = find(edits, c, idxs[-1])["t1"]
        t31 = find(edits, c, idxs[-1])["t0"]
        circ = 2 * 3.14159 * 92
        def ring(rid, pct, label):
            return (f'<div class="ring"><svg viewBox="0 0 220 220" width="170" height="170">'
                    f'<circle cx="110" cy="110" r="92" class="ring-bg"/>'
                    f'<circle id="{rid}" cx="110" cy="110" r="92" class="ring-fg" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" transform="rotate(-90 110 110)"/>'
                    f'</svg><div class="ring-num">{pct}%</div><div class="ring-label">{E(label)}</div></div>')
        els.append(f'<div id="rings" class="clip glass rings" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5">'
                   f'<div class="ring-row">{ring("r51", 51, "Started at 18 or younger")}{ring("r31", 31, "Started at 40 or later")}</div>'
                   f'<div class="ring-cap">feel confident in their investing skills</div><div class="chip">{E(SRC_EMPOWER)}</div></div>')
        js.append(f'tl.fromTo("#rings", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {st:.3f});')
        js.append(f'tl.to("#r51", {{strokeDashoffset: {circ*(1-0.51):.1f}, duration: 0.8, ease: "power2.out"}}, {st+0.2:.3f});')
        js.append(f'tl.to("#r31", {{strokeDashoffset: {circ*(1-0.31):.1f}, duration: 0.8, ease: "power2.out"}}, {t31+0.1:.3f});')

    # Claude portfolio header card (Greg), real recording cropped to the header only
    if d.get("claude"):
        ed = find(edits, *d["claude"])
        els.append(f'<video id="claudecard" class="clip screen" src="assets/claude_header.mp4" muted playsinline '
                   f'data-start="{ed["t0"]:.3f}" data-duration="{ed["t1"]-ed["t0"]:.3f}" data-track-index="5"></video>')
        js.append(f'tl.fromTo("#claudecard", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {ed["t0"]:.3f});')

    # product beat: real holdings screen card at 90% width, plus callouts
    p0 = find(edits, *d["product"][0])
    p1 = find(edits, *d["product"][-1])
    st, en = p0["t0"], p1["t1"]
    els.append(f'<video id="screencard" class="clip screen" src="assets/holdings_slow.mp4" muted playsinline '
               f'data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5"></video>')
    js.append(f'tl.fromTo("#screencard", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {st:.3f});')
    for k, (txt, t) in enumerate([("Why each stock is held", st + 0.6), ("AI updates the weights monthly", p1["t0"] + 0.2)]):
        els.append(f'<div id="call{k}" class="clip callout" style="top:{912 + k*64}px" data-start="{t:.3f}" data-duration="{en-t:.3f}" data-track-index="6">{E(txt)}</div>')
        js.append(f'tl.fromTo("#call{k}", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power3.out"}}, {t:.3f});')

    # B openers: coded phone card (Quinn) or "46" tag (Greg)
    if d.get("opener_b"):
        kind, c, idxs = d["opener_b"]
        st = find(edits, c, idxs[0])["t0"]
        en = find(edits, c, idxs[-1])["t1"]
        if kind == "phone":
            els.append(f'<div id="phone" class="clip" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5">'
                       '<div id="phone-time">11:40 PM</div>'
                       + "".join(f'<div class="tab" id="tab{k}"><div class="tab-bar"></div><div class="tab-line w90"></div>'
                                 f'<div class="tab-line w70"></div><div class="tab-line w80"></div></div>' for k in range(3))
                       + '</div>')
            js.append(f'tl.fromTo("#phone", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {st:.3f});')
            for k, idx in enumerate(idxs):
                t = find(edits, c, idx)["t0"] + 0.1
                js.append(f'tl.fromTo("#tab{k}", {{y: 200, opacity: 0}}, {{y: {k*-26}, opacity: 1, duration: 0.3, ease: "power3.out"}}, {t:.3f});')
        else:
            els.append(f'<div id="tag46" class="clip glass tag46" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5">46</div>')
            js.append(f'tl.fromTo("#tag46", {{opacity: 0, scale: 0.85}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.7)"}}, {st+0.05:.3f});')

    # progress counter (stat, gap, plan)
    prog = [(find(edits, c, i)["t0"], lab) for c, i, lab in d["progress"]]
    for k, (t, lab) in enumerate(prog):
        e2 = prog[k + 1][0] if k + 1 < len(prog) else p1["t1"]
        els.append(f'<div id="prog{k}" class="clip progress" data-start="{t:.3f}" data-duration="{e2-t:.3f}" data-track-index="7">{lab}</div>')

    # labels from 0 s until the end card (which repeats both)
    els.append(f'<div id="labels" class="clip labels" data-start="0" data-duration="{end_start:.3f}" data-track-index="8">'
               '<span class="label">Alinea Employee</span><span class="label">AI Generated Content</span></div>')

    # end card, from the CTA line to the end (at least 1 s; here >= 2.5 s)
    els.append(f'<div id="endcard" class="clip" data-start="{end_start:.3f}" data-duration="{dur-end_start:.3f}" data-track-index="9">'
               '<img id="end-mark" src="assets/mark-white.svg" alt="Alinea">'
               f'<div id="end-cta">{E(d.get("end_cta", "Start with $100."))}</div>'
               '<img id="end-badge" src="assets/app-store-badge.svg" alt="Download on the App Store">'
               f'<p id="end-legal">{E(END_CARD)}</p></div>')
    js.append(f'tl.fromTo("#endcard", {{opacity: 0}}, {{opacity: 1, duration: 0.25}}, {end_start:.3f});')
    js.append(f'tl.fromTo("#end-mark", {{opacity: 0, scale: 0.9}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "power3.out"}}, {end_start+0.1:.3f});')
    js.append(f'tl.fromTo("#end-cta", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {end_start+0.2:.3f});')
    js.append(f'tl.fromTo("#end-badge", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {end_start+0.35:.3f});')

    doc = TEMPLATE.replace("__ELEMENTS__", "\n      ".join(els)).replace("__JS__", "\n      ".join(js)).replace("__DUR__", f"{dur:.2f}")
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(doc)
    if not os.path.exists(os.path.join(out, "hyperframes.json")):
        shutil.copy(os.path.join(ROOT, "work", "setup-test", "hyperframes.json"), os.path.join(out, "hyperframes.json"))
    print("page", name, f"{dur:.2f}s", "end card from", f"{end_start:.2f}")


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
      .footage { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
      #matte { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 3; }
      #behind { position: absolute; left: 0; right: 0; top: 360px; z-index: 2; text-align: center; }
      .behind-small { font-family: "Instrument Sans Condensed"; font-weight: 700; font-size: 110px; line-height: 1;
                      color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,0.4); }
      .behind-big { font-family: "Instrument Sans Condensed"; font-weight: 700; font-size: 300px; line-height: 0.9;
                    color: var(--purple-light); letter-spacing: -0.02em; text-shadow: 0 8px 40px rgba(0,0,0,0.35); }
      .glass { background: rgba(255,255,255,0.16); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px);
               border: 1px solid rgba(255,255,255,0.28); border-radius: 32px; }
      .cap { position: absolute; left: 120px; width: 660px; top: 1040px; z-index: 6; text-align: center; }
      .ln { font-family: "TikTok Sans"; font-weight: 700; font-size: 54px; line-height: 1.26; color: #fff;
            -webkit-text-stroke: 7px #000; paint-order: stroke fill; white-space: nowrap; }
      .w { border-radius: 10px; padding: 0 8px; margin: 0 -8px; background-color: rgba(140,96,210,0); }
      .chip { display: inline-block; margin-top: 14px; padding: 8px 16px; border-radius: 999px; background: rgba(11,11,11,0.62);
              font-family: "Instrument Sans"; font-weight: 500; font-size: 26px; color: var(--grey); -webkit-text-stroke: 0; }
      .statcard { position: absolute; left: 120px; width: 600px; top: 800px; z-index: 5; padding: 22px 30px 20px; }
      .stat-num { display: inline-block; font-family: "Instrument Sans"; font-weight: 700; font-size: 96px; line-height: 1; color: #fff; }
      .stat-label { display: inline-block; font-family: "Instrument Sans"; font-weight: 500; font-size: 40px; color: #fff; margin-left: 18px; }
      .rings { position: absolute; left: 120px; width: 660px; top: 640px; z-index: 5; padding: 30px 30px 26px; text-align: center; }
      .ring-row { display: flex; justify-content: space-around; }
      .ring { position: relative; width: 290px; display: flex; flex-direction: column; align-items: center; }
      .ring-bg { fill: none; stroke: rgba(255,255,255,0.22); stroke-width: 22; }
      .ring-fg { fill: none; stroke: var(--purple-light); stroke-width: 22; stroke-linecap: round; }
      .ring-num { position: absolute; top: 56px; left: 0; right: 0; font-family: "Instrument Sans"; font-weight: 700; font-size: 50px; color: #fff; }
      .ring-label { margin-top: 8px; font-family: "Instrument Sans"; font-weight: 600; font-size: 26px; color: #fff; }
      .ring-cap { margin-top: 12px; font-family: "Instrument Sans"; font-weight: 500; font-size: 30px; color: #fff; }
      .screen { position: absolute; left: 54px; width: 972px; top: 370px; height: 520px; z-index: 5; border-radius: 40px;
                overflow: hidden; box-shadow: 0 30px 80px rgba(0,0,0,0.55); background: #000; object-fit: cover; object-position: top center; }
      #claudecard { height: 471px; }
      .callout { position: absolute; left: 120px; z-index: 6; padding: 12px 22px; border-radius: 14px; background: var(--purple);
                 color: #fff; font-family: "Instrument Sans"; font-weight: 600; font-size: 32px; box-shadow: 0 10px 30px rgba(0,0,0,0.35); }
      .progress { position: absolute; top: 296px; right: 192px; z-index: 8; padding: 10px 20px; border-radius: 999px;
                  background: rgba(11,11,11,0.6); color: #fff; font-family: "Instrument Sans"; font-weight: 600; font-size: 28px; }
      .labels { position: absolute; top: 296px; left: 120px; z-index: 8; display: flex; gap: 12px; }
      .label { padding: 10px 18px; border-radius: 12px; background: rgba(11,11,11,0.72); color: #fff;
               font-family: "Instrument Sans"; font-weight: 500; font-size: 28px; }
      #phone { position: absolute; left: 120px; top: 380px; width: 280px; height: 380px; border-radius: 48px; z-index: 5;
               border: 8px solid #1c1c1e; background: #101014; box-shadow: 0 30px 90px rgba(0,0,0,0.6); overflow: hidden; }
      #phone-time { position: absolute; top: 32px; left: 0; right: 0; text-align: center; color: #fff;
                    font-family: "Instrument Sans"; font-weight: 600; font-size: 46px; }
      .tab { position: absolute; left: 18px; right: 18px; top: 150px; height: 240px; border-radius: 20px; background: #f2f2f5;
             box-shadow: 0 -6px 24px rgba(0,0,0,0.45); overflow: hidden; }
      .tab-bar { height: 40px; background: #dcdce2; margin-bottom: 20px; }
      .tab-line { height: 16px; border-radius: 8px; background: #c4c4cc; margin: 0 20px 14px; }
      .w90 { width: 85%; } .w70 { width: 65%; } .w80 { width: 75%; }
      .tag46 { position: absolute; left: 120px; top: 560px; z-index: 5; padding: 18px 34px; font-family: "Instrument Sans";
               font-weight: 700; font-size: 120px; line-height: 1; color: #fff; }
      #endcard { position: absolute; inset: 0; z-index: 9; background: var(--purple); }
      #end-mark { position: absolute; top: 330px; left: 50%; width: 260px; margin-left: -130px; }
      #end-cta { position: absolute; top: 720px; left: 0; right: 0; text-align: center; color: #fff;
                 font-family: "Instrument Sans"; font-weight: 700; font-size: 80px; padding: 0 140px; line-height: 1.15; }
      #end-badge { position: absolute; top: 1000px; left: 50%; width: 420px; margin-left: -210px; }
      #end-legal { position: absolute; left: 70px; right: 70px; top: 1210px; color: #fff; text-align: center;
                   font-family: "Instrument Sans"; font-weight: 500; font-size: 22px; line-height: 1.4; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920" data-fps="30">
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
    args = sys.argv[1:]
    do_aroll = "aroll" in args
    names = [a for a in args if a in D] or list(D)
    for n in names:
        if do_aroll:
            build_aroll(n)
        build_page(n)
