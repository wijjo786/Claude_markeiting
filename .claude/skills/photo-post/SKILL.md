---
name: photo-post
description: Make a single 4:5 VR2UAL feed post in Higgsfield, using one real screenshot as the reference (reframe, enhance, Marketing Studio layout). Python is the fallback only. Quotes credits first.
---

# Photo post (4:5)

Read `CLAUDE.md` first. Its rules win over this file.

## Inputs
- **Post ID**, pillar, vertical and platform(s).
- **One real screenshot** (or a small grid) from `assets/screenshots/<venue>/`, with the venue's **Permission status** set to "Written" or "Verbal, unnamed only".
- A headline (the hook), an optional subline, and only CONFIRMED facts.

## Specs
- 1080×1350 (4:5) JPG, quality 95. LinkedIn may also use 1080×1080 (1:1).
- Source image at least 960 px wide; at least 1920 px preferred. Warn me if it's smaller, and never upscale more than about 1.5×.
- Layout: the same template as the carousel (white canvas, logo top-left, Montserrat ExtraBold headline, red rule, real screenshot, red URL footer).
- Never put text on the photo itself, and never put the logo on a dark area.

## Steps
1. **Pick the image.** Choose the room that best supports the headline and reads as a venue.
2. **Make it in Higgsfield** (connector), with the real screenshot as the reference input. Use the models under "What's working" in CLAUDE.md: upscale or enhance, reframe to 4:5, or a Marketing Studio ad layout.
   - **Quote first** with the cost estimate tool. **Over 100 credits, wait for my OK.**
   - Test once. Compare the output with the source screenshot. **Reject it if the room changed** (furniture, curtains, layout, ceiling height, colours).
3. **Text and logo:** the text must be spelled exactly, and the logo must be the real file. If Higgsfield can't do that, or no model passes the comparison, use the **Python fallback** (crop, scale and layout only) and note it in `caption.md` and the tracker.
4. **Export** to `outputs/images/<PostID>.jpg`. Check it's 1080×1350.
5. **QA:** run the 10-point QA checklist from CLAUDE.md.
6. **Queue:** copy it to `posts/queue/<PostID>/` and write `caption.md` with the caption-hashtags skill. Mark it **Needs review**.
7. **Log** the post and asset in `tracker/creative-tracker.xlsx` (with the file closed in Excel).

## Credit rule
Quote before every generation. Over 100 credits, wait for my OK. One cheap test first, then only render the winners. Log every credit, including rejected outputs.

## Outputs
- `outputs/images/<PostID>.jpg`
- `posts/queue/<PostID>/` (image plus `caption.md`, status "Needs review")
- Tracker rows in Posts and Assets
