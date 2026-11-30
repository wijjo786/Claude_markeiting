# P011 plan: Mona Club Miami reel (Gallery #001)

**Status: Plan approved 2026-11-26. Produced, see caption.md and QA-P011.md.**

- **Source tour:** https://discover.matterport.com/space/aYK36WNkm8p
- **Credit line:** Tour: Daiesa via Matterport. The tour's opening card says "Presented by Patrich Design & Construction".
- **Venue:** Mona Club Miami, 752–798 Washington Ave, Miami Beach, FL. It's a nightclub/lounge with table service, filed under the vertical "Restaurants with private dining".
- **Permission:** confirmed by the user on 2026-11-26 and logged as "Written".
- **Format:** Instagram Reel, 9:16, 1080x1920, about 27 s.
- **Pillar:** Vertical spotlights.

## Footage (method b, captured 2026-11-26)

All five clips are 1080x1920 at 30 fps, H.264. Each was captured frame by frame, the player controls are hidden, and the room is unaltered. They're in `assets/tour-footage/mona-club-miami/` and logged as assets A087–A091.

## Shot list

| Time | Clip | On-screen text (Montserrat) | Voice-over |
|---|---|---|---|
| 0.0–4.0 | s1-facade-pan (lit "Mona" sign) | **Never been inside?** | "Your next big booking is coming from someone who has never been inside." |
| 4.0–9.0 | s3-lounge-pan (blue banquettes) | Photos show a room. | "Photos show a room. A 3D tour lets them stand in it." |
| 9.0–13.0 | s4-bar-pan (marble bar) | Walk the bar… | "They walk the bar, the booths and the lounge, right on their phone." |
| 13.0–18.0 | s5-booths-pan (neon wall, plants) | …pick the booth. | "Planners picture their group in the room, and book with fewer emails." |
| 18.0–23.0 | s6-tables-pan (lit tables) | Book with fewer emails. | (music) |
| 23.0–27.0 | White end card: real primary logo + red CTA bar | Book your free 3D scan: vr2ualmedia.com/3dtoursinfo | "Book your free 3D scan. The link is in the caption." |

- **Credit strip:** "Example tour: Daiesa via Matterport" stays on screen during the footage.
- **Logo:** no logo goes on the dark footage, because a dark-background logo is still TBD. The logo appears only on the white end card.
- **Wording:** no numbers or results, no client claims, and no claim that VR2UAL scanned this venue.

## Higgsfield credit estimate

| Item | Model | Credits |
|---|---|---|
| Voice-over, about 22 s | ElevenLabs v4 Turbo, preset voice bd072316 | 1.05 |
| Music bed, 30 s, instrumental lounge house | ElevenLabs Music v2.5 | 4.36 |
| **Total** | | **5.41** (up to about 10.8 if each item needs one retry) |

Balance: 1,104.27 credits.

- **No video generation is needed.** The footage is already native 9:16 at 1080x1920, 30 fps. Running it through a video model would only risk changing the room.
- **Assembly uses the Python/ffmpeg fallback,** the same as P006-v2: captions, credit strip, end card, real logo and audio mix. This will be noted in caption.md and the tracker.

## Caption draft (Instagram)

> Your next private booking is coming from someone who's never been inside. 🍸
> Photos show a room. A 3D tour lets planners stand in it, walk the bar, pick the booth, and book with fewer emails.
>
> Book your free 3D scan: vr2ualmedia.com/3dtoursinfo
>
> Tour: Daiesa via Matterport, https://discover.matterport.com/space/aYK36WNkm8p
>
> #3DTour #Matterport #PrivateEvents #RestaurantMarketing #VirtualTour
