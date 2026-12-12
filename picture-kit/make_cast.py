"""Step 1: make the three cast sheets (and redo any you don't like).

    python make_cast.py            makes all three
    python make_cast.py cast2      remakes only cast2
"""
import json
import sys

from common import CAST_DIR, HERE, client, ext_for, generate_one

cast = json.loads((HERE / "cast_prompts.json").read_text(encoding="utf-8"))
wanted = sys.argv[1:] or [c["name"] for c in cast]
CAST_DIR.mkdir(exist_ok=True)
cl = client()

for c in cast:
    if c["name"] not in wanted:
        continue
    print(f"Making {c['name']}...")
    data, mime = generate_one(cl, c["prompt"], c["aspect"])
    for old in CAST_DIR.glob(c["name"] + ".*"):
        old.unlink()
    out = CAST_DIR / (c["name"] + ext_for(mime))
    out.write_bytes(data)
    print(f"  saved {out.relative_to(HERE)}")

print("\nOpen the cast folder and check the sheets. Remake any with: python make_cast.py cast1")
