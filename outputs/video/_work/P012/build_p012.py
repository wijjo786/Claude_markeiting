"""P011-v2 assembly (Python/Pillow fallback), styled after reference Campaign 3:
real captured frames (unchanged) + pinned top label + word-by-word captions + hex end card with real-logo reveal."""
import os, sys, math, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R = r"D:\claude_markeiting"
RAW = os.path.join(R, r"assets\tour-footage\mona-club-miami\raw-frames-v2")
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
W, H, FPS = 1080, 1920, 30
RED, BLACK, WHITE = (237, 26, 37), (0, 0, 0), (255, 255, 255)
FONT = os.path.join(R, r"brand\fonts\Montserrat[wght].ttf")
def font(size, w):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_axes([w]); return f
F1, F1A = font(74, 700), font(78, 850)       # big line / accent
F2, F2A = font(48, 600), font(50, 850)       # small line / accent
FTOP = font(40, 600); FCRED = font(28, 600)
FBTN = font(46, 800); FURL = font(40, 700)



import glob
SRC = "D:/claude_markeiting/outputs/video/_work/P012/src"
SHOTS = [("00",56),("01",55),("02",56),("03",37),("04",30),("06",45),("07",60),("08",96),("05",54),("09b",96)]
frames = []
for d, n in SHOTS:
    fs = sorted(glob.glob(f"{SRC}/{d}/g*.jpg"))[:n]; assert len(fs) == n, (d, len(fs)); frames += fs
NF = len(frames); END_N = 96
TEMPO, VO_OFF = 1.27, 0.15
seg = [(0.0,1.43,"Planning a big night out?"),(1.78,3.09,"Your guests start here,"),(3.38,4.00,"at the door."),(4.54,5.47,"Step inside,"),
       (5.75,6.72,"past the lights,"),(6.96,7.92,"into the lounge."),(8.46,9.24,"Walk the bar."),(9.67,10.42,"Pick the booth."),
       (10.87,13.60,"See where the group will sit before anyone calls."),(14.13,17.85,"Planners explore the room on their own and book with fewer emails."),
       (18.31,20.05,"No walk-through during service."),(20.57,21.88,"Photos show a room."),(22.26,24.50,"A 3D tour lets them stand in it.")]
words = []
for a, b, text in seg:
    ws = text.split(); wt = [len(w) + 1.5 for w in ws]; tot = sum(wt); t = a + 0.03
    for w, k in zip(ws, wt):
        words.append((VO_OFF + t / TEMPO, w)); t += (b - a - 0.03) * k / tot
spec = [(3,2,{"night"}),(4,3,{"door."}),(2,3,{"lights,"}),(3,0,{"lounge."}),(3,0,{"bar."}),(3,0,{"booth."}),(4,5,{"sit"}),
        (4,3,{"own"}),(3,2,{"fewer","emails."}),(2,2,{"service."}),(4,0,{"room."}),(5,3,{"stand"})]
groups = []; i = 0
for n1, n2, acc in spec:
    groups.append((words[i:i+n1], words[i+n1:i+n1+n2], acc)); i += n1 + n2
assert i == len(words), (i, len(words))
F1, F1A = font(68, 700), font(72, 850)

def draw_line(layer, ws, y, t, big, acc):
    d = ImageDraw.Draw(layer)
    fN, fA = (F1, F1A) if big else (F2, F2A)
    sp = 18 if big else 12
    sizes = [d.textbbox((0, 0), w, font=(fA if w in acc else fN)) for _, w in ws]
    total = sum(s[2] - s[0] for s in sizes) + sp * (len(ws) - 1)
    x = (W - total) / 2
    for (tw, w), s in zip(ws, sizes):
        f = fA if w in acc else fN; age = t - tw
        if age >= 0:
            k = min(1, age / 0.13)
            d.text((x - s[0], y - s[1] + (1 - k) * 18), w, font=f, fill=(RED if w in acc else WHITE) + (int(255 * k),))
        x += (s[2] - s[0]) + sp

def caption_layer(t):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cur = None
    for gi, (l1, l2, acc) in enumerate(groups):
        nxt = groups[gi + 1][0][0][0] if gi + 1 < len(groups) else NF / FPS
        if l1[0][0] <= t < nxt: cur = (l1, l2, acc)
    if cur:
        l1, l2, acc = cur
        draw_line(layer, l1, 1290, t, True, acc)
        if l2: draw_line(layer, l2, 1385, t, False, acc)
        sh = layer.split()[3].filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.75))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(sh)
        layer = Image.alpha_composite(shadow, layer)
    return layer

def top_label(img):
    d = ImageDraw.Draw(img)
    for j, line in enumerate(["One Immersive 3D Tour.", "Walk It Before You Book It."]):
        bb = d.textbbox((0, 0), line, font=FTOP); tw, th = bb[2] - bb[0], 50
        x = (W - tw) // 2; y = 300 + j * 54
        d.rectangle((x - 16, y, x + tw + 16, y + th), fill=WHITE)
        d.text((x - bb[0], y + (th - (bb[3] - bb[1])) // 2 - bb[1]), line, font=FTOP, fill=BLACK)


for n, fp in enumerate(frames):
    t = n / FPS
    im = Image.open(fp).convert("RGB")
    if t < 7.5: top_label(im)
    im = Image.alpha_composite(im.convert("RGBA"), caption_layer(t)).convert("RGB")
    im.save(os.path.join(OUT, f"v{n:05d}.jpg"), quality=95)

# ---- end card: hex pattern, red glow sweep, real logo reveal, typed red button ----
bg = Image.new("RGB", (W, H), (246, 246, 247)); d = ImageDraw.Draw(bg)
r = 62; hh = r * math.sqrt(3)
for row in range(-1, int(H / hh) + 2):
    for col in range(-1, int(W / (1.5 * r)) + 2):
        cx = col * 1.5 * r; cy = row * hh + (hh / 2 if col % 2 else 0)
        pts = [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]
        d.polygon(pts, outline=(226, 226, 230))
vign = Image.new("L", (W, H), 0); ImageDraw.Draw(vign).ellipse((-300, 300, W + 300, H - 300), fill=255)
vign = vign.filter(ImageFilter.GaussianBlur(220))
bg = Image.composite(bg, Image.new("RGB", (W, H), WHITE), vign.point(lambda v: 255 - int(v * 0.8)))  # bright centre, hexes toward the edges
logo = Image.open(os.path.join(R, r"brand\logo-primary-fullcolor-transparent-1776x777.png")).convert("RGBA")
lw = 820; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
lx, ly = (W - lw) // 2, 700
btn_text = "Book your free 3D scan"; url = "vr2ualmedia.com/3dtoursinfo"
last = Image.open(os.path.join(OUT, f"v{NF-1:05d}.jpg")).convert("RGB")
for k in range(END_N):
    t = k / FPS
    card = bg.copy().convert("RGBA")
    # red glow sweeping left -> right across the logo line
    gx = -200 + (W + 400) * min(1, t / 1.4)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((gx - 260, ly - 120, gx + 260, ly + logo.height + 120), fill=RED + (120,))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    fade = max(0, 1 - max(0, t - 1.2) / 0.8)
    glow.putalpha(glow.split()[3].point(lambda v: int(v * fade)))
    card = Image.alpha_composite(card, glow)
    # logo revealed behind the sweep (alpha mask only; pixels unchanged)
    m = Image.new("L", logo.size, 0); edge = gx - lx
    ImageDraw.Draw(m).rectangle((0, 0, max(0, int(edge)), logo.height), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(30))
    lg = logo.copy(); lg.putalpha(ImageChops.multiply(logo.split()[3], m))
    card.alpha_composite(lg, (lx, ly))
    dd = ImageDraw.Draw(card)
    # typed button
    nch = int(max(0, t - 0.5) / 0.035)
    shown = btn_text[:nch]
    if nch > 0:
        full = dd.textbbox((0, 0), btn_text, font=FBTN); bw = full[2] - full[0] + 70
        sb = dd.textbbox((0, 0), shown, font=FBTN)
        bx, by = (W - bw) // 2, ly + logo.height + 120
        dd.rectangle((bx, by, bx + (sb[2] - sb[0]) + 70, by + 96), fill=RED)
        dd.text((bx + 35 - sb[0], by + 48 - (full[3] + full[1]) // 2), shown, font=FBTN, fill=WHITE)
        if t > 1.5:
            a = int(255 * min(1, (t - 1.5) / 0.3)); ub = dd.textbbox((0, 0), url, font=FURL)
            dd.text(((W - (ub[2] - ub[0])) // 2 - ub[0], by + 130), url, font=FURL, fill=(0, 0, 0, a))
    card = card.convert("RGB")
    if k < 6: card = Image.blend(last, card, (k + 1) / 6)  # quick white flash-in like the reference
    card.save(os.path.join(OUT, f"v{NF + k:05d}.jpg"), quality=95)
card.save(os.path.join(R, r"outputs\images\P012-endcard.png"))
json.dump({"footage_frames": NF, "total_frames": NF + END_N, "endcard_start_s": NF / FPS}, open(os.path.join(OUT, "info.json"), "w"))
print(NF, NF + END_N, round(NF / FPS, 2))
