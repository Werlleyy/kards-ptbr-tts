import copy, json, os, shutil

BOARDS_DIR = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\boards'
os.makedirs(BOARDS_DIR, exist_ok=True)

files_to_copy = [
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\el_alamein_playmat_board_1797358278254.jpg', 'board_el_alamein.jpg', 'El Alamein (Deserto)'),
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\stalingrad_winter_board_v2_1797358328035.jpg', 'board_stalingrad.jpg', 'Stalingrado (Neve)'),
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\pacific_theater_board_final_1797358473470.jpg', 'board_pacific.jpg', 'Pacífico (Naval)'),
]

for src, dst_name, _ in files_to_copy:
    shutil.copy2(src, os.path.join(BOARDS_DIR, dst_name))

MOD_PATH = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
BASE_BOARD_URL = 'https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/boards/'

with open(MOD_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

for obj in data.get('ObjectStates', []):
    if obj.get('GUID') == 'a43862':
        states = obj.setdefault('States', {})
        # Pick an existing state as template (e.g. '2')
        template = copy.deepcopy(states.get('2') or next(iter(states.values())))
        next_key = max(int(k) for k in states.keys()) + 1 if states else 2
        # Note: in TTS, current board is State 1 or 3 depending on existing keys.
        # Existing keys were ['1', '2'], meaning active object is State 3! So new states start at 4, 5, 6.
        used_keys = {int(k) for k in states.keys()}
        cur_id = 1
        while cur_id in used_keys:
            cur_id += 1
        # cur_id is the active state's index (3), so new states start at cur_id + 1 (4, 5, 6)
        start_id = cur_id + 1
        for i, (_, dst_name, label) in enumerate(files_to_copy):
            sid = str(start_id + i)
            st = copy.deepcopy(template)
            st['GUID'] = f'brd{start_id + i}pt'
            st['Nickname'] = label
            if 'CustomImage' in st:
                st['CustomImage']['ImageURL'] = BASE_BOARD_URL + dst_name
            states[sid] = st
        print('Updated Custom_Board states:', list(states.keys()))

with open(MOD_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
