# P012-tour001 plan: Mona Club Miami walkthrough ("make #1")

**Status: Approved and produced 2026-11-27; see QA-P012.md.** Cuts were retimed to the voice-over (22.7 s).

- **Tour:** catalog #001, Mona Club Miami (nightclub and lounge, Miami Beach). https://discover.matterport.com/space/aYK36WNkm8p
- **Permission:** cleared by the founder (2026-11-26) and logged as "Written".
- **On-screen credit:** none. The caption credits "Mona Club Miami (tour by Daiesa via Matterport)".
- **Format:** Instagram Reel 9:16, 1080x1920, 30 fps, about 25.8 s (22.8 s of tour footage, 88%, plus a 3 s end card).

## Footage (all real, 1080x1920, 30 fps, rings visible, no controls, no stills or zooms)

- **Glides:** 7 captured today (A116–A122).
- **Pans:** 3 smooth pans of the same rooms from the walkthrough captured 2026-11-27 (A096).
- **Rejected:** the VIP spot (didn't move). The bar, booths and wide-lounge glides are cut before they reach the stone wall.

## Shot list (a new space every 1.5–3 s, in walk order)

| # | Time | Shot | Voice-over beat |
|---|---|---|---|
| 1 | 0.0–1.9 | Façade glide toward the lit "Mona" door | "Planning a big night out? Your guests start here, at the door." |
| 2 | 1.9–5.1 | Through the door, down the lit corridor | "Step inside, past the lights," |
| 3 | 5.1–6.9 | Glide into the lounge | "into the lounge." |
| 4 | 6.9–8.4 | Lounge turn (pan) | |
| 5 | 8.4–10.4 | Glide to the marble bar | "Walk the bar." |
| 6 | 10.4–13.3 | Bar pan, lit back bar | |
| 7 | 13.3–14.8 | Glide past the booths | "Pick the booth." |
| 8 | 14.8–17.5 | Booths and neon wall (pan) | "See where the group will sit before anyone calls." |
| 9 | 17.5–20.7 | Glide along the lit tables | "Planners explore the room on their own and book with fewer emails. No walk-through during service." |
| 10 | 20.7–22.7 | Wide lounge glide | "Photos show a room. A 3D tour lets them stand in it." |
| End | 22.7–25.7 | White hex card: red glow reveals the real logo, red button "Book your free 3D scan", URL | "Book your free 3D scan." |

- **Top banner, 0–7.5 s:** "One Immersive 3D Tour." / "Walk It Before You Book It."
- **Captions:** word by word in the lower-middle, accent words in red: door, lounge, bar, booth, sit, fewer emails, service, room, stand.
- **No venue name or credit tag on screen.**

## Voice-over: Kayla, 68 words, one take at about 1.27×

> Planning a big night out? Your guests start here, at the door. Step inside, past the lights, into the lounge. Walk the bar. Pick the booth. See where the group will sit before anyone calls. Planners explore the room on their own and book with fewer emails. No walk-through during service. Photos show a room. A 3D tour lets them stand in it. Book your free 3D scan.

- **Sources** (all CONFIRMED): the "Restaurants with private dining" Three Ps (planners explore on their own, fewer emails, no walk-through during service), the objection answer "Photos show a room / stand in it", and the standard CTA.
- **Left out:** no numbers, prices, analytics or guarantees, and no claim that VR2UAL scanned this venue.

## Credit estimate

| Item | Model | Credits |
|---|---|---|
| Voice-over, Kayla | ElevenLabs v4 Turbo | **1.20** |
| Music | Reuse the P011 v1 lounge deep-house bed (30 s, already paid), which suits a nightclub | **0** |
| Upscale or smoothing | Not needed (native 1080x1920, 30 fps) | 0 |
| **Total** | | **1.20** (about 2.4 at most with one retry) |

Assembly uses the Python/Pillow + ffmpeg fallback, as in P011-v3.

**Output:** `outputs/video/P012-tour001.mp4`, queued in `posts/queue/P012/` as "Needs review". Tracker: P012 row, assets, and "Used in" = P012 for #001.
