# AI talking head: what works (Dec 17, 2026)

Decisions from the first likeness tests for TH-A1 (Quinn) and TH-A2 (Greg).

## Pipeline that works
1. **New setup still**, not a frame from an old ad. Generate a 9:16 still of the person in a fresh setting with Runway `generate_image` (nano-banana-pro, 2K), using a clean face crop from Focal footage as the tagged reference. Frame from the knees up (Quinn) or waist up (Greg), hands relaxed and still, small black clip-on mic in hand, mouth fully visible, no logos.
2. **Voice:** ElevenLabs, model eleven_v4. Quinn = workspace voice "Quinn VO" (`JoRm7DO4qjHC3o1lDLfo`, his clone). Greg = "Greg VO (AI)" (`KZrYjvrP6GKYQlBQflFt`), an original designed voice (slightly deep, warm, mid-40s American); it is not a clone of anyone.
3. **Lip-sync:** Runway `generate_video`, model seedance-2.5, 720p, ratio 9:16, the still as `referenceImages[0]` (not `startFrame`; start frames can't be combined with audio) and the voice clip as `referenceAudio`. Prompt: locked-off camera, lips in sync with audio 1, hands relaxed.
4. **Edit pass** in HyperFrames: replace the clip's generated audio with the original ElevenLabs file if the sync allows; upscale 720p to 1080 wide.

## Expression (user note, Dec 17)
- Presenters should not smile through the lines. Match the face to the content: stats and the problem beats are calm, serious and thoughtful; only the product beat and CTA can warm up slightly.
- Stills: neutral, lips closed, no smile. Lip-sync prompts: "serious, thoughtful expression that matches the words; no smiling".

## What didn't work
- Runway `generate_talking_video`: always crops to a 1088×704 landscape close-up; too tight, and hands blur on fast gestures.
- Frames from IH858-05: Quinn's hands sit in front of his mouth in the calm frames.
- IH788-01 cap shot: SF Giants logo (third-party mark).
- IH812-03: layout reference only; it contains the retired "their team approves the changes" line and $ portfolio charts.

## Current assets (Runway task ids)
- Quinn living-room still: `e1fd25b6-a36c-4288-b0c9-f1c347677a57`
- Quinn lip-sync test (Confusion opener A): `166bc63e-f9f8-4bed-a375-4e847e502e92`
- Greg kitchen still (Started after 40): `ecf8ecb8-996b-40b8-8714-47067f6d7993` (the other variant shows an Apple logo on the laptop; don't use it)

- Greg lip-sync test (Started after 40 opener A): `1d3d99fc-2b13-4758-8fe8-320162fb15f2`
