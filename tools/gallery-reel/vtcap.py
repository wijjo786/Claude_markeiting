"""Virtual-time capture of a public Matterport tour: the page clock is stepped 1/30 s per frame,
so the player's own fly-through transitions are recorded perfectly smooth on slow hardware.
Only documented embed params + a page-side clock override; no network interception, no model/tile extraction.
usage: python vtcap.py MODEL_ID|- OUT_DIR SHOTS_JSON [only] [preview]
Each shot may carry its own "model" (tour id), so one run can capture many tours.
shot = {name, goto: "start" | ["fp",x,y], pre:[[dx,dy],...], pre_zoom, steps:[ ["fwd",frames] | ["back",frames] | ["pan",dx,frames] | ["hold",frames] | ["key",KEY,frames] ]}
"""
import sys, os, json, math, asyncio, shutil
from playwright.async_api import async_playwright
mid, out, shots = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
only = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
preview = len(sys.argv) > 5 and sys.argv[5] == "preview"
W, H = (540, 960) if preview else (1080, 1920); S = W / 1080
params = "play=1&qs=1&brand=0&title=0&help=0&hl=0&gt=0&hr=0&f=0&dh=1&search=0&vr=0&tourcta=0&mls=2&mt=0&pin=0&portal=0&nt=1"
HIDE = """[class^="logo-"],[class*=" logo-"],[class*="toolbar"],[class*="floating-action-button"],[class*="pill-item"],
[class*="tooltip"],[class*="hint"],[class*="label"],[class*="Label"],[class*="settings"]{display:none!important}*{cursor:none!important}"""
CLOCK = """(() => {
  const rn = performance.now.bind(performance), dn = Date.now, raf = window.requestAnimationFrame.bind(window);
  window.__vtOn = false; window.__vt = 0; window.__db = 0;
  performance.now = () => window.__vtOn ? window.__vt : rn();
  Date.now = () => window.__vtOn ? Math.floor(window.__db + window.__vt) : dn();
  window.requestAnimationFrame = (cb) => raf((t) => cb(window.__vtOn ? window.__vt : t));
  window.__startVT = () => { window.__vt = rn(); window.__db = dn() - window.__vt; window.__vtOn = true; };
})();"""
def ease(t): return 0.5 - 0.5 * math.cos(math.pi * t)

async def btn(page, label):
    await page.evaluate("(l)=>{const b=[...document.querySelectorAll('button')].find(e=>(e.getAttribute('aria-label')||'').toLowerCase().includes(l)); if(b) b.click();}", label)

async def run(b, sh):
    d = os.path.join(out, sh["name"]); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    ctx = await b.new_context(viewport={"width": W, "height": H})
    await ctx.add_init_script(CLOCK)
    page = await ctx.new_page()
    url = f"https://my.matterport.com/show/?m={sh.get('model', mid)}&{params}"
    await page.goto(url, wait_until="domcontentloaded", timeout=90000)
    await page.wait_for_timeout(11000)
    await page.add_style_tag(content=HIDE)
    cx, cy = W / 2, H / 2
    g = sh.get("goto", "start")
    if g != "start":
        await btn(page, "floor plan"); await page.wait_for_timeout(7000)
        await page.mouse.dblclick(g[1] * S, g[2] * S); await page.wait_for_timeout(9000)
    for (dx, dy) in sh.get("pre", []):
        await page.mouse.move(cx, cy); await page.mouse.down()
        for i in range(1, 21): await page.mouse.move(cx + dx * S * i / 20, cy + dy * S * i / 20); await page.wait_for_timeout(20)
        await page.mouse.up(); await page.wait_for_timeout(1500)
    for _ in range(sh.get("pre_zoom", 0)):
        await page.mouse.move(cx, cy); await page.mouse.wheel(0, -100); await page.wait_for_timeout(500)
    for k in sh.get("pre_keys", []):
        await page.keyboard.press(k); await page.wait_for_timeout(3500)
    await page.wait_for_timeout(2500)
    await page.evaluate("window.__startVT()")
    n = 0; settle = sh.get("settle", 140)
    async def frame():
        nonlocal n
        await page.evaluate("window.__vt += 1000/30")
        await page.wait_for_timeout(settle)
        await page.screenshot(path=os.path.join(d, f"f{n:05d}.jpg"), type="jpeg", quality=95); n += 1
    for st in sh["steps"]:
        if st[0] in ("fwd", "back", "key"):
            key = {"fwd": "ArrowUp", "back": "ArrowDown"}.get(st[0], st[1] if st[0] == "key" else None)
            await page.keyboard.press(key)
            for _ in range(st[-1]): await frame()
        elif st[0] == "hold":
            for _ in range(st[1]): await frame()
        elif st[0] == "glide":
            # continuous forward travel: re-press ArrowUp as soon as a move settles; if forward is blocked, turn a bit and retry
            from PIL import Image
            import numpy as np
            total = st[1]; still = 0; prev = None; blocked = 0; turn = 1
            await page.keyboard.press("ArrowUp")
            for _ in range(total):
                await frame()
                cur = np.asarray(Image.open(os.path.join(d, f"f{n-1:05d}.jpg")).convert("L").resize((68, 120)), dtype=np.float32)
                moving = prev is not None and float(np.abs(cur - prev).mean()) > 0.3
                prev = cur
                still = 0 if moving else still + 1
                if still == 2:
                    blocked += 1
                    if blocked >= 2:  # forward did nothing twice: turn ~60 deg (drag) then retry
                        x0 = W * 0.75 if turn > 0 else W * 0.25
                        await page.mouse.move(x0, cy); await page.mouse.down()
                        for i in range(1, 11): await page.mouse.move(x0 - turn * W * 0.05 * i, cy); await page.wait_for_timeout(15)
                        await page.mouse.up(); turn = -turn; blocked = 0
                    await page.keyboard.press("ArrowUp")
                elif moving:
                    blocked = 0
        elif st[0] == "pan":
            dx, fr = st[1] * S, st[2]; x0 = W * 0.9 if dx < 0 else W * 0.1; mx = x0; prev = 0
            await page.mouse.move(mx, cy); await page.mouse.down()
            for i in range(fr):
                k = ease(i / (fr - 1)); step = dx * k - prev; prev = dx * k
                if not (W * 0.05 < mx + step < W * 0.95):
                    await page.mouse.up(); mx = x0; await page.mouse.move(mx, cy); await page.mouse.down()
                mx += step; await page.mouse.move(mx, cy); await frame()
            await page.mouse.up()
    await ctx.close(); return sh["name"], n

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--hide-scrollbars"])
        for sh in shots:
            if only and sh["name"] != only: continue
            print("shot", *(await run(b, sh)), flush=True)
        await b.close()
asyncio.run(main())
