"""Step 3: send every page to the Gemini Batch API in one go.

    python submit_batch.py                 all 149 pages
    python submit_batch.py 2 5 37          only these pages (for redos)
    python submit_batch.py --failed        only pages listed in failed.txt
"""
import json
import sys

from google.genai import types

from common import HERE, MODEL, cast_images, client, rest_config

pages = json.loads((HERE / "prompts.json").read_text(encoding="utf-8"))
args = sys.argv[1:]
if args == ["--failed"]:
    wanted = {int(x) for x in (HERE / "failed.txt").read_text().split()}
    pages = [p for p in pages if p["page"] in wanted]
elif args:
    wanted = {int(x) for x in args}
    pages = [p for p in pages if p["page"] in wanted]

if not pages:
    raise SystemExit("No pages to send.")

cl = client()
print("Uploading cast sheets...")
cast = cast_images(cl)

jsonl = HERE / "batch_requests.jsonl"
with jsonl.open("w", encoding="utf-8") as f:
    for p in pages:
        line = {
            "key": f"page-{p['page']:03d}",
            "request": {
                "contents": [{"role": "user", "parts": [{"text": p["prompt"]}, *cast]}],
                "generationConfig": rest_config(p["aspect"]),
            },
        }
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
print(f"Wrote {len(pages)} requests to {jsonl.name}")

uploaded = cl.files.upload(
    file=str(jsonl),
    config=types.UploadFileConfig(display_name="platypus-patrol-pages", mime_type="jsonl"),
)
job = cl.batches.create(model=MODEL, src=uploaded.name, config={"display_name": "platypus-patrol-pages"})

(HERE / "batch_job.json").write_text(json.dumps({"name": job.name, "pages": [p["page"] for p in pages]}))
print(f"\nBatch sent: {job.name}")
print("It can take up to 24 hours (often much less).")
print("Check on it any time with: python fetch_batch.py")
