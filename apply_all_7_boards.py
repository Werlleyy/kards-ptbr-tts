import copy, json, os
from PIL import Image

BOARDS_DIR = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\boards'
MOD_PATH = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
BASE_URL = 'https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/boards/'

new_boards = [
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\board_normandy_dday_v2_1797376056922.jpg', 'board_normandy.jpg'),
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\driel_market_garden_board_v2_1797376041143.jpg', 'board_market_garden.jpg'),
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\paris_1944_kards_board_final_1797376143829.jpg', 'board_paris.jpg'),
    (r'C:\Users\Werlley\.gemini\antigravity\brain\5791ba10-e9ad-4cfc-84c9-78a2d9e796a0\monte_castello_feb_board_1797376016244.jpg', 'board_monte_castelo.jpg'),
]

for src, dst_name in new_boards:
    Image.open(src).convert('RGB').resize((1679, 1184), Image.Resampling.LANCZOS).save(
        os.path.join(BOARDS_DIR, dst_name), 'JPEG', quality=92
    )

with open(MOD_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

for obj in data.get('ObjectStates', []):
    if obj.get('GUID') == 'a43862':
        # Active board (State 3) -> Paris (1944)
        obj['Nickname'] = 'Paris (1944)'
        obj['CustomImage']['ImageURL'] = BASE_URL + 'board_paris.jpg'
        states = obj.get('States', {})
        # State 1 -> Normandia
        if '1' in states:
            states['1']['Nickname'] = 'Normandia (Dia D)'
            states['1']['CustomImage']['ImageURL'] = BASE_URL + 'board_normandy.jpg'
        # State 2 -> Market Garden (Driel)
        if '2' in states:
            states['2']['Nickname'] = 'Market Garden (Driel)'
            states['2']['CustomImage']['ImageURL'] = BASE_URL + 'board_market_garden.jpg'
        # State 7 -> Monte Castelo (FEB)
        template = copy.deepcopy(states.get('6') or states.get('2'))
        template['GUID'] = 'brd7pt'
        template['Nickname'] = 'Monte Castelo (FEB)'
        template['CustomImage']['ImageURL'] = BASE_URL + 'board_monte_castelo.jpg'
        states['7'] = template
        print('All 7 board states configured:', sorted(states.keys(), key=int))

with open(MOD_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
