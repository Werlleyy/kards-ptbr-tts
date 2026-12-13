import json

kards1_path = r'C:\Users\Werlley\Documents\My Games\Tabletop Simulator\Saves\TS_Save_1.json'
with open(kards1_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

cover_guids = {'8c6fda', '9fa144', 'ab64f4', '3a6fba', '117ae2'}

def find_objs(obj):
    if isinstance(obj, dict):
        g = obj.get('GUID', '')
        nick = obj.get('Nickname', '')
        if g in cover_guids or 'starter' in nick.lower():
            t = obj.get('Transform', {})
            cdeck = obj.get('CustomDeck', {})
            burl = ''
            furl = ''
            if cdeck:
                first = next(iter(cdeck.values()))
                burl = first.get('BackURL', '')
                furl = first.get('FaceURL', '')
            print(f"GUID={g} | Name={obj.get('Name')} | nick={repr(nick)} | x={t.get('posX'):.2f} y={t.get('posY'):.2f} z={t.get('posZ'):.2f} | FaceURL={furl} | BackURL={burl}")
        for v in obj.values():
            find_objs(v)
    elif isinstance(obj, list):
        for item in obj:
            find_objs(item)

find_objs(data.get('ObjectStates', []))
