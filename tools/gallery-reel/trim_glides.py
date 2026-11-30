"""Pick the best continuous-motion window from each captured raw shot and encode it as a glide clip.
usage: python trim_glides.py RAW_DIR OUT_ROOT [min_frames=54] [max_frames=66]
RAW_DIR/<shot>/f00000.jpg...  ->  OUT_ROOT/<shot>/<shot>-glide.mp4 (1080x1920, 30 fps, libx264 CRF 16) + <shot>-full.mp4
The window maximises moving frames and contains no frozen run (> 6 frames below 0.05 mean diff)."""
import os, sys, glob, subprocess, shutil, tempfile
import numpy as np
from PIL import Image
raw, root = sys.argv[1], sys.argv[2]
lo = int(sys.argv[3]) if len(sys.argv) > 3 else 54; hi = int(sys.argv[4]) if len(sys.argv) > 4 else 66
for shot in sorted(os.listdir(raw)):
    d = os.path.join(raw, shot)
    fs = sorted(glob.glob(os.path.join(d, "f*.jpg")))
    if not fs: continue
    a = [np.asarray(Image.open(f).convert("L").resize((135, 240)), dtype=np.float32) for f in fs]
    diff = np.array([float(np.abs(a[i + 1] - a[i]).mean()) for i in range(len(a) - 1)])
    moving = diff > 0.3
    best = None
    for n in range(hi, lo - 1, -1):
        for s in range(0, len(fs) - n + 1):
            w = diff[s:s + n - 1]; run = mx = 0
            for x in w:
                run = run + 1 if x < 0.05 else 0; mx = max(mx, run)
            if mx > 6: continue
            score = moving[s:s + n - 1].sum()
            if best is None or score > best[0]: best = (score, s, n)
        if best and best[0] >= (best[2] - 1) * 0.9: break
    out = os.path.join(root, shot); os.makedirs(out, exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(d, "f%05d.jpg"),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", os.path.join(out, f"{shot}-full.mp4")], check=True)
    if not best:
        print(f"{shot}: NO usable window (motion frames {int(moving.sum())}/{len(fs)})"); continue
    _, s, n = best
    tmp = tempfile.mkdtemp()
    for k, f in enumerate(fs[s:s + n]): shutil.copy(f, os.path.join(tmp, f"g{k:05d}.jpg"))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(tmp, "g%05d.jpg"),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    os.path.join(out, f"{shot}-glide.mp4")], check=True)
    print(f"{shot}: frames {s}-{s + n - 1} ({n / 30:.2f} s), moving {int(best[0])}/{n - 1}")
