import json

mod_path = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
with open(mod_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for obj in data.get('ObjectStates', []):
    if obj.get('GUID') == 'c5cfff':
        lua = obj.get('LuaScript', '')
        lua = lua.replace('width=1300, height=320, font_size=250', 'width=1300, height=320, font_size=175')
        lua = lua.replace('label="START"', 'label="INICIAR"')
        lua = lua.replace('width=1050, height=320, font_size=250', 'width=1050, height=320, font_size=200')
        obj['LuaScript'] = lua
        print('Fixed timer button font size and START -> INICIAR!')

with open(mod_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
