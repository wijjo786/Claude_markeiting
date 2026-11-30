# P011-v3 plan: gallery mix in the Campaign 3 style

**Status: Approved 2026-11-27 and produced; see QA-P011-v3.md.** Change from the plan: 1.7 s cuts (23.4 s in total) to keep the voice-over pace.

- **Reference:** `reference/videos/CAMPAIGN 3 — General Venue B2B…mp4`
- **Footage:** 12 real glides captured 2026-11-27 (A101–A112). Each is 1080x1920, 30 fps, rings visible, with no player controls, stills or zooms. All passed the freeze and repeat test.
- **Permission:** cleared by the founder (2026-11-26) and logged as "Written".

## Shot list (~18 s of cuts, then a 3 s end card)

Each cut is **1.5 s (45 frames)**, the cleanest stretch of each glide. That gives 12 cuts, close to the reference's 13.

| # | Time | Tour (serial) | Space | Credit line (bottom-left, changes every cut) |
|---|---|---|---|---|
| 1 | 0.0–1.5 | The Bell Tower, Nashville (#404) | Event hall | Example tour: Infinity Hospitality via Matterport |
| 2 | 1.5–3.0 | KAIDO Miami (#002) | Bar | Example tour: VIRTUALSPACE LAB (PRO2) via Matterport |
| 3 | 3.0–4.5 | Deeside Golf Club (#479) | Clubhouse lounge | Example tour: APS2 via Matterport |
| 4 | 4.5–6.0 | Gym Showcase (#432) | Weights floor | Example tour: Inside Out Property Photography via Matterport |
| 5 | 6.0–7.5 | 1621 Swift Street (#407) | Cantina / event center | Example tour: Cates Auction & Real Estate Co. via Matterport |
| 6 | 7.5–9.0 | Nene's Restaurant & Bar (#412) | Dining room | Example tour: TourCo360 Media & Marketing via Matterport |
| 7 | 9.0–10.5 | Sonnenhof Hotel (#470) | Lobby and dining | Example tour: MJC Visual Marketing via Matterport |
| 8 | 10.5–12.0 | Deutzerhof (#509) | Winery hall | Example tour: rotoshot360 via Matterport |
| 9 | 12.0–13.5 | Skyline Gymnastics Center (#429) | Gym floor | Example tour: Virtual Tour PA LLC via Matterport |
| 10 | 13.5–15.0 | Westview Terrace 4 (#128) | Lounge room | Example tour: Alpine Lodging Sun Valley via Matterport |
| 11 | 15.0–16.5 | Cabañas Kernayel (#329) | Cabin interior | Example tour: Patagon Black via Matterport |
| 12 | 16.5–18.0 | Villa Mahita (#019) | Pool to pavilion | Example tour: JP Moris Pro2 & CGI via Matterport |
| End | 18.0–21.0 | — | White hex card: red glow reveals the real logo, red button "Book your free 3D scan", URL | — |

- **Top banner, 0–7.5 s** (white boxes, black text): "One Immersive 3D Tour." / "Walk It Before You Book It."
- **Captions:** word by word in the lower-middle, a large line and a smaller line, with the accent word in VR2UAL red.
- **Logo:** none on the footage. It appears only on the white end card.

## Voice-over: Kayla, 63 words, about 21 s at the reference pace

> Event halls. Bars. Clubhouses. Gyms. Guests decide where to go before they ever walk in. Photos show a room. A 3D tour lets them stand in it, glide through every space at their own pace, and picture their night, their workout, their stay. They arrive already feeling at home. VR2UAL can turn your space into one, with a real Matterport scan. Book your free 3D scan.

- **Sources** (all CONFIRMED):
  - The real Matterport scan and walkable tour: `context/offer.md`.
  - "Photos show a room / stand in it": the Three Ps objection answer.
  - "At their own pace": how we differ from video.
  - "Arrive already feeling at home": the brand promise.
- **Left out:** no numbers, analytics, guarantees or prices. Nothing says VR2UAL scanned these example venues.
- **Caption groups (accent word in red):** "Event halls. Bars." / "*Clubhouses.* Gyms." / "Guests decide where to go" / "before they ever *walk in.*" / "Photos show a *room.*" / "A 3D tour lets them" / "*stand* in it," / "glide through every space" / "at their own *pace,*" / "and picture their *night,*" / "their workout, their *stay.*" / "They arrive already" / "feeling at *home.*" / "VR2UAL can turn" / "your space into *one,*" / "with a real Matterport *scan.*" / end card: "Book your free 3D scan."
- **Timing:** Kayla is sped up about 1.3× so the voice-over ends with "Book your free 3D scan" on the end card. The first four words roughly land on the matching shots (hall, bar, clubhouse, gym).

## Credit estimate

| Item | Model | Credits |
|---|---|---|
| Voice-over, Kayla, one take | ElevenLabs v4 Turbo | **1.20** |
| Music | **Reuse the P011-v2 upbeat bed (24 s, already paid)** | **0** |
| *(Option) new 24 s upbeat music bed* | *ElevenLabs Music v2.5* | *3.49* |
| Upscale or smoothing | Not needed: the footage is already native 1080x1920, 30 fps | 0 |
| **Total** | | **1.20** (4.69 with new music; about 2.4 at most with a voice-over retry) |

Assembly uses the Python/Pillow + ffmpeg fallback (banner, captions, credit lines, end card), as in P011-v2.

## Output
- **Video:** `outputs/video/P011-v3.mp4`, copied to `posts/queue/P011/`, about 21 s at 9:16.
- **Queue files:** `caption.md` (v3 section first, listing all 12 credit lines with tour links) and `QA-P011-v3.md`.
- **Tracker:** the P011 row, assets, and "Used in" = P011 for all 12 serials.
