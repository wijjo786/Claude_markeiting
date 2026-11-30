#!/usr/bin/env python3
"""Schedule APPROVED VR2UAL posts to Blotato (https://backend.blotato.com/v2).

Usage
  python schedule_posts.py accounts            # list connected accounts -> config/accounts.json
  python schedule_posts.py --dry-run           # show exactly what would be sent; sends nothing
  python schedule_posts.py                     # upload media + schedule everything in config/schedule.json
  python schedule_posts.py status              # re-check status of submitted posts

Rules (from CLAUDE.md):
  * Only folders in posts/approved/ are scheduled (approval = founder replied APPROVED).
  * The API key is read from .env (BLOTATO_API_KEY=...) and is never printed or logged.
  * Hashtags are kept on Instagram/TikTok and removed for Facebook and LinkedIn.
  * Successful posts move to posts/published/ and are written to the tracker.
"""
import json, os, re, sys, time, csv, shutil, datetime, mimetypes
import urllib.request, urllib.error

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
ROOT = os.path.dirname(os.path.abspath(__file__))
API = "https://backend.blotato.com/v2"
CONFIG = os.path.join(ROOT, "config")
APPROVED = os.path.join(ROOT, "posts", "approved")
if "--preview-queue" in sys.argv:   # dry-run preview of drafts still in posts/queue (never sends)
    APPROVED = os.path.join(ROOT, "posts", "queue")
    if "--dry-run" not in sys.argv: sys.exit("--preview-queue only works with --dry-run")
PUBLISHED = os.path.join(ROOT, "posts", "published")
LOG = os.path.join(ROOT, "tracker", "blotato-log.csv")
SUBMITTED = os.path.join(CONFIG, "submitted.json")
DRY = "--dry-run" in sys.argv


# ---------------- helpers ----------------
def load_key():
    path = os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        sys.exit("Missing .env. Create it with one line: BLOTATO_API_KEY=your-key (never paste the key in chat).")
    for line in open(path, encoding="utf-8"):
        if line.strip().startswith("BLOTATO_API_KEY="):
            key = line.split("=", 1)[1].strip().strip('"').strip("'")
            if key:
                return key
    sys.exit("BLOTATO_API_KEY not found in .env")


def call(method, path, key, body=None, raw_url=None):
    url = raw_url or (API + path)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("blotato-api-key", key)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            txt = r.read().decode() or "{}"
            return r.status, json.loads(txt)
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace")
        return e.code, {"error": msg[:500]}


def put_file(presigned, path):
    ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        req = urllib.request.Request(presigned, data=f.read(), method="PUT")
    req.add_header("Content-Type", ctype)
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.status


def caption_from_md(folder):
    """First '## Caption' / '### Caption' section of caption.md (v2 comes first in P006)."""
    txt = open(os.path.join(folder, "caption.md"), encoding="utf-8").read()
    m = re.search(r"^#{2,3} Caption\s*\n(.*?)(?=^#{2,3} |\Z|^---)", txt, re.S | re.M)
    if not m:
        sys.exit(f"No '## Caption' section in {folder}/caption.md")
    lines = []
    for ln in m.group(1).splitlines():
        if ln.strip().startswith(("_Review", "Review note", "**Review")):
            break                       # internal notes never go into the caption
        lines.append(ln)
    return "\n".join(lines).strip()


def strip_hashtags(text):
    lines = [l for l in text.splitlines() if not re.fullmatch(r"\s*(#\w+\s*)+", l)]
    text = "\n".join(lines)
    text = re.sub(r"\s#\w+", "", text)
    return text.replace(" (link in bio)", "").strip()


def log(row):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["logged_at", "post_id", "platform", "submission_id", "status", "scheduled_time", "public_url", "error"])
        w.writerow(row)


def update_tracker(post_id, status, when):
    try:
        import warnings; warnings.simplefilter("ignore")
        from openpyxl import load_workbook
        p = os.path.join(ROOT, "tracker", "creative-tracker.xlsx")
        if os.path.exists(os.path.join(ROOT, "tracker", "~$creative-tracker.xlsx")):
            print("  ! tracker is open in Excel; status logged to tracker/blotato-log.csv only")
            return
        from openpyxl.worksheet.datavalidation import DataValidation
        wb = load_workbook(p); ws = wb["Posts"]; A = wb["Assets"]; L = wb["Lists"]
        for r in range(2, ws.max_row + 1):
            if ws.cell(row=r, column=1).value == post_id:
                ws.cell(row=r, column=10).value = status
                ws.cell(row=r, column=11).value = when
        # openpyxl drops Excel's dropdown extension on load, so rebuild the dropdowns before saving
        def ref(i):
            k = 0
            while L.cell(row=2 + k, column=i).value: k += 1
            l = L.cell(row=1, column=i).column_letter
            return f"=Lists!${l}$2:${l}${k + 1}"
        refs = {L.cell(row=1, column=i).value: ref(i) for i in range(1, L.max_column + 1) if L.cell(row=1, column=i).value}
        for sh in (A, ws): sh.data_validations.dataValidation = []
        def dv(sh, key, col):
            x = DataValidation(type="list", formula1=refs[key], allow_blank=True, showErrorMessage=True)
            sh.add_data_validation(x); x.add(f"{col}2:{col}1001")
        for k2, c in [("Vertical", "C"), ("Pillar", "D"), ("Platform", "E"), ("Format", "F"), ("Status", "J"), ("Permission status", "R")]: dv(ws, k2, c)
        for k2, c in [("Asset type", "C"), ("Vertical", "D"), ("Source", "G"), ("Permission status", "L")]: dv(A, k2, c)
        wb.calculation.fullCalcOnLoad = True
        wb.save(p)
    except Exception as e:
        print("  ! tracker not updated:", e)


# ---------------- commands ----------------
def cmd_accounts(key):
    st, res = call("GET", "/users/me/accounts", key)
    if st != 200:
        sys.exit(f"Accounts request failed ({st}): {res}")
    out = {"fetched": datetime.datetime.now().isoformat(timespec="seconds"), "accounts": []}
    for a in res.get("items", []):
        entry = {"platform": a["platform"], "accountId": a["id"], "name": a.get("fullname"), "username": a.get("username")}
        if a["platform"] in ("facebook", "linkedin"):
            s2, sub = call("GET", f"/users/me/accounts/{a['id']}/subaccounts", key)
            entry["pages"] = [{"pageId": s["id"], "name": s["name"]} for s in sub.get("items", [])] if s2 == 200 else []
        out["accounts"].append(entry)
    os.makedirs(CONFIG, exist_ok=True)
    json.dump(out, open(os.path.join(CONFIG, "accounts.json"), "w"), indent=2)
    for e in out["accounts"]:
        pages = ", ".join(f"{p['name']} ({p['pageId']})" for p in e.get("pages", []))
        print(f"{e['platform']:10} {e['username'] or e['name']}  accountId={e['accountId']}  {pages}")
    print("Saved config/accounts.json")


def build_target(platform, kind, acct, title=None):
    if platform == "instagram":
        t = {"targetType": "instagram"}
        if kind == "video": t.update({"mediaType": "reel", "shareToFeed": True})
        return t
    if platform == "facebook":
        page = (acct.get("pages") or [{}])[0].get("pageId")
        if not page: sys.exit("No Facebook Page found; run `python schedule_posts.py accounts` after connecting your Page in Blotato.")
        t = {"targetType": "facebook", "pageId": page}
        if kind == "video": t["mediaType"] = "reel"
        return t
    if platform == "linkedin":
        t = {"targetType": "linkedin"}
        page = (acct.get("pages") or [{}])[0].get("pageId")
        if page: t["pageId"] = page
        return t
    if platform == "tiktok":
        return {"targetType": "tiktok", "privacyLevel": "PUBLIC_TO_EVERYONE", "disabledComments": False, "disabledDuet": False,
                "disabledStitch": False, "isBrandedContent": False, "isYourBrand": True, "isAiGenerated": True}
    if platform == "youtube":
        return {"targetType": "youtube", "title": title or "VR2UAL 3D tour", "privacyStatus": "public",
                "shouldNotifySubscribers": True, "isMadeForKids": False, "containsSyntheticMedia": True}
    sys.exit(f"Unsupported platform {platform}")


def cmd_schedule(key):
    sched_path = os.path.join(CONFIG, "schedule.json")
    plan = json.load(open(sched_path, encoding="utf-8"))
    accounts = {} if DRY and not os.path.exists(os.path.join(CONFIG, "accounts.json")) else \
        {a["platform"]: a for a in json.load(open(os.path.join(CONFIG, "accounts.json")))["accounts"]}
    submitted = json.load(open(SUBMITTED)) if os.path.exists(SUBMITTED) else []

    for item in plan["posts"]:
        pid = item["post_id"]; folder = os.path.join(APPROVED, pid)
        if not os.path.isdir(folder):
            print(f"SKIP {pid}: not in posts/approved/ (not APPROVED yet)"); continue
        media = [os.path.join(folder, m) for m in item["media"]]
        for m in media:
            if not os.path.exists(m): sys.exit(f"{pid}: missing media {m}")
        kind = "video" if media[0].lower().endswith((".mp4", ".mov")) else "image"
        caption = caption_from_md(folder)
        print(f"\n== {pid} ({kind}, {len(media)} file(s)) at {item['scheduled_time']}")

        urls = []
        for m in media:
            if DRY:
                urls.append(f"<upload {os.path.basename(m)}>"); continue
            st, up = call("POST", "/media/uploads", key, {"filename": os.path.basename(m)})
            if st not in (200, 201): sys.exit(f"{pid}: upload URL failed ({st}): {up}")
            put_file(up["presignedUrl"], m); urls.append(up["publicUrl"])
            print("  uploaded", os.path.basename(m))

        for platform in item["platforms"]:
            acct = accounts.get(platform, {"accountId": "<run accounts>", "pages": [{"pageId": "<page id>"}]})
            text = caption if platform in ("instagram", "tiktok", "youtube") else strip_hashtags(caption)
            body = {"post": {"accountId": acct["accountId"],
                             "content": {"text": text, "mediaUrls": urls, "platform": platform},
                             "target": build_target(platform, kind, acct, item.get("youtube_title"))},
                    "scheduledTime": item["scheduled_time"]}
            if DRY:
                print(f"  [dry-run] POST /v2/posts -> {platform}")
                print("   ", json.dumps(body, ensure_ascii=False)[:900]); continue
            st, res = call("POST", "/posts", key, body)
            if st not in (200, 201):
                print(f"  FAILED {platform} ({st}): {res}"); log([datetime.datetime.now().isoformat(), pid, platform, "", "failed", item["scheduled_time"], "", str(res)[:300]]); continue
            sid = res["postSubmissionId"]; print(f"  submitted {platform}: {sid}")
            submitted.append({"post_id": pid, "platform": platform, "id": sid, "time": item["scheduled_time"]})
            # poll until scheduled / published / failed
            status, info = "in-progress", {}
            for _ in range(20):
                time.sleep(3)
                s2, info = call("GET", f"/posts/{sid}", key)
                status = info.get("status", "in-progress")
                if status in ("scheduled", "published", "failed"): break
            print(f"    status: {status} {info.get('errorMessage', '')}")
            log([datetime.datetime.now().isoformat(), pid, platform, sid, status, item["scheduled_time"], info.get("publicUrl", ""), info.get("errorMessage", "")])
            item.setdefault("_results", []).append(status)

        if not DRY:
            json.dump(submitted, open(SUBMITTED, "w"), indent=2)
            res = item.get("_results", [])
            if res and all(r in ("scheduled", "published") for r in res):
                shutil.move(folder, os.path.join(PUBLISHED, pid))
                update_tracker(pid, "Scheduled" if "scheduled" in res else "Published", item["scheduled_time"])
                print(f"  moved {pid} -> posts/published/")
    if DRY: print("\nDry run only: nothing was uploaded or scheduled.")


def cmd_status(key):
    for s in (json.load(open(SUBMITTED)) if os.path.exists(SUBMITTED) else []):
        st, info = call("GET", f"/posts/{s['id']}", key)
        print(s["post_id"], s["platform"], info.get("status"), info.get("publicUrl", ""), info.get("errorMessage", ""))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if DRY and not args:
        cmd_schedule(None); sys.exit()
    k = load_key()
    {"accounts": cmd_accounts, "status": cmd_status}.get(args[0] if args else "", cmd_schedule)(k)
