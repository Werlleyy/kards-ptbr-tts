import json, os

KARDS1_PATH = r'C:\Users\Werlley\Documents\My Games\Tabletop Simulator\Saves\TS_Save_1.json'
MOD_PATH = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
IMAGES_DIR = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\images'
BASE_URL = 'https://raw.githubusercontent.com/Werlleyy/kards-ptbr-tts/main/images/'

stems = {f[:-4] for f in os.listdir(IMAGES_DIR) if f.lower().endswith('.jpg')}

with open(KARDS1_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

cover_urls = {}
cover_guids = {'8c6fda', '9fa144', 'ab64f4', '3a6fba', '117ae2'}
def find_covers(obj):
    if isinstance(obj, dict):
        g = obj.get('GUID', '')
        if g in cover_guids:
            cdeck = obj.get('CustomDeck', {})
            if cdeck:
                cover_urls[g] = next(iter(cdeck.values())).get('FaceURL', '')
        for v in obj.values():
            find_covers(v)
    elif isinstance(obj, list):
        for item in obj:
            find_covers(item)

find_covers(data.get('ObjectStates', []))
print('Found cover URLs:', len(cover_urls), list(cover_urls.keys()))

decks_spec = [
    ('O QUE NÃO TE MATA', '8c6fda', 4.56, [
        ('panfilovs_division', 2), ('abcd_encirclement', 3), ('zhukov', 1),
        ('7th_infantry_regiment', 1), ('red_dawn', 1), ('33rd_recon', 2),
        ('bloody_sickle', 2), ('patriotic_appeal', 2), ('winter_warfare', 3),
        ('845th_rifles', 1), ('t80', 1), ('line_of_engagement', 1),
        ('sunrise_division', 1), ('t35', 2), ('52nd_rifle_regiment', 4),
        ('escort_group', 2), ('172nd_rifle_regiment', 2), ('ob3_armored_train', 1),
        ('island_defense', 1), ('five_year_plan', 1), ('winter_offensive', 1),
        ('34th_guards', 3),
    ]),
    ('TROCO', '9fa144', 2.21, [
        ('arado_ar_196', 1), ('alamo_scouts', 2), ('air_defense', 1),
        ('brandenburgers', 2), ('covert_operation', 2), ('142nd_infantry_regiment', 2),
        ('the_war_machine', 3), ('m3a1_satan', 3), ('m16_halftrack', 1),
        ('humble', 1), ('calliope', 1), ('seahawk', 1),
        ('580_infantry_regiment', 2), ('thunderbird', 1), ('41st_infantry_regiment', 2),
        ('113_schtzen', 3), ('aztec_eagles', 1), ('war_bonds', 2),
        ('henschel_hs_129', 2), ('90_grenadier', 1), ('naval_battle', 1),
        ('napalm', 1), ('code_talkers', 1),
    ]),
    ('CORONEL REUNIDO', 'ab64f4', -0.16, [
        ('tank_wedge', 1), ('rout', 2), ('invasion', 3),
        ('line_of_engagement', 1), ('heinkel_he_115', 1), ('36_kradschtzen', 1),
        ('mobile_defense', 2), ('the_pact_expands', 2), ('211th_basargino', 3),
        ('sd_kfz_2326_rad', 3), ('957_volksgrenadier', 3), ('panzer_iiif', 1),
        ('115_panzergrenadier', 2), ('39_panzergrenadier', 2), ('573rd_rifles', 2),
        ('panzer_38t', 3), ('h39_swg', 2), ('654th_rifles', 2),
        ('163rd_rifles', 1), ('tatra_division', 1), ('tupolev_tb3', 1),
    ]),
    ('UM ASSASSINATO DE SPITFIRES', '3a6fba', -2.51, [
        ('welsh_guards', 2), ('t17e1_staghound', 2), ('intervention', 2),
        ('dingo', 3), ('defend_the_pass', 1), ('m3a3_honey', 2),
        ('entrenched', 1), ('raf_ground_crew', 2), ('nzans', 2),
        ('convoy_hx_175', 3), ('shadow_scheme', 3), ('essex_regiment', 3),
        ('spitfire_mk_iia', 1), ('seafire_mk_xv', 2), ('y_service', 1),
        ('saucy_sixth', 2), ('spitfire_mk_v_pl', 1), ('spitfire_mk_v', 4),
    ]),
    ('70º Regimento de Infantaria otk', '117ae2', -4.88, [
        ('7th_recon', 3), ('tactical_maneuvers', 3), ('type_94_tk', 3),
        ('18_infantry_regiment', 3), ('deadly_duty', 2), ('expansion', 2),
        ('ijn_mikura', 2), ('battleship_row', 2), ('n1k1_kyofu', 2),
        ('overwhelming_force', 2), ('raiding_group', 2), ('old_hares', 2),
        ('ijn_shirakumo', 2), ('ferocious_assault', 1), ('580_infantry_regiment', 2),
        ('2nd_raiding_brigade', 1), ('last_rites', 1), ('escort_group', 1),
        ('henschel_hs_129', 1), ('heinkel_he_219', 1),
    ]),
]

next_did = 90000
for d_idx, (deck_name, cov_guid, z_pos, card_list) in enumerate(decks_spec):
    back_url = cover_urls.get(cov_guid, '')
    contained = []
    deck_ids = []
    custom_deck = {}
    c_counter = 0
    for stem, qty in card_list:
        if stem not in stems:
            print(f'WARNING: missing stem {stem} in {deck_name}')
            continue
        for _ in range(qty):
            did = next_did
            next_did += 1
            cid = did * 100
            entry = {
                'FaceURL': BASE_URL + stem + '.jpg',
                'BackURL': back_url,
                'NumWidth': 1,
                'NumHeight': 1,
                'BackIsHidden': True,
                'UniqueBack': False,
                'Type': 0
            }
            custom_deck[str(did)] = entry
            deck_ids.append(cid)
            contained.append({
                'GUID': f'custom5_{d_idx}_{c_counter:02d}',
                'Name': 'Card',
                'Transform': {
                    'posX': 22.33, 'posY': 1.17, 'posZ': z_pos,
                    'rotX': 0.0, 'rotY': 269.9859, 'rotZ': 180.0,
                    'scaleX': 1.0, 'scaleY': 1.0, 'scaleZ': 1.0
                },
                'Nickname': stem.replace('_', ' ').upper(),
                'Description': '',
                'GMNotes': '',
                'ColorDiffuse': {'r': 0.713235259, 'g': 0.713235259, 'b': 0.713235259},
                'Locked': False,
                'Grid': True,
                'Snap': True,
                'IgnoreFoW': False,
                'MeasureMovement': False,
                'DragSelectable': True,
                'Autoraise': True,
                'Sticky': True,
                'Tooltip': True,
                'GridProjection': False,
                'HideWhenFaceDown': True,
                'Hands': True,
                'CardID': cid,
                'SidewaysCard': False,
                'CustomDeck': {str(did): entry},
                'LuaScript': '',
                'LuaScriptState': '',
                'XmlUI': ''
            })
            c_counter += 1

    deck_obj = {
        'GUID': f'custom_deck_5_{d_idx}',
        'Name': 'Deck',
        'Transform': {
            'posX': 22.33, 'posY': 1.17, 'posZ': z_pos,
            'rotX': 0.0, 'rotY': 269.9859, 'rotZ': 180.0,
            'scaleX': 1.0, 'scaleY': 1.0, 'scaleZ': 1.0
        },
        'Nickname': deck_name,
        'Description': f'{len(contained)} cartas em PT-BR',
        'GMNotes': '',
        'ColorDiffuse': {'r': 1.0, 'g': 1.0, 'b': 1.0},
        'Locked': False,
        'Grid': True,
        'Snap': True,
        'IgnoreFoW': False,
        'MeasureMovement': False,
        'DragSelectable': True,
        'Autoraise': True,
        'Sticky': True,
        'Tooltip': True,
        'GridProjection': False,
        'HideWhenFaceDown': True,
        'Hands': False,
        'SidewaysCard': False,
        'DeckIDs': deck_ids,
        'CustomDeck': custom_deck,
        'LuaScript': '',
        'LuaScriptState': '',
        'XmlUI': '',
        'ContainedObjects': contained
    }
    data['ObjectStates'].append(deck_obj)
    print(f'Added {deck_name}: {len(contained)} cards (cover {cov_guid})')

with open(MOD_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print('Saved to', MOD_PATH)
