# 02 Chat history summary

**How this was written:** the original chat was long and had been automatically condensed several times before this handoff. The last stages (2026-11-26 to 2026-11-27, P011 v3 and P012) are summarized from direct memory of the chat. **Earlier stages are reconstructed from the project files** (tracker rows and dates, QA reports, plans, captions, CLAUDE.md, `docs/playbook-overrides.md`, `context/interview.md`, memory notes). Where the exact wording of a request isn't known, it says so. The final message in the chat (2026-12-01) was this handoff request.

---

## Stage 1: setup, brief and founder interview (up to about 2026-11-17)

- **Asked (reconstructed):** set up the VR2UAL marketing project from the founder's Playbook: a team brief, context files, tracker and folder structure.
- **Done:**
  - Wrote `CLAUDE.md` (team brief), `context/offer.md`, `context/three-ps.md` (Person / Pain / Promise for 6 verticals), `brand/brand-notes.md`.
  - Ran a founder interview (`context/interview.md`, sections A–F), then a **Round 2** (answers dated **2026-11-17**, items R2-1 to R2-15) with CONFIRMED / RECOMMENDED / NEEDS FOUNDER labels.
  - Built `tracker/creative-tracker.xlsx` (How to use, Posts, Assets, Summary, Lists).
  - Logged the 4 VR2UAL August ads in `reference/videos/` (A001–A004) and the `unknown-venue` screen recording (A005, a beatapp.pro ad, **never use**).
- **Result:** CONFIRMED facts and open questions are separated; copy may use only CONFIRMED facts.

## Stage 2: first batch, P001–P005 (2026-11-18)

- **Asked (reconstructed):** first week of posts from the "Luxury venue" screenshots.
- **Done:** 5 Instagram posts made with Python/Pillow layouts (Montserrat, real logo, real screenshots), 0 credits: P001 carousel (4 slides), P002–P005 feed posts. Assets A006–A035.
- **Problems and fixes:**
  - The Luxury venue tour recording (A030) had a Bandicam watermark and ~3 fps, so it was marked **DO NOT USE**; screenshots were used instead.
  - Higgsfield tests on the dining room failed: **Nano Banana redrew the room** (curtains and chairs removed; A036, 2 credits) and **FLUX.2 Pro Outpaint invented a ceiling** (A037, 1.76 credits). Both rejected.
  - QA (`posts/queue/QA-2026-11-18.md`): permission for the Luxury venue is **verbal, unnamed only**, so QA point 2 is FIX; P004's pillar changed from "Behind the scan" to "Real tours".

## Stage 3: Higgsfield becomes primary; model tests; P006–P010 (2026-11-18)

- **Asked:** the founder decided Higgsfield (via the **connector**, not the CLI) is the primary tool for all visual work, with Python as fallback only. Playbook overrides recorded in `docs/playbook-overrides.md`.
- **Done:**
  - Model tests T1–T9 on Amazing Home frames (A051–A060): winners Kling 4.0 (reel camera move), Marketing Studio Image (4:5 layouts), GPT Image 2.6 (text-free backgrounds), Bytedance upscale. Rejected Nano Banana, FLUX 3, GPT Image reframe, Outpaint, Higgsfield video reframe, Seedance 2.0. Results written into CLAUDE.md "What's working".
  - Batch 2 from **Amazing Home** (a VR2UAL scan): P006 reel v1 (Kling push-ins in a white 9:16 layout, no audio, 27 credits), P007 carousel (4.5), P008 photo (2), P009 science carousel (5), P010 analytics photo (4). Assets A038–A080. QA: `posts/queue/QA-2026-11-18-batch2.md`.
- **Problems and fixes:**
  - Marketing Studio invented a "JOIN NOW" button, player icons and a fake "1.2K" view counter: rejected (A061); a fixed layout prompt was written into CLAUDE.md.
  - A failed Marketing Studio job was still charged 2 credits (A062).
  - The user was frustrated when Claude questioned permission for Amazing Home (its video ends with a Point3D card). They confirmed VR2UAL scanned it; the rule "record permission once, don't re-ask" was saved to memory. The third-party end card (45–50 s) is excluded from all edits.

## Stage 4: no-numbers rule, P006 v2, Blotato scheduler (2026-11-20 to 2026-11-23)

- **Asked:** client feedback (2026-11-20): *"I don't want to use any specific numbers in the video as each venue will have different results and they will change over time."* Also, set up the Blotato scheduler.
- **Done:**
  - Added the **no result numbers** hard rule to CLAUDE.md and `context/interview.md`.
  - **P006 v2:** 9 real vertical crops of the Amazing Home tour, Higgsfield Topaz upscale to 1080p (21 credits), Archie voice-over (1.35), music (4.36), word-by-word captions, end card. 28.5 s. A081–A086. P006 total 53.71 credits.
  - Wrote `schedule_posts.py` from Blotato's OpenAPI spec (dry-run tested 2026-11-20), `config/schedule.json` (P006–P010 slots 2026-11-30 to 2026-12-04, Instagram only). `config/accounts.json` was fetched **2026-11-23** and lists one **Instagram** account, so the `.env` key was set up by the founder by then.
- **Open:** whether the no-numbers rule also covers the offer limits (2,500 sq ft, 7 days) is NEEDS FOUNDER.

## Stage 5: Matterport Discover catalog and P011 v1 (2026-11-26)

- **Asked (reconstructed):** build a catalog of public Matterport Discover tours to use for reels; the user then confirmed **permission for every tour in the catalog** (2026-11-26).
- **Done:**
  - `catalog/matterport-discover.csv` (525 tours, stable 3-digit serials) and the tracker sheet "Gallery catalog".
  - **P011 v1:** Mona Club Miami (#001) reel, 27.0 s, 5 tour pans captured with Playwright, Archie voice-over (1.05), lounge music (4.36), caption pills, credit strip, end card. A087–A095. QA `QA-P011.md`.

## Stage 6: P011 v2 in the reference style; voice selection; gallery-reel commands (2026-11-27)

- **Asked:** recreate P011 in the style of `reference/videos/CAMPAIGN 3 — General Venue B2B…mp4`; then choose a female voice.
- **Done:**
  - Built a **virtual-time Playwright capture** (`tools/gallery-reel/vtcap.py`) that records smooth 30 fps 1080x1920 walk-throughs with the player UI hidden and navigation rings visible.
  - **P011 v2:** 22.4 s, top banner, word-by-word captions, hex end card with the real logo revealed by a red glow. Archie VO (0.90), upbeat music (3.49). A096–A100.
  - **Voice tests** (`outputs/audio/voice-candidates/`): Romy rejected (too high/bright), Celine rejected (voice drifted mid-take, sounded like two voices; sentence-by-sentence version also rejected), then **Kayla chosen** (`22-Kayla-paced.mp3`, one take, atempo ≈1.27). Saved in CLAUDE.md and memory.
  - Added the **"make #N"** and **"make multiple N"** gallery-reel commands to CLAUDE.md and the `gallery-reel` skill, plus `trim_glides.py` and `check_clips.py`.

## Stage 7: P011 v3, a 12-tour gallery mix (2026-11-27)

- **Asked:** a multi-tour mix in the reference style (plan in `posts/queue/P011/plan-v3.md`, approved 2026-11-27).
- **Done:** 12 tours (#404, #002, #479, #432, #407, #412, #470, #509, #429, #128, #329, #019), one glide each (A101–A112), 1.7 s cuts, Kayla VO at 1.3× (1.20 credits, A113), music reused from v2, end card A114, finished ad A115. 23.4 s, −14.5 LUFS. QA `QA-P011-v3.md` passes 10/10.
- **Problems and fixes:**
  - Raw Kayla VO was 28.8 s; 1.5 s cuts would have needed 1.47× speed (too rushed), so cuts became 1.7 s and the reel 23.4 s.
  - Rejected tours: #133 and #480 (built-in mini floor plan or logo badge), #395 (couple's first names on a wedding sign).
  - **Drive C: was completely full (0 MB)**, which corrupted frames mid-build. Everything was rebuilt on D:. With the user's OK, Claude deleted its ~1.5 GB of temp files on C: (C: now ~1.6 GB free). Large build files now go to D:.

## Stage 8: on-screen credit tag removed; "make #1" = P012-tour001 (2026-11-27)

- **Asked:** "Make a video for 1st venue from the list based on updated instructions, voices etc, and make it just for that venue." The user also said the "Example tour: Cates Auction & …" tags were wrong, then: **"don't add the venue name on video like tag with saying example tour."**
- **Done:**
  - The tag had used the catalog's "Business/creator" column, which is the **uploader** (a photographer or agency), not the venue. Rule changed: **no credit or venue tag on any video**; credits go only in the caption as "[Venue name] (tour by [Business/creator] via Matterport): [link]". Updated CLAUDE.md, the gallery-reel skill and memory (`no-onscreen-credit`).
  - Added a **"Venue name (on-screen)"** column to the catalog CSV and the tracker's Gallery catalog sheet (filled for the 13 tours used). Names came from tour titles because discover.matterport.com now shows a bot check the browser can't pass.
  - Re-rendered **P011-v3 without the tag** (no credits) and rewrote its caption credits and QA.
  - **P012-tour001** (Mona Club Miami, #001): 8 glides captured; 4 failed the motion check (the laptop was busy rendering) and were re-recorded; the VIP glide never moved and was dropped. 7 glides kept (A116–A122) plus 3 pans from A096. Plan approved by the user ("Approve plan"). Kayla VO (1.20 credits, A123), lounge music reused from P011 v1, end card A124, finished ad A125. **22.7 s**, 10 shots, cuts retimed so each line lands on its matching space. QA `QA-P012.md` passes 10/10.
- **Result:** P012-tour001 is in `posts/queue/P012/` as "Needs review". The last action in the chat before this handoff was delivering P012 and asking whether to approve it. **The user hasn't answered.**

## Stage 9: handoff package (2026-12-01)

- **Asked:** create this `_HANDOFF` package.
- **Done:** this folder.
