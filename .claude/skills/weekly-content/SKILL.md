---
name: weekly-content
description: Plan, quote credits, generate, QA and queue next week's VR2UAL social posts for approval. Never schedules or publishes.
---

# Weekly content

Read `CLAUDE.md` first. Its rules win over this file. This skill **never schedules or publishes**. It stops once everything is in `posts/queue/`.

## Inputs
- `CLAUDE.md`, `context/` (offer, three-ps, interview), `docs/playbook-overrides.md`.
- The last 4 weeks of `tracker/creative-tracker.xlsx` (Posts and Summary), including any "What's working" rules in CLAUDE.md.
- Real assets in `assets/`, with their **Permission status** from the tracker (Assets tab).

## Specs
- **5 posts per week**, spread across the six pillars in CLAUDE.md and weighted toward last month's best performers by leads (not likes).
- Default week (from the Playbook):

| Day | Platform | Format | Pillar | Skill |
|---|---|---|---|---|
| Mon | Instagram, Facebook | Reel 9:16, 15–30 s | Real tours | reel |
| Tue | LinkedIn, Instagram | Carousel 4:5 | The science | carousel |
| Wed | Instagram Stories | Poll plus tour link, 9:16 | The offer | photo-post (9:16 variant) |
| Thu | Instagram, Facebook | Reel 9:16 (founder talking head **on hold**; use a Vertical spotlight reel) | Vertical spotlights | reel |
| Fri | Instagram, Facebook, LinkedIn | Static 4:5 | Behind the scan, or Guided audio and analytics | photo-post |

## Steps
1. **Read** the inputs. List the usable venues (permission "Written" or "Verbal, unnamed only") and their best assets. If there's nothing usable for a format, say so and swap in another format; never invent footage.
2. **Plan** 5 posts: Post ID (next free number), day, platform, format, pillar, vertical, hook, assets and skill. Use only CONFIRMED facts.
3. **Quote credits for the whole batch.** Use the Higgsfield cost estimate tool for every planned generation. Show a table of each post, item, model and credits, with the total. Higgsfield is the primary tool; mark any item planned for the Python fallback, and say why.
   - **Stop and wait for my OK** before any generation. Over 100 credits for the batch, say so clearly. Over 200 credits, cut the plan before asking.
4. **Generate** after my OK, using the reel, carousel and photo-post skills. One cheap test first, then only render the winners. Compare every Higgsfield output that shows a room with its source, and reject any change.
5. **Captions:** run the caption-hashtags skill for each post.
6. **QA:** run the 10-point checklist from CLAUDE.md on every post. Fix what fails. If it can't be fixed (e.g. no written permission yet), mark it FIX with a reason. Save the report as `posts/queue/QA-<date>.md`.
7. **Queue** each post as `posts/queue/<PostID>/` (media plus `caption.md`), status **Needs review**.
8. **Log** every post and asset, with credits and permission status, in `tracker/creative-tracker.xlsx`. Close the file in Excel first. Check the dropdowns still exist after saving.
9. **End** with a numbered summary table (Post ID, day, platform, format, pillar, hook, credits, QA result) and **stop**. Approval happens when I reply "APPROVED …"; scheduling is a separate step.

## Credit rule
Quote the whole batch before generating anything. Over 100 credits, wait for my OK (and never start any generation without an OK). One cheap test first, then only the winners. Log every credit, including rejected tests.

## Outputs
- `posts/queue/<PostID>/` folders (status "Needs review")
- `posts/queue/QA-<date>.md`
- Media in `outputs/images`, `outputs/carousels` and `outputs/video`
- Tracker rows in Posts and Assets
