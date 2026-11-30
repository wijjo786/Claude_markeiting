# 08 Open items and next steps

## Waiting on the user's review

| Item | What's needed |
|---|---|
| **P012-tour001** (Mona Club Miami) | Review `posts/queue/P012/P012-tour001.mp4` and reply "APPROVED P012" or ask for changes. The last question in the chat; unanswered. |
| **P011-v3** (12-tour mix, tag removed) | Review and approve or change. Re-rendered without the tag after the user's last feedback; the user hasn't seen the tag-free render confirmed. |
| P001–P010 | All still "Needs review" since 2026-11-18/20. No decision recorded. |
| P006 v2 voice | Uses **Archie**, from before Kayla was chosen. Ask whether to re-voice it with Kayla (~1.35 credits). |
| AI label | Every reel with an AI voice-over: decide whether to apply Instagram's AI-content label. |

## Founder decisions still open (from `context/interview.md`)

- **R2-3:** approve the "free 3D demo" name and CTA "Book your free 3D demo: vr2ualmedia.com/3dtoursinfo" (until then the current CTA stays).
- **R2-4:** activation and Experience+ prices.
- **R2-5:** attorney review of the law-firm and school privacy drafts.
- **R2-6:** written client permissions (names, logos, quotes, footage). Draft an email for the founder; log replies in `context/permissions.md` (not created yet).
- **R2-7:** approve or reject each "Backed by Science" source link.
- **R2-8:** the guided voice/sound experience (what it is, who records it, whether it's included).
- **R2-9:** the center point of the 30-mile radius.
- **R2-10:** whether analytics is included in activation.
- **R2-13 to R2-15:** founder name/role/backstory, time on site for a scan, minimum contract length.
- **Client feedback follow-up:** does the no-numbers rule also cover the offer limits (2,500 sq ft, 7 days, ~7 business days)? These appear on P005, the P006 end card and the P007/P009 CTA slides.
- **Dark-background logo:** none exists; needed before any logo on dark footage.

## Known issues

- **C: drive is almost full** (~1.6 GB free). It corrupted frames once. Keep large work on D:; the user should free space on C:.
- **discover.matterport.com bot check** blocks the browser, so venue names/locations for new catalog tours must come from the tour titles in the catalog (or the user).
- The catalog's **"Credit line"** column holds the old uploader-based text, e.g. "Tour: Cates Auction & Real Estate Co. via Matterport" for #407. It's no longer used on screen; use "Venue name (on-screen)" + "Business/creator" for caption credits. Consider clearing or rewriting that column.
- "Venue name (on-screen)" is filled only for the 13 tours used. Fill it from the tour title before using any new tour.
- P011 v1 and v2 still carry the old on-screen tag. They're kept for comparison only; don't post them.
- `config/schedule.json` has P006–P010 slots dated 2026-11-30 to 2026-12-04, which have passed or are about to. Update before any scheduling.
- Gallery captures sometimes fail the motion check (frozen glides) if the machine is busy. Re-record failed shots alone.
- Rejection reasons for #446 and #485 (in `_rejected/`) aren't recorded.
- Playbook items not set up: Soul ID "Rob" (no founder photos), scheduled Monday `weekly-content` task and Friday report task, UTM links, `campaigns/free-scan-weddings/`, Facebook/LinkedIn/TikTok in Blotato, saved copy of the 3dtoursinfo page, analytics sample report.

## Prioritized next steps

1. **Get the user's verdict on P012-tour001 and P011-v3.** On "APPROVED P0xx": move the post folder to `posts/approved/`, set the date in `config/schedule.json`, run `python schedule_posts.py --dry-run`, show the result, then run it for real only after the user confirms. Update the tracker status.
2. **Review the backlog P001–P010** with the user: approve, revise (e.g. re-voice P006 with Kayla) or drop.
3. **Continue gallery reels** when asked: "make #N" for the next venue (the user picks the serial; #001 is done) or "make multiple N". Follow `.claude/skills/gallery-reel/SKILL.md`: capture → checks → plan with script and credits → wait for approval → build → QA → queue → tracker.
4. **Prioritize wedding/event venues and golf clubhouses** (vertical #1 and the first sales page), then restaurants with private dining.
5. Ask the founder for the open R2 answers, especially R2-3 (CTA) and the no-numbers/offer-limits question, because they affect every post.
6. Set up the weekly routine (Monday plan and Friday report) once the founder wants it.
7. Free disk space on C: (user's task).
