"""Check captured gallery-reel clips: stream info (ffmpeg -i; ffprobe isn't installed), frame-difference motion test,
and a contact sheet (start / middle / end per clip).
usage: python check_clips.py CLIPS_DIR [sheet.jpg]
A clip FAILS if: not 1080x1920, fps < 29.9, duration < 1.5 s, a frozen run longer than 6 frames (0.2 s),
or a frame repeating an earlier frame non-adjacently (a loop or stutter)."""
import os, sys, re, subprocess, tempfile, glob
import numpy as np
from PIL import Image

d = sys.argv[1]; sheet = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, "contact-sheet.jpg")
clips = sorted(glob.glob(os.path.join(d, "*.mp4")))
rows = []; thumbs = []
for c in clips:
    info = subprocess.run(["ffmpeg", "-hide_banner", "-i", c], capture_output=True, text=True).stderr
    m = re.search(r"(\d{3,4})x(\d{3,4})", info); fps = re.search(r"([\d.]+) fps", info); du = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    w, h = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
    f = float(fps.group(1)) if fps else 0; dur = int(du.group(2)) * 60 + float(du.group(3)) if du else 0
    tmp = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", c, "-vf", "scale=135:240", os.path.join(tmp, "f%04d.png")], check=True)
    fr = [np.asarray(Image.open(p).convert("L"), dtype=np.float32) for p in sorted(glob.glob(os.path.join(tmp, "*.png")))]
    diffs = [float(np.abs(fr[i + 1] - fr[i]).mean()) for i in range(len(fr) - 1)]
    run = best = 0
    for x in diffs:
        run = run + 1 if x < 0.05 else 0; best = max(best, run)
    repeats = 0
    for i in range(2, len(fr)):
        for j in range(0, i - 1):
            if diffs[i - 1] > 0.3 and float(np.abs(fr[i] - fr[j]).mean()) < 0.05: repeats += 1; break
    ok = w == 1080 and h == 1920 and f >= 29.9 and dur >= 1.5 and best <= 6 and repeats == 0
    rows.append((os.path.basename(c), f"{w}x{h}", f, dur, round(float(np.median(diffs)), 2) if diffs else 0, best, repeats, "PASS" if ok else "FAIL"))
    idx = [0, len(fr) // 2, len(fr) - 1]
    thumbs.append([Image.open(sorted(glob.glob(os.path.join(tmp, "*.png")))[i]).convert("RGB") for i in idx])
print(f"{'clip':44s} {'size':9s} {'fps':>5s} {'dur':>5s} {'motion':>6s} {'frozen':>6s} {'repeat':>6s} result")
for r in rows:
    print(f"{r[0]:44s} {r[1]:9s} {r[2]:5.1f} {r[3]:5.2f} {r[4]:6.2f} {r[5]:6d} {r[6]:6d} {r[7]}")
if thumbs:
    S = Image.new("RGB", (3 * 135, len(thumbs) * 240), "white")
    for r, t in enumerate(thumbs):
        for k, im in enumerate(t): S.paste(im, (k * 135, r * 240))
    S.save(sheet, quality=85); print("sheet:", sheet)
