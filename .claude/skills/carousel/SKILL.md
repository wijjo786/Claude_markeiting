---
name: carousel
description: Make a 4:5 VR2UAL carousel for Instagram or LinkedIn in Higgsfield, using real screenshots as references and text-free brand backgrounds. Python is the fallback only. Quotes credits first.
---

# Carousel (4:5)

Read `CLAUDE.md` first. Its rules win over this file.

## Inputs
- **Post ID**, pillar, vertical, platform(s) and topic.
- **Real screenshots** from `assets/screenshots/<venue>/`, with the venue's **Permission status** in the tracker set to "Written" or "Verbal, unnamed only".
- Only CONFIRMED facts. Nothing marked RECOMMENDED or NEEDS FOUNDER goes on a slide.

## Specs
- 1080×1350 (4:5) JPG, quality 95.
- **3–10 slides.** The science carousel is 7: a hook, 5 ideas, a CTA.
- Slide 1 is the hook. The last slide is the CTA (CTA from CLAUDE.md, the URL, and the free-scan limits: one space, up to 2,500 sq ft, live 7 days).
- Layout: white canvas, the primary logo top-left, a Montserrat ExtraBold headline in black, a short red rule, body text in Montserrat Medium, a real screenshot filling the lower area, a red footer bar with the URL in white, and a page number top-right.
- Brand colours only: `#ED1A25`, `#000000`, `#FFFFFF`.
- Warn me if a source screenshot is narrower than 960 px. Never upscale more than about 1.5×.

## Steps
1. **Write the copy** for each slide: one idea per slide, short sentences, a single CTA on the last slide.
2. **Choose screenshots.** Prefer rooms that read as a venue. Avoid bedrooms, bathrooms with personal items, and laundry rooms.
3. **Make the slides in Higgsfield** (connector), using the models listed under "What's working" in CLAUDE.md:
   - Room slides: the real screenshot is the reference input, reframed or enhanced to 4:5.
   - Text-only slides: text-free brand backgrounds (abstract, brand colours, no rooms, no people).
   - **Quote first** with the cost estimate tool. **Over 100 credits, wait for my OK.** One test slide first, then the rest.
   - **Compare** every room slide with its source screenshot. Reject it if anything in the room changed (furniture, curtains, layout, ceiling height, colours).
4. **Text and logo:** the headline text must be spelled exactly, and the logo must be the real file. If Higgsfield can't do that, add the text and logo with the **Python fallback** and note it in `caption.md`.
5. **Export** to `outputs/carousels/<PostID>-<n>.jpg`. Check every slide is 1080×1350.
6. **QA:** run the 10-point QA checklist from CLAUDE.md, and proofread every slide.
7. **Queue:** copy the slides to `posts/queue/<PostID>/` and write `caption.md` with the caption-hashtags skill. Mark it **Needs review**.
8. **Log** the post and assets in `tracker/creative-tracker.xlsx` (with the file closed in Excel).

## Credit rule
Quote before every generation. Over 100 credits, wait for my OK. One cheap test first, then only render the winners. Log every credit, including rejected outputs.

## Outputs
- `outputs/carousels/<PostID>-1.jpg` … `-<n>.jpg`
- `posts/queue/<PostID>/` (slides plus `caption.md`, status "Needs review")
- Tracker rows in Posts and Assets
