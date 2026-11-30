# 07 Tools and connectors

**No passwords, API keys or tokens are in this file or anywhere in `_HANDOFF`.**

## Connectors and services

| Tool | Used for | Settings / models | On a new machine or account |
|---|---|---|---|
| **Higgsfield** (Claude connector) | All AI generation: images, image-to-video, upscaling, voice-overs, music. Always **quote first** (`estimate_*_cost`), then generate with the quote ref, then `jobs_wait` and download the result into `outputs/`. | See the model table below | **Reconnect the Higgsfield connector** in the Claude app for the new account and sign in. Credits belong to the Higgsfield account, not the computer. Never use the Higgsfield CLI (founder decision 2026-11-18). |
| **Blotato** (via `schedule_posts.py`, not a connector) | Scheduling approved posts. Only Instagram is connected (`config/accounts.json`, fetched 2026-11-23). | `python schedule_posts.py accounts`, `--dry-run`, run, `status`. Reads only `posts/approved/`; logs to `tracker/blotato-log.csv` (not created yet, nothing scheduled) | **Recreate `.env`** on the new machine from `.env.example` with `BLOTATO_API_KEY=…`. The founder pastes the key into the file directly. **Never paste it in chat.** Then run `python schedule_posts.py accounts` to refresh `config/accounts.json`. |
| **Claude built-in browser** (desktop app) | Reading tour pages, checking links | | Since ~2026-11-27, discover.matterport.com shows a bot check ("Performing security verification", HTTP 403) that the browser can't pass. Tour pages themselves (`my.matterport.com/show/?m=…`) were captured with Playwright instead. |
| **Claude Data / Meetings connectors** | **Not used in this project**, as far as I can recall. They were available in the session but nothing in the files or tracker comes from them. | | Nothing to reconnect for this project. |
| **Claude in Chrome** | Not used | | |

## Local tools (must be installed on the new machine)

| Tool | Used for | Notes |
|---|---|---|
| **Python 3** | Pillow layouts and video frame builds (fallback), tracker edits (openpyxl), catalog CSV, scheduler | Packages imported by the scripts: `pillow` (PIL), `playwright`, `numpy`, `openpyxl` (tracker edits); the scheduler uses only the standard library (`urllib`). Exact versions weren't recorded. |
| **Playwright + Chromium** | `tools/gallery-reel/vtcap.py`: virtual-time capture of Matterport tours at 1080x1920, 30 fps, UI hidden | `pip install playwright` then `playwright install chromium` |
| **ffmpeg / ffprobe** | Trimming, frame extraction, audio `atempo` (1.27 for Kayla), mixing, loudnorm (−14 LUFS), x264 encoding, QA frame grabs | Must be on PATH |
| **Git Bash** | Shell scripts used by Claude on Windows | Optional |
| **Montserrat font** | Captions and layouts | In `brand/fonts/`; scripts load it from there, no install needed |

## Gallery-reel scripts (`tools/gallery-reel/`)

- `vtcap.py <url or -> <out_dir> <shots.json>`: captures shots defined in JSON (`goto` start / floor-plan point, `pre_keys`, `steps` like `["glide",96]` or `["hold",3]`). Writes JPEG frames per shot.
- `trim_glides.py <raw_dir> <clips_dir> <min_frames> <max_frames>`: finds the smoothest moving window per shot and writes `*-glide.mp4`.
- `check_clips.py <dir> <contact-sheet.jpg>`: ffprobe + frame-difference test (size, fps, duration, motion, frozen, repeated frames) and a contact sheet.
- Per-post builders: `outputs/video/_work/P011-v3/build_p011v3.py`, `outputs/video/_work/P012/build_p012.py` (banner, word-by-word captions, hex end card). P012's builder imports its helpers from the P011-v3 builder's text, so keep both.
- **Tip learned:** captures fail the motion check when the laptop is busy (e.g. during a render). Don't capture and render at the same time.

## Higgsfield models used

| Task | Model | Credits seen |
|---|---|---|
| Voice-over (current) | `elevenlabs_v4_turbo`, preset **Kayla** `5c615d8a-5135-539d-8ab0-497b7ceabbae` | 1.20 per ~68-word script |
| Voice-over (old) | `elevenlabs_v4_turbo`, **Archie** `bd072316…` (full ID in tracker/A084 notes) | 0.90–1.35 |
| Music | ElevenLabs Music v2.5, instrumental | 3.49 (24 s), 4.36 (30 s) |
| Camera move over a still | Kling 4.0 (`kling4_0`) image-to-video | 6.75 (3 s), 11.25 (5 s) |
| 4:5 layouts | Marketing Studio Image (`marketing_studio_image`) | 2 per image (failed jobs still charged) |
| Text-free backgrounds | GPT Image 2.6 (`gpt_image_2_6`) | 0.5 |
| Still upscale | Bytedance `upscale_image` | (see tracker T1) |
| Video upscale | Topaz upscale 1080p 9:16 | 3 per clip |
| Rejected (rooms changed) | Nano Banana Pro/2, FLUX 3, GPT Image reframe, FLUX.2 Pro Outpaint, Higgsfield video reframe, Seedance 2.0 | logged with credits |

## Credits spent so far (from the tracker)

| Scope | Credits |
|---|---|
| **All assets A001–A125** (incl. tests, rejects, failed jobs) | **167.93** |
| By date: 2026-11-18 | 129.02 |
| 2026-11-20 (P006 v2) | 26.71 |
| 2026-11-26 (P011 v1) | 5.41 |
| 2026-11-27 (P011 v2 4.39, P011-v3 1.20, P012 1.20) | 6.79 |
| **Post-level totals** (P001–P012) | **81.41**: P006 53.71, P011 11.00, P009 5, P007 4.5, P010 4, P008 2, P012 1.20, P001–P005 0 |

Not in the tracker: the **voice-candidate tests** of 2026-11-27 (Romy, Celine, Kayla, Sloane, Nora, Ines, Roxie, etc.). I can't recall whether they cost credits; they don't appear as assets. Check Higgsfield's transaction history if the exact balance matters.

## Moving to a new machine

1. Copy the **whole `D:\claude_markeiting` folder** (about 4–5 GB; footage 2.7 GB, outputs 1.4 GB). `_work/` frame folders and `_raw*` captures can be skipped if space is tight; the finished MP4s and clips are what matter.
2. Install Python 3, the packages above, Playwright Chromium and ffmpeg.
3. Reconnect the Higgsfield connector; recreate `.env` with the Blotato key (founder only).
4. Claude memory lives outside the project (`C:\Users\Admin\.claude\projects\D--claude-markeiting\memory\`). It is **not** inside the project folder, so it won't travel with it. The three notes (permission confirmations, no on-screen credit, Kayla voice-over) are summarized in `03_DECISIONS_AND_RULES.md`, and CLAUDE.md already contains the same rules, so nothing is lost if they aren't copied.
