# 01 Project overview

## What this project is

An in-house **social media content system** for **VR2UAL Media**, run by Claude Code as the marketing team. Claude plans posts, writes copy, makes images and reels (Higgsfield connector first, Python/ffmpeg as fallback), runs QA, files drafts in `posts/queue/` and logs everything in the tracker. **Nothing is scheduled or published until the founder replies "APPROVED [post ID]".**

The process follows the founder's Playbook (`docs/VR2UAL Media Automated Social Posting Playbook.docx`), with the differences listed in `docs/playbook-overrides.md`. `CLAUDE.md` wins over the Playbook.

## Who it's for

- **Brand / client:** VR2UAL Media, Los Angeles, CA. A digital marketing company that turns real spaces into immersive 3D tours (Matterport Pro3 scans) plus strategic content. Service area: Orange County, Los Angeles and San Diego County. Contact: team@vr2ualmedia.com, (310) 526 3755.
- **The user** of this chat is the VR2UAL founder/team (founder name, role and backstory are still NEEDS FOUNDER, so don't use them).
- **Audience (buyers):** venue owners and managers who have never heard of VR2UAL (sales are outbound only). Verticals in priority order:
  1. Wedding and event venues (golf course clubhouses are a sub-segment)
  2. Restaurants with private dining
  3. Gyms and studios
  4. Spas
  5. Schools
  6. Medical, dental and law practices
- **Tagline:** "Backed by Science. Spatially Intelligent." (tagline only, never as proof)
- **Brand promise:** "We make people feel like they've already been there, and people commit to places they feel connected to."

## The goal

Get venues to **book a free 3D scan**. Every post has one CTA:
**Book your free 3D scan: vr2ualmedia.com/3dtoursinfo**

The free scan: one space up to 2,500 sq ft, within a 30-mile radius, tour live 7 calendar days, delivered in about 7 business days. Paid activation (hosting + social posts) is optional; prices are NEEDS FOUNDER.

## Content pillars

Real tours · The science · Vertical spotlights · Behind the scan (blocked: no scan-day footage) · Guided audio and analytics · The offer.

## Folder structure (`D:\claude_markeiting`)

| Folder / file | Holds |
|---|---|
| `CLAUDE.md` | The team brief and all binding rules |
| `.claude/skills/` | Skills: `reel`, `carousel`, `photo-post`, `caption-hashtags`, `weekly-content`, `gallery-reel` |
| `brand/` | Logos (4 files), `brand-notes.md`, `Brand colors as hex codes.docx`, `fonts/Montserrat[wght].ttf` + `OFL.txt` |
| `context/` | `offer.md`, `three-ps.md`, `interview.md` (founder answers, status labels, open tasks) |
| `docs/` | The Playbook (.docx) and `playbook-overrides.md` |
| `assets/screenshots/<venue>/` | Real tour stills: `Amazing-Home/` (13 PNGs, VR2UAL scan), `Luxury venue/` (24 WebPs, unnamed) |
| `assets/tour-footage/` | Real footage: `Amazing Home/`, `gallery/<serial>-<slug>/` (Matterport gallery captures), `unknown-venue/` (**another company's ad, never use**) |
| `catalog/` | `matterport-discover.csv` (525 Matterport Discover tours, stable serials) and `raw-discover-export.tsv` |
| `outputs/images`, `outputs/carousels`, `outputs/video`, `outputs/audio` | Generated and assembled creative. `outputs/video/_work/` holds build scripts, frames and QA stills per post |
| `posts/queue/P###/` | Drafts awaiting review: media, `caption.md`, QA reports, plans |
| `posts/approved/`, `posts/published/` | Empty. Approved posts get moved to `approved/` for the scheduler |
| `tracker/creative-tracker.xlsx` | The creative tracker (sheets: How to use, Posts, Assets, Summary, Lists, Gallery catalog) |
| `tracker/exports/` | For analytics exports (empty) |
| `reference/videos/`, `reference/README.md`, `reference/style-breakdown.md` | Style references (VR2UAL's own August 2026 ads). Never posted, never used as footage |
| `tools/gallery-reel/` | `vtcap.py` (Playwright virtual-time tour capture), `trim_glides.py`, `check_clips.py` |
| `config/` | `schedule.json` (post times), `accounts.json` (Blotato accounts, written by the script) |
| `schedule_posts.py` | Blotato scheduler (`accounts`, `--dry-run`, run, `status`). Only schedules folders in `posts/approved/` |
| `.env` / `.env.example` | `BLOTATO_API_KEY` (secret; `.env` is never shared or copied) |

## Naming conventions

| Thing | Format | Examples | Notes |
|---|---|---|---|
| **Post ID** | `P` + 3 digits, plus a suffix for gallery reels | `P001`–`P011`, `P012-tour001` | Next free ID is **P013**. "make #N" outputs are `P[next]-tour[serial]`; "make multiple N" outputs are `P[next]-mix`. Each post has a folder `posts/queue/P###/`. |
| **Versions** | `-v2`, `-v3` on the file | `P006-v1.mp4`, `P006-v2.mp4`, `P011.mp4` (v1), `P011-v2.mp4`, `P011-v3.mp4` | Old versions stay in the queue for comparison. `caption.md` says which version to post. |
| **Carousel slides** | `P###-n.jpg` | `P009-1.jpg` … `P009-5.jpg` | |
| **Asset ID** | `A` + 3 digits | `A001`–`A125` | Next free ID is **A126**. One row per asset in the tracker's Assets sheet, including rejected and failed generations (with their credits). |
| **Gallery serial** | 3 digits with leading zeros, matching the catalog | `#001` Mona Club Miami, `#404` The Bell Tower | Stable; never renumber. Footage folders are `assets/tour-footage/gallery/<serial>-<slug>/`. |
| **Gallery clips** | `t##-<space>-glide.mp4` | `t04-bar-glide-glide.mp4` | Per-tour shot names from the shot JSON (e.g. `tour001-shots.json`) |
| **Model tests** | `T#-<model>` | `T7-kling4-i2v-5s.mp4` | In `outputs/images/model-tests/` and `outputs/video/model-tests/` |
| **Voice candidates** | `NN-Name-test/paced.mp3` | `22-Kayla-paced.mp3` (the approved sound) | In `outputs/audio/voice-candidates/` |
| **Open questions** | `R2-#` | `R2-3` (free 3D demo name), `R2-7` (science sources) | Round 2 founder interview items in `context/interview.md` |
| **Status labels (facts)** | CONFIRMED / RECOMMENDED / NEEDS FOUNDER | | Only CONFIRMED goes into live copy |
| **Post status** | Needs review → Approved → Scheduled/Published | | Every draft starts at "Needs review" |
| **Permission status** | Written / Verbal, unnamed only / None / Not needed | | Only Written or "Verbal, unnamed only" may be used in posts |
| **Week** | Monday date | `2026-11-30` | Tracker "Week (Monday)" column |
