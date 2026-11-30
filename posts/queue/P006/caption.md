# P006: Needs review (two versions; v2 is recommended)

| Version | File | Summary |
|---|---|---|
| **v2 (recommended)** | `P006-v2.mp4` | 28.5 s, full-screen 9:16, real footage, voice-over, music, word-by-word captions, end card |
| v1 (kept) | `P006-v1.mp4` | 18 s, Kling clips in a white layout, no audio |

---

## v2

- **Platform / format:** Instagram Reel (also Facebook Reels, TikTok, Shorts), 9:16, 1080×1920, 30 fps, 28.5 s, voice-over plus music (loudness normalised to −14 LUFS)
- **Pillar:** Real tours
- **Vertical:** Real estate (Amazing Home, VR2UAL scan)
- **Style guide:** `reference/style-breakdown.md`, from the 4 ads in `reference/videos/`
- **How it was made:**
  - **Footage:** real Amazing Home tour footage only. The source is 1280×720, so vertical crops (404×720) were cut with ffmpeg (founder-approved "crop + upscale") and upscaled to 1080×1920 with **Higgsfield Topaz video upscale**. Each upscaled clip was compared with its crop; rooms unchanged. The third-party end card (45–50 s) and the player icons are excluded.
  - **Voice-over:** Higgsfield ElevenLabs v4 Turbo, preset voice **Archie** (`bd072316…`). Script below; CONFIRMED facts only, no numbers.
  - **Music:** Higgsfield ElevenLabs Music v2.5, 30 s instrumental, generated for this reel.
  - **Fallback (Python/ffmpeg):** editing and graphics: cuts, whip and zoom transitions, captions, room labels, tap rings, the "flat photo" card, the dollhouse and floor-plan flash, the phone mockup, and the end card with the real logo file. Footage frames are only scaled, shifted or motion-blurred during transitions; the rooms are never changed.
- **Credits used:** 26.71 = Topaz upscale 3 (test) + 18 (6 clips) + voice-over 1.35 + music 4.36

### Structure (matches the reference ads)
| Time | Beat | Visual |
|---|---|---|
| 0–2.4 s | Hook | Living room, full screen. On screen: "Walk through this home before you ever visit." |
| 2.4–6.3 s | Problem | Kitchen shown as a flat printed photo; it zooms into the real moving kitchen ("They can't let you stand in it.") |
| 6.3–7.9 s | Whole layout | Real 3D dollhouse ("The whole home"), then the real floor plan ("Every floor, mapped") |
| 7.9–21.3 s | Walk through the real tour | Entry, Kitchen, Dining, Living Room, Bedroom, Stairs, Den. A cut every 1.4–2.6 s, a pop-in room label, whip transitions, and a tap ring before each move |
| 21.3–24.5 s | Payoff | Phone mockup playing the real tour (living room, then kitchen), then "Tap to walk this home yourself" with tap rings |
| 24.5–28.5 s | CTA | White end card, real VR2UAL logo with a red glow, red button "Book your free 3D scan", URL |

### Voice-over (Archie, 26.5 s)
"Walk through this home before you ever visit. Photos show a room. They can't let you stand in it. So step inside. Start at the entry, then into the kitchen, with its island at the center. Pass the dining table under the chandelier, and settle into the living room. Rest in the bedroom, then take the stairs down to the den by the fireplace. Every room, exactly as it is, at your own pace. Book your free 3D scan."

### Caption
Walk through this home before you ever visit. 🏡

Entry, kitchen, dining, living room, bedroom, and down to the den. Every room is real, captured exactly as it is, and you move through it at your own pace. That's what a 3D tour gives the people deciding on your space.

Book your free 3D scan: vr2ualmedia.com/3dtoursinfo (link in bio)

#3dtour #virtualtour #matterport #realestatemarketing #venuemarketing

### Review notes
- **Tap rings** are animated hints placed on the floor area where the camera moves next. They're approximate, not tracked to each Matterport navigation circle.
- The room label says **"Bedroom"**, not "Primary Suite", because the frames don't show which bedroom is the primary one. Tell me if it is and I'll change the label and voice-over.
- **Softness:** the footage is upscaled from a 404×720 crop, so it's softer than the reference ads. A native 1080×1920 screen recording would be sharper.
- **No numbers, no analytics** (`assets/analytics/` is empty), **no stock clips, no AI people.**

---

## v1 (kept for comparison)

- 18 s, 9:16. Kling 4.0 camera push-ins (3 s, 720p) from real frames, placed unchanged in a white brand layout. No audio. Credits: 27.
- On-screen text: "Walk through this home before you ever visit." with room labels and the end card.
- Caption: same as the v1 draft, "Walk through this home before you ever visit. Entry, kitchen, living room, bedroom, basement…", followed by the CTA and #3dtour #virtualtour #matterport #realestatemarketing #venuemarketing
