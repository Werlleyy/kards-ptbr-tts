import json, os
from PIL import Image

MOD_DIR = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop'
MOD_PATH = os.path.join(MOD_DIR, '3326086280.json')
BOARDS_DIR = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\boards'
THUMB_SRC = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\thumbnail_steam_ptbr.jpg'
THUMB_DST = os.path.join(MOD_DIR, '3326086280.png')

# 1. Replace Workshop local thumbnail (3326086280.png)
im_thumb = Image.open(THUMB_SRC).convert('RGB')
im_thumb.save(THUMB_DST, 'PNG')
print('Updated Workshop thumbnail:', THUMB_DST)

# 2. Resize all 3 new boards to exact 1679x1184 (same as original board_ref.jpg)
for fname in ('board_el_alamein.jpg', 'board_stalingrad.jpg', 'board_pacific.jpg'):
    p = os.path.join(BOARDS_DIR, fname)
    im = Image.open(p).convert('RGB')
    print(f'  {fname}: {im.size} -> (1679, 1184)')
    im = im.resize((1679, 1184), Image.Resampling.LANCZOS)
    im.save(p, 'JPEG', quality=92)

# 3. Sync Transform scale of States 4, 5, 6 with main board a43862 and bump ?v=2
with open(MOD_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

for obj in data.get('ObjectStates', []):
    if obj.get('GUID') == 'a43862':
        main_tf = obj.get('Transform', {})
        print('Main board scale:', main_tf.get('scaleX'), main_tf.get('scaleY'), main_tf.get('scaleZ'))
        states = obj.get('States', {})
        for sid in ('4', '5', '6'):
            if sid in states:
                st = states[sid]
                print(f'  State {sid} old scale:', st['Transform'].get('scaleX'), st['Transform'].get('scaleY'), st['Transform'].get('scaleZ'))
                st['Transform']['scaleX'] = main_tf.get('scaleX', st['Transform']['scaleX'])
                st['Transform']['scaleY'] = main_tf.get('scaleY', st['Transform']['scaleY'])
                st['Transform']['scaleZ'] = main_tf.get('scaleZ', st['Transform']['scaleZ'])
                url = st.get('CustomImage', {}).get('ImageURL', '')
                if url and '?v=2' not in url:
                    st['CustomImage']['ImageURL'] = url.split('?')[0] + '?v=2'

with open(MOD_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print('Saved updated board scales and ?v=2 URLs!')
