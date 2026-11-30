# 04 Current status (as of 2026-12-01)

## Summary

- **12 posts drafted (P001–P011, P012-tour001). All are "Needs review".** None approved, scheduled or published. `posts/approved/` and `posts/published/` are empty, and no Blotato log exists.
- **Finished last:** P012-tour001 (Mona Club Miami walkthrough), delivered 2026-11-27 with its caption and QA. The user hasn't approved it yet.
- **Next free IDs:** post **P013**, asset **A126**.
- **Credits:** post-level total **81.41**; all assets in the tracker total **167.93** (this includes model tests, rejected and failed jobs). See `07_TOOLS_AND_CONNECTORS.md`.

## Posts

| Post ID | Week | Vertical | Pillar | Format | Version to post | Credits | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| P001 | 2026-11-23 | General / all venues | Real tours | Carousel 4:5 (4 slides) | P001-1…4.jpg | 0 | Needs review | Luxury venue, unnamed. Python layout. Permission "Verbal, unnamed only" (QA point 2 = FIX) |
| P002 | 2026-11-23 | General | Real tours | Feed 4:5 | P002.jpg | 0 | Needs review | Same as above |
| P003 | 2026-11-23 | General | The science | Feed 4:5 | P003.jpg | 0 | Needs review | Same as above |
| P004 | 2026-11-23 | General | Real tours | Feed 4:5 | P004.jpg | 0 | Needs review | Pillar changed from the planned "Behind the scan" |
| P005 | 2026-11-23 | General | The offer | Feed 4:5 | P005.jpg | 0 | Needs review | Offer limits on image (see open question on numbers) |
| P006 | 2026-11-30 | Real estate | Real tours | Reel 9:16 | **P006-v2.mp4** (v1 kept) | 53.71 (v1 27 + v2 26.71) | Needs review | Amazing Home. v2: Topaz upscale, **Archie** VO (pre-Kayla), music |
| P007 | 2026-11-30 | Real estate | Behind the scan | Carousel 4:5 (4) | P007-1…4.jpg | 4.5 | Needs review | Amazing Home |
| P008 | 2026-11-30 | Real estate | Real tours | Feed 4:5 | P008.jpg | 2 | Needs review | Amazing Home |
| P009 | 2026-11-30 | General | The science | Carousel 4:5 (5) | P009-1…5.jpg | 5 | Needs review | Amazing Home rooms |
| P010 | 2026-11-30 | Real estate | Guided audio and analytics | Feed 4:5 | P010.jpg | 4 | Needs review | Includes 2 credits for a failed job |
| P011 | 2026-11-30 | General / all venues | Vertical spotlights | Reel 9:16 | **P011-v3.mp4** (v1 `P011.mp4`, v2 `P011-v2.mp4` kept) | 11.00 total (v1 5.41, v2 4.39, v3 1.20) | Needs review | v3 = 12-tour gallery mix, 23.4 s, Kayla, **re-rendered without the on-screen tag 2026-11-27**. v1 and v2 still have the old tag, but aren't the version to post |
| P012-tour001 | 2026-11-30 | Restaurants with private dining | Vertical spotlights | Reel 9:16 | P012-tour001.mp4 | 1.20 | Needs review | Mona Club Miami (#001) single-tour walkthrough, 22.7 s, Kayla, no tag |

Note: `config/schedule.json` still holds draft slots for P006–P010 (2026-11-30 to 2026-12-04, 09:00 Pacific). Those dates have passed or are close; **nothing was scheduled**, because no post was approved. Update the dates when the user approves posts.

## Latest deliverables in detail

### P011-v3 (`posts/queue/P011/`)
- `P011-v3.mp4`: 23.4 s, 1080x1920, 30 fps, −14.5 LUFS, ~66 MB. 12 cuts × 1.7 s + end card.
- Tours in order: #404 The Bell Tower (Nashville), #002 KAIDO Miami, #479 Deeside Golf Club, #432 Gym Showcase, #407 1621 Swift Street, #412 Nene's Restaurant & Bar, #470 Sonnenhof Hotel, #509 Deutzerhof, #429 Skyline Gymnastics Center, #128 Westview Terrace (Sun Valley), #329 Cabañas Kernayel, #019 Villa Mahita.
- Kayla VO at 1.3×; music reused from v2 (A098).
- `caption.md` lists each tour as "[Venue] (tour by [uploader] via Matterport): [link]". `QA-P011-v3.md`: 10/10 PASS.

### P012-tour001 (`posts/queue/P012/`)
- `P012-tour001.mp4`: 22.7 s, 1080x1920, 30 fps, −14.5 LUFS, ~23 MB. 19.5 s of footage (86%) + 3.2 s end card.
- Shots: façade → door and lit corridor → lounge → lounge turn → marble bar → booths → booths and neon wall (pan) → lit tables → bar pan → wide lounge.
- VO (68 words): "Planning a big night out? Your guests start here, at the door. Step inside, past the lights, into the lounge. Walk the bar. Pick the booth. See where the group will sit before anyone calls. Planners explore the room on their own and book with fewer emails. No walk-through during service. Photos show a room. A 3D tour lets them stand in it. Book your free 3D scan."
- Music: lounge deep-house bed from P011 v1 (A093), reused at 0 credits.
- Caption credit: "Mona Club Miami (tour by Daiesa via Matterport): https://discover.matterport.com/space/aYK36WNkm8p". `QA-P012.md`: 10/10 PASS.
- Footage: glides A116–A122 + pans from A096. Builder `outputs/video/_work/P012/build_p012.py`.

## Assets

- **A001–A125** logged (125 rows). By date: 2026-08-11/13 reference ads A001–A004; 2026-11-13 A005; 2026-11-18 A006–A080 (129.02 credits); 2026-11-20 A081–A086 (26.71); 2026-11-26 A087–A095 (5.41); 2026-11-27 A096–A125 (6.79).
- Latest: A113 P011-v3 voice-over (1.20) · A114 P011-v3 end card · A115 P011-v3 finished ad · A116–A122 Mona Club glides · A123 P012 voice-over (1.20) · A124 P012 end card · A125 P012 finished ad.
- Full list: `06_TRACKER_SNAPSHOT.md`.

## Gallery catalog (525 tours)

- **13 tours "Needs review"** (used in a draft), **512 "Not started"**.

| Serial | Venue name (on-screen) | Uploader (Business/creator) | Category | Post ID | Used in |
|---|---|---|---|---|---|
| 001 | Mona Club Miami | Daiesa | restaurant | P012 | **P011, P012** |
| 002 | KAIDO Miami | VIRTUALSPACE LAB (PRO2) | restaurant | P011 | P011 |
| 019 | Villa Mahita | JP Moris Pro2 & CGI | resort | P011 | P011 |
| 128 | Westview Terrace, Sun Valley | Alpine Lodging Sun Valley | resort | P011 | P011 |
| 329 | Cabañas Kernayel | Patagon Black | retreat | P011 | P011 |
| 404 | The Bell Tower, Nashville | Infinity Hospitality | wedding venue | P011 | P011 |
| 407 | 1621 Swift Street, North Kansas City | Cates Auction & Real Estate Co. | wedding venue | P011 | P011 |
| 412 | Nene's Restaurant & Bar | TourCo360 Media & Marketing | restaurant | P011 | P011 |
| 429 | Skyline Gymnastics Center | Virtual Tour PA LLC | gym | P011 | P011 |
| 432 | Gym Showcase | Inside Out Property Photography | gym | P011 | P011 |
| 470 | Sonnenhof Hotel | MJC Visual Marketing | resort | P011 | P011 |
| 479 | Deeside Golf Club | APS2 | wedding venue | P011 | P011 |
| 509 | Deutzerhof | rotoshot360 | wedding venue | P011 | P011 |

- **Rejected tours (don't use for reels):** #133 and #480 (built-in mini floor plan or logo badge on screen), #395 (couple's first names on a wedding sign). The folder `assets/tour-footage/gallery/_rejected/` also holds raw captures of **#446 Holmes Hill Retreat** and **#485 Ocala Golf & Country Club**; their rejection reasons aren't recorded in what I can recall, so check them before reusing.
- The next "make #N" from the top of the list would be **#002** (KAIDO Miami, already in P011) or another serial the user names. Not decided.

## Machine state

- **C: drive nearly full** (~1.6 GB free of 151 GB). D: has ~63 GB free. Build files go to D:.
- Working build folders: `outputs/video/_work/P011-v3/` and `outputs/video/_work/P012/` (frames, mixes, QA stills, builder scripts).
