---
name: caption-hashtags
description: Write a VR2UAL caption and hashtags for one post, following the platform rules and the claims rules in CLAUDE.md. Writes caption.md into the post's queue folder.
---

# Caption and hashtags

Read `CLAUDE.md` first. Its rules win over this file. No Higgsfield credits are used.

## Inputs
- **Post ID**, platform(s), pillar, vertical, the on-image text, and the media in `posts/queue/<PostID>/`.

## Voice
Confident, warm, plain-spoken. Science-backed without jargon. Short sentences. **One CTA per post**, using the current CTA in CLAUDE.md:
"Book your free 3D scan: vr2ualmedia.com/3dtoursinfo". Switch to "free 3D demo" only once the founder approves it.

## Claims check (every sentence)
- Use only facts marked **CONFIRMED** in CLAUDE.md, `context/offer.md` or `context/interview.md`.
- Nothing marked RECOMMENDED or NEEDS FOUNDER: no prices, no 50% off, no Launch Kit, no heat maps or click rates, no narrated-intro length, no scan time, no radius center.
- No numbers or results, no client names or quotes, no "best" or "only", no guarantees.
- No specific result numbers, even real ones (client feedback, 2026-11-20): no percentages, view or visitor counts, booking lifts or "24/7" claims. Describe outcomes in words.
- Science: the tagline only. Never claim research proves VR2UAL works.
- If a free-scan line appears, include its limits (one space, up to 2,500 sq ft, live 7 days), or at least don't imply the whole venue or a permanent tour is free.
- If the venue's permission is "Verbal, unnamed only", don't name it, locate it, or tag it.

## Platform rules
| Platform | Length | Hashtags | Link |
|---|---|---|---|
| Instagram (feed, carousel, reel) | Hook line, then 2–4 short paragraphs | **3–5** | Captions can't hold clickable links. Write "link in bio" and keep the URL in the text. |
| Instagram Stories | Short text on the image, poll or link sticker | None needed | Link sticker |
| Facebook | 2–4 short paragraphs | **None** | Full URL |
| LinkedIn | 3–5 short paragraphs, business angle | **None** | Full URL |
| TikTok / YouTube Shorts | 1–2 lines | 3–5 on TikTok; none needed on Shorts | Link in bio |

Hashtags must be relevant and general, e.g. #3dtour #virtualtour #matterport #venuemarketing #eventvenue. Never tag "wedding venue" on a space that isn't one.

## Steps
1. Write the hook (the first line must work alone), the body and the CTA.
2. Run the claims check line by line.
3. Add hashtags for each platform.
4. Write `posts/queue/<PostID>/caption.md` with: status **Needs review**, platform and format, pillar, vertical, the images or video used and their source, credits used, the on-image text, the caption for each platform, and any review notes (anything unverified or changed).

## Outputs
- `posts/queue/<PostID>/caption.md`
