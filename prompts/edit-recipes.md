# Edit recipes

Reusable instructions for HyperFrames builds, adapted from Chandler Intelligence's "How to Edit Videos with Claude" guide to Alinea's brand. Sizes are for 1080×1920 at 30 fps. When the user approves a change to one of these, update it here.

## Storyboard (always first)
Before touching footage, write a storyboard table: one row per beat with the time, the exact words, what is on screen, and the tool or component. Don't render until it is approved.

## Captions
Transcribe with Whisper, word-level timestamps. Captions in TikTok Sans 700, 64 px, white with a 6 px black stroke, centred at 61.5% of frame height. Up to 3 words at a time. Only the word being spoken is highlighted: a brand-purple (#8C60D2) box with 8 px rounded corners behind that word; the others have no box. Each chunk cuts on exactly when its first word is spoken. Captions never cover a stat card, a label or the end card.

## Text behind the person
Cut the person out with person segmentation (Apple Vision on Mac; rembg elsewhere). Put the stat word or number between the footage and the cut-out so the head covers part of the letters. Instrument Sans Condensed Bold, 300–420 px, white or #A885E0, centred at 22–28% of frame height. Each line fades up over 12 frames (ease-out cubic, rising 2% of frame height), the second line 4 frames after the first.

## Big stat text (talking head, opener A)
IH788-01 style: the number in bold yellow (match the style card), 220–300 px, popping in on the spoken number with a 6-frame scale from 85% to 100% (ease-out back). Source chip under it.

## Glass stat card
Rounded 32 px card, white at 14% with 24 px backdrop blur, 1 px white border at 25%. Number in Instrument Sans Bold 120 px, label in Medium 36 px, source chip at the bottom ("Source: Empower, 2025", 24 px, grey #D9D9D9). Fades up over 12 frames, rising 2%.

## Real screen card
Fade up the app screen recording above the person or centred: 90% of frame width, 40 px rounded corners, soft shadow, 12 frames ease-out cubic. Callout chips (purple, white text) point to the part the words mention. Use the real recording, never a mock-up.

## Split screen (IH812-03)
Presenter in the top half, app UI in the bottom half, a 6 px ink divider. The UI half plays the screen recording cropped to fill; captions sit on the divider.

## Progress counter
Top-right chip "1/3", "2/3", "3/3", ticking on each peak. Instrument Sans SemiBold 28 px on ink at 60%.

## Jump cuts
Cut every pause longer than 0.22 s, never inside a word. Alternate normal and tight framing (1.15x) on every cut. No zooms or transitions inside the talking-head stretches.

## Whip pan between beats
In the last 6 frames of the first shot, slide it left by 8% of frame width while blurring up to 50 px (ease-in). Cut. The next shot starts 8% to the right, fully blurred, and settles over 6 frames (ease-out cubic).

## Labels
"Alinea Employee" and "AI Generated Content": white text on ink at 70%, Instrument Sans Medium 30 px, top-left safe area, on by second 2, held at least 3 seconds. Source chips stay while their stat is on screen.

## End card
Purple brand ground, Alinea mark, App Store button, and the end-card text from `disclosures/END-CARDS.md` in Instrument Sans 22 px, held at least 2 seconds.
