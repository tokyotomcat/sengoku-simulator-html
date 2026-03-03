import json

from map_data.kinai import MAPS_KINAI
from map_data.tokai import MAPS_TOKAI
from map_data.tosan import MAPS_TOSAN
from map_data.hokuriku import MAPS_HOKURIKU
from map_data.sanin import MAPS_SANIN
from map_data.sanyo import MAPS_SANYO
from map_data.nankai import MAPS_NANKAI
from map_data.saikai import MAPS_SAIKAI

PROVINCES_68 = [
    "山城", "大和", "河内", "和泉", "摂津", "伊賀", "伊勢", "志摩", "尾張", "三河",
    "遠江", "駿河", "伊豆", "甲斐", "相模", "武蔵", "安房", "上総", "下総", "常陸",
    "近江", "美濃", "飛騨", "信濃", "上野", "下野", "陸奥", "出羽", "若狭", "越前",
    "加賀", "能登", "越中", "越後", "佐渡", "丹波", "丹後", "但馬", "因幡", "伯耆",
    "出雲", "石見", "隠岐", "播磨", "美作", "備前", "備中", "備後", "安芸", "周防",
    "長門", "紀伊", "淡路", "阿波", "讃岐", "伊予", "土佐", "豊前", "豊後", "筑前",
    "筑後", "肥前", "肥後", "日向", "大隅", "薩摩", "壱岐", "対馬"
]

ALL_MAPS_DICT = {}
ALL_MAPS_DICT.update(MAPS_KINAI)
ALL_MAPS_DICT.update(MAPS_TOKAI)
ALL_MAPS_DICT.update(MAPS_TOSAN)
ALL_MAPS_DICT.update(MAPS_HOKURIKU)
ALL_MAPS_DICT.update(MAPS_SANIN)
ALL_MAPS_DICT.update(MAPS_SANYO)
ALL_MAPS_DICT.update(MAPS_NANKAI)
ALL_MAPS_DICT.update(MAPS_SAIKAI)

if __name__ == "__main__":
    final_maps = {}
    missing = []
    
    for i, name in enumerate(PROVINCES_68):
        if name in ALL_MAPS_DICT:
            # Enforce uniform line length (padding with void `_`) if arrays are ragged
            # Actually, standardizing length within each map
            raw_map = ALL_MAPS_DICT[name]
            max_len = max(len(row) for row in raw_map)
            padded_map = [row.ljust(max_len, '_') for row in raw_map]
            final_maps[i] = padded_map
        else:
            missing.append(name)
            # Failsafe fallback
            final_maps[i] = ["PPPP", "PCPW", "PwwP", "PPPP"]
            
    if missing:
        print(f"WARNING: The following {len(missing)} provinces are missing custom maps: {missing}")
    else:
        print("All 68 provinces mapped successfully.")

    js_code = f"const TACTICAL_MAPS = {json.dumps(final_maps, indent=4)};\n"
    js_code += "if (typeof module !== 'undefined' && module.exports) { module.exports = TACTICAL_MAPS; }\n"

    with open('tactical_maps.js', 'w', encoding='utf-8') as f:
        f.write(js_code)

    print("tactical_maps.js has been generated completely randomly-free.")
