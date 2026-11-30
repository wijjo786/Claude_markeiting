# P011-v2 plan: Mona Club Miami, recreated in the style of the Campaign 3 reference

**Status: PLAN, awaiting approval.** P011 v1 stays in the queue until v2 is approved.

- **Reference:** `reference/videos/CAMPAIGN 3 — General Venue B2B (spas_ gyms_ schools_ medical_ mixed).mp4`. It's 21.9 s at 1080x1920, 29.97 fps.
- **Source tour:** https://discover.matterport.com/space/aYK36WNkm8p
- **Credit line:** Tour: Daiesa via Matterport
- **Permission:** Written, confirmed by the user on 2026-11-26.

## What the reference does, and how v2 copies it

| Reference element | P011-v2 |
|---|---|
| Fast cuts early (about 1–1.5 s per shot), then longer shots of 2.5–4 s | The same rhythm: 7 tour shots in about 18 s, then the end card |
| Camera **moving forward** through spaces (real walk-through flights), plus slow turns | New **virtual-time capture** of the tour's own fly-through moves, smooth at 30 fps and tested. Pans are mixed in. |
| Pinned top label for the first 7.5 s: white boxes with black text on two lines | "**One Immersive 3D Tour.**" / "**Walk It Before You Book It.**" in Montserrat, black on white boxes |
| Word-by-word kinetic captions in the lower middle, timed to the voice-over: a large first line, a smaller second line, one accent word in a different style | The same word-by-word build in white Montserrat, with the accent word in **VR2UAL red ExtraBold** instead of the reference's serif script, because the brand font is Montserrat only |
| Energetic male voice-over over an upbeat music bed | The same voice as P011 (preset bd072316) and a new upbeat instrumental bed |
| End card (about 3.5 s): white hexagon background, red light-sweep that reveals the logo, red button that types in | The same build: hexagon background, red glow sweep revealing the **real logo file** (unchanged, only faded and masked in), and a red button reading "**Book your free 3D scan**" with vr2ualmedia.com/3dtoursinfo under it. The reference's "Text or Call Us for a Live Demo" is replaced, because we use one CTA. |

## Shot list (about 22 s)

| Time | Shot (all real, unaltered) | Motion | Captions, built word by word |
|---|---|---|---|
| 0.0–1.4 | Façade at night, "Mona" sign | Forward flight toward the door | **Your 3D tour** |
| 1.4–2.8 | Entrance corridor with light strips | Forward flight inside | works the *room* |
| 2.8–4.2 | Lounge, blue banquettes | Slow turn | while you work the floor. |
| 4.2–7.0 | Bar, marble counter | Pan | It shows off your *space*, |
| 7.0–9.6 | Booths, neon wall | Pan or forward | sparks curiosity, |
| 9.6–13.4 | Lit tables, hanging plants | Forward flight, then turn | lets planners walk the bar, the booths and the lounge, |
| 13.4–18.2 | Lounge wide | Slow forward | before a guest ever sets *foot* inside. |
| 18.2–21.8 | End card | Logo reveal, button | "Book your free 3D scan" plus the URL |

- **Credit strip:** "Example tour: Daiesa via Matterport" sits small at the bottom-left during the footage.
- **Logo:** none on the dark footage. It appears only on the white end card.

**Voice-over** (about 17 s): "Your 3D tour works the room while you work the floor. It shows off your space, sparks curiosity, and lets planners walk the bar, the booths and the lounge, before they ever call. It all happens before a guest ever sets foot inside. Book your free 3D scan."

There are no numbers, no analytics claims and no "every problem solved"-style promise, and nothing says VR2UAL scanned this venue.

## Credit estimate

| Item | Model | Credits |
|---|---|---|
| New voice-over | ElevenLabs v4 Turbo, voice bd072316 | 0.90 |
| New upbeat music, 24 s | ElevenLabs Music v2.5 | 3.49 |
| **Total** | | **4.39** (about 8.8 at most with one retry each) |

- **Footage capture:** free (Playwright on this laptop, about 30–40 minutes).
- **Assembly:** the Python/ffmpeg fallback, because no Higgsfield video model is needed for footage that is already native 9:16.
- **Cheaper option:** reuse P011's lounge music to save 3.49 credits, though it's calmer than the reference.
