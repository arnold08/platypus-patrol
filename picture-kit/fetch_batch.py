"""Step 4: check the batch and download the pictures when it's done.

    python fetch_batch.py          checks once
    python fetch_batch.py --wait   checks every minute until it's finished
"""
import base64
import json
import sys
import time

from common import HERE, PICTURES_DIR, client, ext_for

DONE = {"JOB_STATE_SUCCEEDED", "JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED"}

info = json.loads((HERE / "batch_job.json").read_text())
cl = client()

while True:
    job = cl.batches.get(name=info["name"])
    state = job.state.name
    print(f"{time.strftime('%H:%M')}  {state}")
    if state in DONE or "--wait" not in sys.argv:
        break
    time.sleep(60)

if state != "JOB_STATE_SUCCEEDED":
    if state not in DONE:
        print("Not finished yet. Run this again later, or use --wait.")
    else:
        print("The batch did not succeed. Run submit_batch.py again to retry.")
    raise SystemExit

raw = cl.files.download(file=job.dest.file_name).decode("utf-8")
PICTURES_DIR.mkdir(exist_ok=True)
saved, failed = [], []
for line in raw.splitlines():
    if not line.strip():
        continue
    row = json.loads(line)
    key = row.get("key", "")
    page = int(key.split("-")[-1]) if key else None
    got = False
    for cand in (row.get("response") or {}).get("candidates", []):
        for part in (cand.get("content") or {}).get("parts", []):
            blob = part.get("inlineData") or part.get("inline_data")
            if blob and blob.get("data"):
                mime = blob.get("mimeType") or blob.get("mime_type")
                (PICTURES_DIR / f"page-{page:03d}{ext_for(mime)}").write_bytes(base64.b64decode(blob["data"]))
                got = True
                break
        if got:
            break
    (saved if got else failed).append(page)

(HERE / "failed.txt").write_text(" ".join(str(p) for p in sorted(failed)))
print(f"\nSaved {len(saved)} pictures in the pictures folder.")
if failed:
    print(f"{len(failed)} pages came back without a picture: {sorted(failed)}")
    print("Retry just those with: python submit_batch.py --failed")
