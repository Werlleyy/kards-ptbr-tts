import json, os, difflib

kards1_path = r'C:\Users\Werlley\Documents\My Games\Tabletop Simulator\Saves\TS_Save_1.json'
images_dir = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\images'
stems = sorted(f[:-4] for f in os.listdir(images_dir) if f.lower().endswith('.jpg'))

with open(kards1_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for o in data.get('ObjectStates', []):
    if o.get('GUID') == '8a43ed':
        print('German Starter Transform:', o.get('Transform'))

candidates = [
    'panfilovs_division', 'abcd_encirclement', 'zhukov', '7th_infantry_regiment',
    'red_dawn', '33rd_recon', 'bloody_sickle', 'patriotic_appeal', 'winter_warfare',
    '845th_rifles', 't80', 'line_of_engagement', 'rising_sun_division', 't35',
    '52nd_rifles', 'escort_group', '172nd_rifles', 'armored_train_ob3',
    'island_defense', 'five_year_plan', 'fierce_battle', 'winter_offensive',
    '34th_guards_division',
    'arado_ar_196', 'counter_battery_fire', 'alamo_scouts', 'air_defense',
    'brandenburgers', 'undercover', '142nd_infantry_regiment', 'the_war_machine',
    'm3a1_satan', 'm16_half_track', 'humiliate', 'calliope', 'seahawk',
    '580_infantry_regiment', 'thunderbird', '41st_infantry_regiment', '113_schtzen',
    'aztec_eagles', 'war_bonds', 'henschel_hs_129', '90_grenadiers', 'naval_battle',
    'napalm', 'code_talkers',
    'tank_wedge', 'rout', 'invasion', 'heinkel_he_115', '36_kradschtzen',
    'mobile_defense', 'the_pact_widens', '211th_basargino', 'sd_kfz_232_6_rad',
    '957_volksgrenadier', 'panzer_iiif', '115_panzergrenadier', '39_panzergrenadier',
    '573rd_rifles', 'panzer_38t', 'h39_swg', '654th_rifles', '163rd_rifles',
    'tatra_division', 'tupolev_tb3',
    'ravage', 'welsh_guards', 't17e1_staghound', 'intervention', 'dingo',
    'hold_the_gap', 'm3a3_honey', 'entrenchment', 'raf_ground_crew', 'nzans',
    'convoy_hx_175', 'shadow_plan', 'essex_regiment', 'auckland_rifles',
    'spitfire_mk_iia', 'seafire_mk_xv', 'y_service', 'daring_sixth',
    'spitfire_mk_v_pl', 'spitfire_mk_v',
    '7th_recon', 'tactical_maneuver', 'type_94_tk', '18_infantry_regiment',
    'mortal_duty', 'expansion', 'ijn_mikura', 'battleship_row', 'n1k1_kyofu',
    'overwhelm', 'raiding_group', 'old_hares', 'ijn_shirakumo', 'fierce_assault',
    '2nd_raiding_brigade', 'last_rites', 'takasago_demons', 'heinkel_he_219'
]

missing = []
for c in candidates:
    if c not in stems:
        close = difflib.get_close_matches(c, stems, n=2, cutoff=0.6)
        missing.append((c, close))

print(f'Checked {len(candidates)} unique card stems, missing exact: {len(missing)}')
for c, cl in missing:
    print(f'  {c} -> {cl}')
