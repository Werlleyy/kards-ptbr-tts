import difflib
import hashlib
import json
import os
import re
import easyocr
from PIL import Image

MOD_PATH = r"c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json"
PRANCHAS_DIR = r"C:\Users\Werlley\Downloads\KARDS_coletar_pranchas\KARDS_original_pranchas"
IMAGES_DIR = r"C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\images"
BASE_URL = "https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/images/"

img_map = {f[:-4]: f for f in os.listdir(IMAGES_DIR) if f.lower().endswith(".jpg")}
img_stems = sorted(img_map.keys())

hash_to_file = {}
for f in os.listdir(PRANCHAS_DIR):
    if "_" in f and f.endswith(".jpg"):
        h = f.split("_", 1)[1][:-4]
        hash_to_file[h] = os.path.join(PRANCHAS_DIR, f)


def norm(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower().strip()).strip("_")


def nums(s):
    return re.findall(r"\d+", s)


def find_match(text_lines):
    # Try each line and joined top/bottom candidates
    candidates = list(text_lines)
    if len(text_lines) >= 2:
        candidates.append(text_lines[0] + " " + text_lines[1])
    for cand in candidates:
        k = norm(cand)
        if not k or len(k) < 3:
            continue
        if k in img_map:
            return img_map[k]
    for cand in candidates:
        k = norm(cand)
        if not k or len(k) < 3:
            continue
        n_cand = nums(k)
        best_stem = None
        best_ratio = 0.0
        for stem in img_stems:
            if nums(stem) != n_cand:
                continue
            r = difflib.SequenceMatcher(None, k, stem).ratio()
            if r > best_ratio:
                best_ratio = r
                best_stem = stem
        if best_ratio >= 0.85 and best_stem:
            return img_map[best_stem]
    return None


with open(MOD_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

# Collect all (url, w, h, idx) needed
needed_cells = set()

def collect(obj, parent_cdeck=None):
    if isinstance(obj, dict):
        cdeck = obj.get("CustomDeck", parent_cdeck)
        if obj.get("Name") in ("Card", "CardCustom"):
            nick = obj.get("Nickname", "").strip()
            cid = obj.get("CardID")
            if not nick and cid is not None and isinstance(cdeck, dict):
                did = str(cid // 100)
                if did in cdeck:
                    dinfo = cdeck[did]
                    url = dinfo.get("FaceURL", "")
                    if "raw.githubusercontent.com" not in url:
                        w = dinfo.get("NumWidth", 1)
                        h = dinfo.get("NumHeight", 1)
                        idx = cid % 100
                        needed_cells.add((url, w, h, idx))
        for v in obj.values():
            collect(v, cdeck)
    elif isinstance(obj, list):
        for item in obj:
            collect(item, parent_cdeck)


collect(data.get("ObjectStates", []))
print(f"Unique (url, w, h, idx) cells to OCR: {len(needed_cells)}", flush=True)

reader = easyocr.Reader(["en"], gpu=False, verbose=False)
cell_to_fname = {}
by_url = {}
for url, w, h, idx in needed_cells:
    by_url.setdefault((url, w, h), []).append(idx)

for (url, w, h), indices in by_url.items():
    uhash = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    fpath = hash_to_file.get(uhash)
    if not fpath:
        continue
    im = Image.open(fpath)
    cw = im.width / w
    ch = im.height / h
    for idx in indices:
        col = idx % w
        row = idx // w
        if row >= h:
            continue
        box = (int(col * cw), int(row * ch), int((col + 1) * cw), int((row + 1) * ch))
        crop = im.crop(box)
        # Upscale small crops for better OCR
        if crop.width < 400:
            scale = 400 / crop.width
            crop = crop.resize((int(crop.width * scale), int(crop.height * scale)), Image.Resampling.LANCZOS)
        import numpy as np
        res = reader.readtext(np.array(crop), detail=0)
        fname = find_match(res)
        if fname:
            cell_to_fname[(url, idx)] = fname

print(f"OCR matched cells: {len(cell_to_fname)} / {len(needed_cells)}", flush=True)

next_deck_id = 30000
updated = 0

def apply_card(card, parent_cdeck):
    global next_deck_id, updated
    nick = card.get("Nickname", "").strip()
    if nick:
        return None
    cid = card.get("CardID")
    if cid is None:
        return None
    cdeck_self = card.get("CustomDeck", {})
    cdeck = cdeck_self or parent_cdeck
    if not isinstance(cdeck, dict):
        return None
    did = str(cid // 100)
    if did not in cdeck:
        return None
    dinfo = cdeck[did]
    url = dinfo.get("FaceURL", "")
    idx = cid % 100
    fname = cell_to_fname.get((url, idx))
    if not fname:
        return None

    new_url = BASE_URL + fname
    if dinfo.get("NumWidth", 1) == 1 and dinfo.get("NumHeight", 1) == 1 and cdeck_self:
        dinfo["FaceURL"] = new_url
        updated += 1
        return None

    new_id = next_deck_id
    next_deck_id += 1
    new_entry = dict(dinfo)
    new_entry["FaceURL"] = new_url
    new_entry["NumWidth"] = 1
    new_entry["NumHeight"] = 1
    new_cid = new_id * 100
    card["CardID"] = new_cid
    card["CustomDeck"] = {str(new_id): new_entry}
    updated += 1
    return (str(new_id), new_entry, new_cid)


def walk(obj, parent_cdeck=None):
    if isinstance(obj, dict):
        cdeck = obj.get("CustomDeck", parent_cdeck)
        if obj.get("Name") in ("Deck", "DeckCustom") and "ContainedObjects" in obj:
            new_deck_ids = []
            for child in obj["ContainedObjects"]:
                res = apply_card(child, cdeck)
                if res:
                    new_id_str, new_entry, new_cid = res
                    if "CustomDeck" in obj and isinstance(obj["CustomDeck"], dict):
                        obj["CustomDeck"][new_id_str] = new_entry
                    new_deck_ids.append(new_cid)
                else:
                    new_deck_ids.append(child.get("CardID"))
            if "DeckIDs" in obj:
                obj["DeckIDs"] = new_deck_ids
        elif obj.get("Name") in ("Card", "CardCustom"):
            apply_card(obj, parent_cdeck)
        for v in obj.values():
            walk(v, cdeck)
    elif isinstance(obj, list):
        for item in obj:
            walk(item, parent_cdeck)


walk(data.get("ObjectStates", []))
with open(MOD_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Updated cards via OCR: {updated}", flush=True)
