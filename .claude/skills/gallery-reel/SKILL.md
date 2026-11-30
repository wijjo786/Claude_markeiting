---
name: gallery-reel
description: Make 9:16 VR2UAL reels from the Matterport gallery catalog. Use for "make #[number]" (one tour, e.g. "make #12", or a list "make #12, #15, #20") and "make multiple [N]" (a random seeded mix, e.g. "make multiple 8 gyms seed 4821"). Captures real gliding tour footage, shows the contact sheet, script and credit quote, and waits for approval before spending.
---

# Gallery reel ("make #N" / "make multiple N")

Read `CLAUDE.md` first, especially "Gallery reel commands". Its rules win over this file.

## Sources
- **Catalog:** `catalog/matterport-discover.csv` and the tracker sheet "Gallery catalog". Use these columns: Serial, Title, **Venue name (on-screen)**, Tour URL (the model id is the last part), Category, Business/creator (the uploader, for the caption only), Fit, Credit line, Post ID, Status, **Used in**.
- **Permission:** cleared by the founder for all catalog tours. Log the footage as "Written", with the note "confirmed by user 2026-11-26". Don't ask again.
- **Style reference:** `reference/videos/CAMPAIGN 3 — General Venue B2B…mp4`. P011-v2 (`posts/queue/P011/`) is the house build of this look.

## Look (both commands)

| Element | Spec |
|---|---|
| Footage | 1080x1920, 30 fps. Continuous gliding capture through the real tour, with the navigation rings visible. No stills, no zooms on images, no freezes. |
| Top banner | White boxes with black Montserrat SemiBold: "One Immersive 3D Tour." / "Walk It Before You Book It." Shown for the first ~7.5 s. |
| Captions | Word by word in the lower-middle (y ≈ 1290 and 1385): a large white line plus a smaller line, with one accent word per group in VR2UAL red ExtraBold, timed to the voice-over. |
| Credit line | **None on the video** (founder decision 2026-11-27): no "Example tour" tag and no venue name on screen. Credits go only in the caption. |
| Voice-over | Kayla (`5c615d8a-5135-539d-8ab0-497b7ceabbae`, `elevenlabs_v4_turbo`), one take, then ffmpeg `atempo` ≈1.27. 60–80 words, CONFIRMED facts only, matching what's on screen. One CTA: "Book your free 3D scan". |
| Music | Upbeat instrumental (`elevenlabs_music_v2_5`, `force_instrumental`), mixed under the voice-over, final mix at −14 LUFS. |
| End card (~3 s) | White hex background, a red glow sweep revealing the **real** `brand/logo-primary-fullcolor-transparent-1776x777.png` (mask and fade only), a red button that types out "Book your free 3D scan", and vr2ualmedia.com/3dtoursinfo below it. |
| Higgsfield video | Only to upscale or smooth real footage. Compare start, middle and end frames, and reject any change to the room. |

## Copy rules
- No numbers, results, analytics claims ("tells you who's exploring"), guarantees or "every problem solved".
- Never imply VR2UAL scanned these venues, or that they're clients. They're "Example tours".
- No logo on dark footage. The logo goes only on the white end card.

## Steps

### 1. Pick the tours
- **"make #N":** read row N. A list of numbers makes one reel per number, each with its own post ID.
- **"make multiple N":**
  - Use `random.Random(seed)`. Print the seed; pick one with `random.randrange(10000)` if none was given.
  - Filter: High fit by default, or the category, fit or exclusions given.
  - Skip any tour with "Used in" filled, unless told "allow repeats".
  - Spread the picks across categories.
  - Show a table (serial, title, category, business) and **wait for OK or "reroll"**.

### 2. Capture (free, no credits)

Use `tools/gallery-reel/vtcap.py` (`python tools/gallery-reel/vtcap.py - OUT_DIR shots.json`). Each shot in the JSON carries its own `"model"` id.

**How it works:**
- Playwright with Edge (`channel="msedge"`), headless, with the GPU enabled, at a 1080x1920 viewport.
- Documented embed params hide the player UI, and CSS hides the logo, toolbars and cursor.
- The page clock is stepped 1/30 s per frame (virtual time), so the tour's own fly-through moves come out perfectly smooth even on this laptop. Real-time capture only reaches about 7 fps here.
- Don't intercept network requests or extract models, tiles or textures.

**How to move:**
- `"steps": [["fwd", 45]]` records one move to the next viewpoint (about 1.5 s), passing through a ring.
- `["pan", dx, frames]` makes a slow turn.
- `"pre_keys": ["ArrowUp", ...]` moves forward before recording begins.
- `"goto": ["fp", x, y]` double-clicks the floor plan at (x, y) in 1080x1920 coordinates.

**Targets:**
- **Mix:** each tour gets one 1.5–2.5 s glide (`fwd` 45–60 frames, optionally followed by a short pan). Try `pre_keys` of 1–3 forward moves to get inside the main room.
- **Single tour:** 20–30 s of shots through its spaces, in order, with a new space every 2–4 s.

**Check:**
- Run `python tools/gallery-reel/check_clips.py CLIPS_DIR`. It reports resolution, fps, duration, a motion check (frozen frames and repeats) and makes a contact sheet.
- Also look at the contact sheet. Reject any clip that's outside the building when an inside shot was wanted, that shows player controls or a loading screen, or that's black or blurry.
- Re-record any failure with different `pre_keys`. After two failed tries, name the tour as needing a manual recording.

**Save:**
- Clips go to `assets/tour-footage/gallery/<serial>-<slug>/`.
- Log each one in Assets: "Tour footage", "Real footage", permission "Written", with the source URL and the caption credit line.

### 3. Show before spending
Show all of these, then **wait for approval**:
- the contact sheet and the per-clip table;
- the shot list, with times and the caption groups (plus the caption credit lines);
- the voice-over script (60–80 words);
- the credit estimate: `estimate_audio_cost` for the voice-over and the music, plus any upscale.

### 4. Produce
- Generate the voice-over and music. Find phrase timings with ffmpeg `silencedetect`, then spread word times across each phrase by word length.
- Build the frames with the Python/Pillow fallback (the P011-v2 builder pattern: real frames unchanged, plus the banner, captions and end card; no credit tag). Encode with libx264 at CRF 17, 30 fps, AAC 192k.
- Output: `outputs/video/P[id]-tour[N].mp4` or `P[id]-mix.mp4`, with a copy in `posts/queue/P[id]/`.

### 5. QA, queue and log
- Run the 10-point QA checklist and save it as `QA-P[id].md`.
- Write `caption.md`: the caption, the CTA, and for every tour a line reading "[Venue name] (tour by [Business/creator] via Matterport): [link]", plus 3–5 hashtags.
- Mark the post "Needs review".
- Update the tracker:
  - Posts row: post ID, serial numbers, credits, "Needs review".
  - Assets rows.
  - In "Gallery catalog", set the post ID in "Used in" and set Status.
- **Never schedule or publish.** That needs "APPROVED [post ID]".
