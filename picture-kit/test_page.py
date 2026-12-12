"""Step 2 (optional but recommended): try one page before sending the whole batch.

    python test_page.py 2      makes page 2 (the tram, with the 1976 badge)
"""
import json
import sys

from common import HERE, PICTURES_DIR, cast_parts_for_sdk, client, ext_for, generate_one

page = int(sys.argv[1]) if len(sys.argv) > 1 else 2
item = next(p for p in json.loads((HERE / "prompts.json").read_text(encoding="utf-8")) if p["page"] == page)
PICTURES_DIR.mkdir(exist_ok=True)

print(f"Making page {page}: {item['caption'][:80]}...")
data, mime = generate_one(client(), [item["prompt"], *cast_parts_for_sdk()], item["aspect"])
out = PICTURES_DIR / f"test-page-{page:03d}{ext_for(mime)}"
out.write_bytes(data)
print(f"Saved {out.relative_to(HERE)}")
