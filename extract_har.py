import base64
import io
import json
import os
import urllib.request
from PIL import Image

HAR_PATH = r"c:\Users\Werlley\Documents\www.kards.com.har"
IMAGES_DIR = r"C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\images"

existing = {f[:-4] for f in os.listdir(IMAGES_DIR) if f.lower().endswith(".jpg")}

with open(HAR_PATH, "r", encoding="utf-8", errors="replace") as f:
    har = json.load(f)

targets = {}
for e in har.get("log", {}).get("entries", []):
    url = e.get("request", {}).get("url", "")
    if "/images/card/" in url and "/pt-BR/" in url:
        fname = url.split("/")[-1].split("?")[0]
        stem = fname.rsplit(".", 1)[0]
        if stem not in existing and stem not in targets:
            content = e.get("response", {}).get("content", {})
            targets[stem] = (url, content.get("text", ""), content.get("encoding", ""))

print(f"New images to process: {len(targets)}", flush=True)

ok = 0
fail = 0
for stem, (url, text, enc) in targets.items():
    out_path = os.path.join(IMAGES_DIR, stem + ".jpg")
    try:
        if text and enc == "base64":
            raw = base64.b64decode(text)
        else:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                raw = resp.read()
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.save(out_path, "JPEG", quality=90)
        ok += 1
    except Exception as ex:
        fail += 1
        if fail <= 5:
            print(f"Fail {stem}: {ex}", flush=True)

print(f"Done! Converted: {ok}, Failed: {fail}", flush=True)
