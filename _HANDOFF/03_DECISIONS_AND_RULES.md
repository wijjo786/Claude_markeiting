# 03 Decisions and rules

Everything here is also in `CLAUDE.md`, the skills, `context/*.md` or memory. **If this file and CLAUDE.md ever disagree, CLAUDE.md wins.** Dates are when the decision was made.

## Approval and process (hard rules)

- **Every draft goes to `posts/queue/` marked "Needs review".** Nothing is scheduled or published until the user replies **"APPROVED [post ID]"** (e.g. "APPROVED P012").
- **Plans before spending:** for gallery reels, show the contact sheet + per-clip checks, shot list, voice-over script and credit estimate, and **wait for approval** before spending credits.
- **Credits:** show the cost before every Higgsfield generation. **Over 100 credits in a batch, wait for the user's OK.** Failed jobs are still charged; count retries in quotes. Log every credit in the tracker.
- **Log every asset and post** in `tracker/creative-tracker.xlsx`. Keep the tracker's dropdowns (data validation) intact when editing it with scripts.
- **Permission:** when the user says permission is cleared, record it once ("Written", note "confirmed by user [date]") and don't re-ask or keep flagging it. (Memory: `permission-confirmations`, after the 2026-11-18 Amazing Home incident.)
  - Amazing Home: VR2UAL scan, confirmed 2026-11-18. Exclude 45–50 s of the source video (a third-party Point3D end card).
  - Luxury venue: **"Verbal, unnamed only"**. Never name or locate it.
  - All 525 Matterport Discover catalog tours: **cleared 2026-11-26**, log as "Written".
  - `assets/tour-footage/unknown-venue/`: another company's ad. **Never use.**
- Work one request at a time unless the user asks for parallel sessions.

## Content rules

- **Real spaces only.** Never generate a fake interior or alter a real room. The real frame or footage is always the reference input.
- **Compare after every generation** (start, middle, end frames for video). Reject any change to furniture, curtains, decor, layout, ceiling height/proportions, windows, views or colours.
- **No invented numbers, results, client names or testimonials.**
- **No specific result numbers in videos or posts, even real ones** (client feedback 2026-11-20). No percentages, view/visitor counts, booking lifts, time-in-tour, "24/7"-style claims or dashboards with numbers. Describe outcomes in words.
- Only **CONFIRMED** facts in live copy. RECOMMENDED and NEEDS FOUNDER items stay out.
- Never imply the whole venue or a permanent tour is free. Be upfront: one space up to 2,500 sq ft, tour live 7 days.
- **No guarantee exists.** Don't imply one.
- ~10 paid clients is **internal only**. No client names, quotes or logos until written permission is on file.
- "Backed by Science. Spatially Intelligent." is a tagline only; never claim research proves VR2UAL works. Say "reducing uncertainty" in plain words, not "Uncertainty Elimination" as a theory name.
- Never imply VR2UAL scanned the gallery-catalog venues or that they're clients.
- AI presenters never pose as customers (Soul ID "Rob" is on hold).

## Voice and copy

- **Tone:** confident, warm, plain-spoken. Science-backed without jargon. Short sentences.
- **One CTA per post, exactly:** **"Book your free 3D scan: vr2ualmedia.com/3dtoursinfo"**. (A "free 3D demo" rename is RECOMMENDED, not approved; don't use it yet.)
- Instagram captions: links aren't clickable, so the link also needs to be in the bio.

## Hashtags and platforms

- **Instagram: 3–5 hashtags.** **Facebook and LinkedIn: none.**
- Formats: feed 4:5 (1080x1350); Reels, Stories, TikTok, Shorts 9:16 (1080x1920); LinkedIn 1:1 or 4:5.
- Blotato is connected to **Instagram only** (as of 2026-11-23).
- Hashtag sets used on the latest reels: P011-v3 `#3DTour #Matterport #EventVenue #VirtualTour #HospitalityMarketing`; P012 `#3DTour #Matterport #PrivateEvents #RestaurantMarketing #VirtualTour`.

## Visual and brand rules

- **Colours:** VR2UAL Red `#ED1A25` (primary), Black `#000000`, White `#FFFFFF`.
- **Font:** Montserrat (`brand/fonts/Montserrat[wght].ttf`, chosen 2026-11-18). ExtraBold for headlines, SemiBold/Medium for body.
- **Logo:** always the real file, never an AI redraw.
  - Default `brand/logo-primary-fullcolor-transparent-1776x777.png`, **light backgrounds only**.
  - `brand/logo-red-mono-white-bg-1776x777.jpg` on white only.
  - **No logo works on dark backgrounds yet. Ask before putting a logo on a dark image or video.** (Reels keep the logo on the white end card only.)
- Photo post layout (P001–P005): white canvas, logo top-left, black headline with a short red rule, real screenshot in the lower half, red footer bar with the URL in white.
- Marketing Studio layout prompt (exact text is in CLAUDE.md "Production lessons"). Headlines, logo and URL are added with Python on the bands only, never on the photo.

## Gallery reel look (approved 2026-11-27, from the Campaign 3 reference)

- **Footage:** 9:16, 1080x1920, **30 fps**. Continuous gliding capture through the real tour, **navigation rings visible**, player UI hidden. No stills, no zooms, no freezes. At least 85% of the reel is tour footage.
- **Top banner** (small white boxes, black text), first ~7.5 s: **"One Immersive 3D Tour." / "Walk It Before You Book It."** The reference's "Every Problem Solved" is an overclaim and **is not used**.
- **Captions:** word by word in the lower-middle, timed to the voice-over. White Montserrat with red accent words, line 1 larger (68/72 px), line 2 smaller, soft shadow.
- **No credit or venue tag on the video** (decided 2026-11-27): no "Example tour: …" line and no venue name on screen.
- **Caption credit format, one line per tour:** **"[Venue name] (tour by [Business/creator] via Matterport): [link]"**. Venue name comes from the catalog's "Venue name (on-screen)" column. Business/creator is the **uploader**, never the venue.
- **End card (about 3 s):** white hexagon background, the real VR2UAL logo revealed by a red glow, a red button **"Book your free 3D scan"**, and **vr2ualmedia.com/3dtoursinfo** below.
- **Audio:** voice-over + music bed, loudness-normalised to about **−14 LUFS** (loudnorm I=−14, TP=−1.5, LRA=11). Encoding: libx264, CRF 17–19, yuv420p, AAC 192k, faststart.
- **"make #N":** one tour, 20–30 s, a new space every 2–4 s, walked in order (entrance → main room → bar…). Output `P[next]-tour[serial]`.
- **"make multiple N":** N random tours (default High fit, never ones already in "Used in" unless "allow repeats"), print the seed, **show the list and wait for OK or "reroll"** before capturing. 1.5–2.5 s per tour, ~18 s + 3 s end card. Output `P[next]-mix`.

## Voice-over (approved 2026-11-27)

- **Voice: Kayla**, Higgsfield preset `5c615d8a-5135-539d-8ab0-497b7ceabbae`, model `elevenlabs_v4_turbo`, default settings.
- Generate the **whole script as one take**, then speed up with ffmpeg **`atempo` ≈1.27** (range 1.25–1.3, pitch kept). Reference sound: `outputs/audio/voice-candidates/22-Kayla-paced.mp3`.
- Script: **60–80 words**, CONFIRMED facts only, matching what's on screen. Cost about 1.2 credits per script.
- **Don't use** Archie (old male default), Romy (too high), Celine (drifted mid-take) unless asked.

## Tools (decided 2026-11-18)

- **Higgsfield via the connector is primary** for all visual work (never the CLI). **Python/Pillow is a fallback only** (say so in caption.md and the tracker). **ffmpeg** is for trimming, frame extraction and assembly.
- Winning models (see CLAUDE.md "What's working"): Kling 4.0 (camera moves over a real still; outputs 16:9), Marketing Studio Image (4:5 layouts), GPT Image 2.6 (text-free backgrounds, 0.5 credits), Bytedance upscale (stills), Topaz upscale (video, P006 v2).
- **Rejected for rooms:** Nano Banana Pro/2, FLUX 3 Image, GPT Image 2.6 reframe, FLUX.2 Pro Outpaint, Higgsfield video reframe, Seedance 2.0.
- For gallery reels, Higgsfield may only upscale or smooth real footage.

## QA checklist (10 points, run on every post; save a QA report in the post folder)

1. The venue on screen is real and unaltered
2. The venue gave written permission to be featured
3. No invented numbers, results, awards or client names
4. No AI-generated person presented as a customer or reviewer
5. Realistic AI video is labeled (note: AI voice-overs → consider Instagram's AI label)
6. Text spelled correctly; the logo is the real file
7. Hook in the first 2 seconds, one CTA, working link
8. Format fits the platform (9:16 Reels/Stories, 4:5 feed)
9. Credits logged in the tracker
10. The permission status in the tracker allows this use

## Other approved items

- First sales page targets wedding and event venues incl. golf clubhouses (R2-12).
- Lead with the online form; phone (310) 526 3755 is secondary (R2-11).
- Golf clubhouses are a sub-segment of wedding/event venues (R2-2).
- Cancellation needs 30 days' notice.
- Positioning line (CONFIRMED): "Our 3D experiences keep customers engaged while our user analytics keep us learning with each click."
