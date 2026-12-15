import json
import cv2
import numpy as np
from PIL import Image

# 1. Save edited Stalingrad board at 1679x1184
st_src = r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\board_stalingrad_edited_1797360583245.jpg'
st_dst = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\boards\board_stalingrad.jpg'
Image.open(st_src).convert('RGB').resize((1679, 1184), Image.Resampling.LANCZOS).save(st_dst, 'JPEG', quality=92)

# 2. Clean bottom-left compass/box and top-right box on board_el_alamein.jpg using OpenCV inpainting + parchment texture
el_path = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\boards\board_el_alamein.jpg'
img = cv2.imread(el_path)
h, w = img.shape[:2]

# Create mask covering the bottom-left compass+striped box and top-right striped box
mask = np.zeros((h, w), dtype=np.uint8)
# Bottom-left slot area: below left DESCARTE (approx x: 60..280, y: 785..1075)
mask[int(h * 0.66):int(h * 0.91), int(w * 0.035):int(w * 0.168)] = 255
# Top-right slot area: above right DESCARTE (approx x: 1395..1618, y: 120..395)
mask[int(h * 0.10):int(h * 0.34), int(w * 0.832):int(w * 0.962)] = 255

cleaned = cv2.inpaint(img, mask, 15, cv2.INPAINT_TELEA)
# Slight blur only inside masked regions to keep parchment texture smooth
blurred = cv2.GaussianBlur(cleaned, (9, 9), 0)
cleaned = np.where(mask[:, :, None] == 255, blurred, img)
cv2.imwrite(el_path, cleaned, [int(cv2.IMWRITE_JPEG_QUALITY), 92])

# 3. Bump ?v=3 for States 4 and 5 in 3326086280.json
mod_path = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
with open(mod_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for obj in data.get('ObjectStates', []):
    if obj.get('GUID') == 'a43862':
        states = obj.get('States', {})
        if '4' in states:
            states['4']['CustomImage']['ImageURL'] = 'https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/boards/board_el_alamein.jpg?v=3'
        if '5' in states:
            states['5']['CustomImage']['ImageURL'] = 'https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/boards/board_stalingrad.jpg?v=3'

with open(mod_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print('Cleaned both Stalingrad and El Alamein boards and bumped to ?v=3!')
