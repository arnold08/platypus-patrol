"""Shared settings and helpers for the Platypus Patrol picture kit."""
import json
import pathlib

from google import genai
from google.genai import types

# The image model to use. If Google renames it, change this one line.
# Other options: "gemini-3.1-flash-image" (Nano Banana 2), "gemini-3-pro-image" (Nano Banana Pro).
MODEL = "gemini-nano-banana-2.1"

HERE = pathlib.Path(__file__).parent
CAST_DIR = HERE / "cast"
PICTURES_DIR = HERE / "pictures"
SETTINGS = HERE / "settings_found.json"

# Ways the API has accepted an aspect ratio over time. The first one that
# works is remembered in settings_found.json and reused for the batch.
VARIANTS = [
    ("image_config",
     lambda a: {"image_config": {"aspect_ratio": a}},
     lambda a: {"imageConfig": {"aspectRatio": a}}),
    ("response_format",
     lambda a: {"response_format": {"image": {"aspect_ratio": a}}},
     lambda a: {"responseFormat": {"image": {"aspectRatio": a}}}),
    ("prompt_only",  # last resort: the aspect ratio is already written in each prompt
     lambda a: {},
     lambda a: {}),
]


def client():
    # Reads your key from the GEMINI_API_KEY environment variable.
    return genai.Client()


def image_parts(response):
    """Yield (bytes, mime_type) for every image in an SDK response."""
    for cand in response.candidates or []:
        for part in (cand.content.parts if cand.content else []) or []:
            if getattr(part, "inline_data", None) and part.inline_data.data:
                yield part.inline_data.data, part.inline_data.mime_type or "image/png"


def ext_for(mime):
    return ".jpg" if "jpeg" in (mime or "") else ".png"


def generate_one(cl, contents, aspect):
    """Generate one image, finding a config the API accepts. Returns (bytes, mime)."""
    known = json.loads(SETTINGS.read_text())["variant"] if SETTINGS.exists() else None
    order = [v for v in VARIANTS if v[0] == known] + [v for v in VARIANTS if v[0] != known]
    last_error = None
    for name, sdk_cfg, _ in order:
        try:
            cfg = {"response_modalities": ["TEXT", "IMAGE"], **sdk_cfg(aspect)}
            resp = cl.models.generate_content(model=MODEL, contents=contents, config=cfg)
            for data, mime in image_parts(resp):
                SETTINGS.write_text(json.dumps({"variant": name}))
                return data, mime
            last_error = "the reply had no image in it"
        except Exception as e:  # unknown field, bad value, etc.
            last_error = e
    raise RuntimeError(f"Could not get an image: {last_error}")


def rest_config(aspect):
    """generationConfig for the batch file, using the variant that worked."""
    known = json.loads(SETTINGS.read_text())["variant"] if SETTINGS.exists() else "image_config"
    rest = next(v[2] for v in VARIANTS if v[0] == known)
    return {"responseModalities": ["TEXT", "IMAGE"], **rest(aspect)}


def cast_images(cl):
    """Upload the three cast sheets and return file parts for the batch requests."""
    parts = []
    for name in ("cast1", "cast2", "cast3"):
        path = next((p for p in CAST_DIR.glob(name + ".*")), None)
        if not path:
            raise SystemExit(f"Missing cast sheet: cast/{name}.png. Run make_cast.py first.")
        f = cl.files.upload(file=str(path))
        parts.append({"file_data": {"file_uri": f.uri, "mime_type": f.mime_type}})
    return parts


def cast_parts_for_sdk():
    """The cast sheets as SDK parts, for single test requests."""
    parts = []
    for name in ("cast1", "cast2", "cast3"):
        path = next((p for p in CAST_DIR.glob(name + ".*")), None)
        if path:
            mime = "image/jpeg" if path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
            parts.append(types.Part.from_bytes(data=path.read_bytes(), mime_type=mime))
    return parts
