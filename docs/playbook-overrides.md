# Playbook overrides

The Playbook (`VR2UAL Media Automated Social Posting Playbook.docx`) is kept unchanged as the original reference. Where it differs from `CLAUDE.md`, **CLAUDE.md wins**. Each difference is listed below.

Last updated: 2026-11-18.

| # | Playbook says | Now | Why |
|---|---|---|---|
| 1 | "Nothing in this setup uses a Claude connector." Step 5 installs the **Higgsfield CLI**, and the prompts say "Using the Higgsfield CLI…" | **Higgsfield is used through the connector only.** Skip Step 5. Wherever a prompt says "CLI", use the connector. | Founder decision, 2026-11-18. The connector works; the CLI isn't installed. |
| 2 | Request 1: "generate 4:5 images in Higgsfield from the real stills… Keep every room exactly as it is" | **Kept** (updated 2026-11-18). Higgsfield is the primary tool, with the real still as the reference input. Every output is compared with the original and rejected if the room changed. Python is the fallback only if no model passes. | Founder decision, 2026-11-18. Earlier tests (A036, A037) failed, so the model is chosen by a model test; see "What's working" in CLAUDE.md. |
| 3 | Request 2: sizzle reel "using the Higgsfield CLI's Marketing Studio commands… Animate the camera, never the room itself" | Kept, but through the **connector**. ffmpeg only trims footage and extracts frames. Every clip gets a frame-by-frame comparison with its source. | Founder decision, 2026-11-18 |
| 4 | Request 3: carousel with "text-free backgrounds in Higgsfield in our brand colors", copy placed in Canva | Kept. Backgrounds and layouts are made in Higgsfield. The real logo file and exact text must be preserved; if they aren't, Python is the fallback for the overlay. | Founder decision, 2026-11-18 |
| 5 | Request 4: train a Soul ID named **"Rob"** from `brand/rob-photos/` | **On hold.** The founder's name, role and backstory are NEEDS FOUNDER, and there are no founder photos. | `context/interview.md` R2-13 |
| 6 | Pillars include **"Analytics"**: "What tour data shows owners" | Replaced by **"Guided audio and analytics"**: the guided, narrated tour, how visitors navigate, and what tour data shows. The narrated-intro length, heat maps and click rates are NEEDS FOUNDER. | Founder decision, 2026-11-18 (merged so there are still six pillars) |
| 7 | "The offer" pillar promotes **50% off Experience+** and the **Launch Kit** | Only CONFIRMED free-scan details may be used. The 50% off and Launch Kit are NEEDS FOUNDER. | `context/offer.md` |
| 8 | "Mental Simulation Theory, the Endowment Effect or **Uncertainty Elimination**" | Use "reducing uncertainty" in plain words. Never call it a named theory or cite it until the founder approves sources. | Not an established theory name (`context/interview.md` R2-7) |
| 9 | Step 9: save the routine "as a project skill named weekly-content" | Done: `.claude/skills/weekly-content/SKILL.md`, plus reel, carousel, photo-post and caption-hashtags skills. The scheduled Monday and Friday tasks aren't set up yet. | 2026-11-18 |
| 10 | QA checklist: "Paste the checklist into CLAUDE.md" | Done, plus a 10th point: the permission status in the tracker allows the use. | 2026-11-18 |
| 11 | Step 6 runs four requests in parallel Code sessions | Run them one at a time unless you ask for parallel sessions. Each must still show a credit quote first. | Credit control |

## Expected by the Playbook but not set up yet

| Item | Playbook step | Status |
|---|---|---|
| `brand/rob-photos/` (5–20 founder photos) | Step 6, Request 4 | Missing, waiting on the founder |
| Blotato account with Instagram, the Facebook Page and LinkedIn connected | Step 8 | Missing. The founder sets this up. |
| `.env` containing `BLOTATO_API_KEY` | Step 8 | Missing. **The founder creates it. Never paste the key in chat.** |
| `config/accounts.json` | Step 8 | `config/` exists. The file is written by the script once Blotato is connected. |
| `schedule_posts.py` (with `--dry-run`) | Step 8 | **Written 2026-11-20** from Blotato's OpenAPI spec. Dry-run tested; a live run is waiting on the Blotato account and the `.env` key. Times and platforms are in `config/schedule.json`. |
| `campaigns/free-scan-weddings/` | Step 6, Request 1 | Not created. It needs real wedding venue footage first. |
| Scheduled task `weekly-content` (Monday 7:00, local) | Step 9 | Not set up |
| Scheduled Friday report task | Step 9 and Step 10 | Not set up |
| `tracker/exports/` | Step 10 | Created 2026-11-18 |
| UTM-tagged links per platform | Step 10 | Not created |
| Dark-background logo, icon-only logo, SVG | Step 2 | Missing |
| Copy from vr2ualmedia.com/3dtoursinfo saved as a text file | Step 2 | Missing |
| 3–5 real tour recordings (dollhouse, floor plan, walkthrough; 9:16 and 16:9) | Step 2 | Missing. The only recording has a watermark. |
| 10–20 stills per tour | Step 2 | Only one property (a residential rental), at low resolution |
| Analytics screenshot or sample report, client names removed | Step 2 | Missing |
| 2–3 reference posts from other brands | Step 2 | Missing |
