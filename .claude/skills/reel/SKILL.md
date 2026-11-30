---
name: reel
description: Make a 9:16 VR2UAL reel (15–30 s) from real venue footage and stills. Use for Reels, Stories, TikTok and Shorts. Quotes Higgsfield credits before any generation.
---

# Reel (9:16, 15–30 s)

Read `CLAUDE.md` first. Its rules win over this file.

## Inputs
- **Post ID** (e.g. P006), pillar, vertical and platform(s).
- **Hook and script:** a hook line for the first 2 seconds, 2–4 short beats, and the CTA.
- **Real source material** from `assets/tour-footage/<venue>/` and `assets/screenshots/<venue>/`.
  - Check the venue's **Permission status** in the tracker (Assets tab) first. Only "Written" or "Verbal, unnamed only" may be used. If it's "Verbal, unnamed only", show nothing that names or locates the venue.
  - Never use `assets/tour-footage/unknown-venue/` (another company's ad) or any clip with a watermark or visible player controls.

## No numbers on screen or in the voice-over
Client feedback (2026-11-20): no specific result numbers in videos, because every venue gets different results and they change over time. That means no percentages, view counts, booking lifts, "24/7" claims or dashboards showing numbers, whether in captions, the voice-over or the footage. Describe outcomes in words.

## Specs
- 1080×1920 (9:16), 30 fps, H.264 MP4, AAC audio.
- **15–30 seconds.** The Playbook sizzle-reel shape is 15 s: hook (0–2 s), dollhouse, 2 room reveals, end card.
- Burned-in captions in Montserrat SemiBold. Keep text inside the middle 80% of the frame so the platform's buttons don't cover it.
- The end card shows the CTA from CLAUDE.md, the URL, and the logo **on a white background only**. There's no dark-background logo yet, so ask before putting the logo over footage.
- Music: only tracks we're licensed to use. If none is available, ask.

## Steps
1. **Plan the shots.** List each shot: its source file, time range or still, duration and on-screen text. Higgsfield makes or assembles every shot; ffmpeg only trims source clips and extracts reference frames.
2. **Real footage:** trim the clip with ffmpeg if needed, then reframe it to 9:16 in Higgsfield (video reframe), or use Marketing Studio for the full sizzle reel.
3. **Camera moves over stills** (Higgsfield connector):
   - Use the image-to-video model under "What's working" in CLAUDE.md (or find one with `models_explore`). The real still is the input. Prompt **camera motion only**, e.g. "slow push-in, the room stays exactly as photographed, no new objects".
   - **Quote first** with the cost estimate tool. Show me the total for every clip. **Over 100 credits, wait for my OK.** Don't generate anything until I say yes.
   - **Test one clip first.** Download it, then compare its first, middle and last frames with the source still. If anything in the room changed (objects, layout, colour, proportions), **reject it**, log it as rejected, and don't use it.
   - Only after the test passes, render the other approved clips.
   - Fallback, only if no model passes the comparison: a Python or ffmpeg pan-and-zoom on the real still. Note it in `caption.md`.
4. **Captions and end card:** made in Higgsfield (Marketing Studio or a layout model). The text must be spelled exactly and the logo must be the real file. If not, use the Python fallback for the overlay.
5. **Export** to `outputs/video/<PostID>.mp4`. Check it's 1080×1920, 15–30 s and 30 fps (inspecting it with `ffmpeg -i` is fine).
6. **QA:** run the 10-point QA checklist from CLAUDE.md. Any AI-generated person must be labeled AI-assisted.
7. **Queue:** copy the file to `posts/queue/<PostID>/` and write `caption.md` with the caption-hashtags skill. Mark it **Needs review**.
8. **Log** the post and each asset (including rejected clips and their credits) in `tracker/creative-tracker.xlsx`. Close the file in Excel before writing to it.

## Credit rule
Quote before every generation. Over 100 credits, wait for my OK. One cheap test first, then only render the winners. Log every credit, including rejected tests.

## Outputs
- `outputs/video/<PostID>.mp4`
- `posts/queue/<PostID>/` (video plus `caption.md`, status "Needs review")
- Tracker rows in Posts and Assets
