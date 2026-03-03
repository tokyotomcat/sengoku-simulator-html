import json
import random

provinces = [
    "山城", "大和", "河内", "和泉", "摂津", "伊賀", "伊勢", "志摩", "尾張", "三河",
    "遠江", "駿河", "伊豆", "甲斐", "相模", "武蔵", "安房", "上総", "下総", "常陸",
    "近江", "美濃", "飛騨", "信濃", "上野", "下野", "陸奥", "出羽", "若狭", "越前",
    "加賀", "能登", "越中", "越後", "佐渡", "丹波", "丹後", "但馬", "因幡", "伯耆",
    "出雲", "石見", "隠岐", "播磨", "美作", "備前", "備中", "備後", "安芸", "周防",
    "長門", "紀伊", "淡路", "阿波", "讃岐", "伊予", "土佐", "豊前", "豊後", "筑前",
    "筑後", "肥前", "肥後", "日向", "大隅", "薩摩", "壱岐", "対馬"
]

# Historical base values (approximate Koku in 10,000s, aka 'power')
# Source: Taiko Kenchi estimates roughly scaled for 1555 balance
base_power = {
    "山城": 23, "大和": 45, "河内": 24, "和泉": 14, "摂津": 36, "伊賀": 10, "伊勢": 57, "志摩": 2, "尾張": 57, "三河": 29,
    "遠江": 26, "駿河": 15, "伊豆": 7, "甲斐": 23, "相模": 19, "武蔵": 67, "安房": 9, "上総": 38, "下総": 39, "常陸": 55,
    "近江": 78, "美濃": 54, "飛騨": 4, "信濃": 41, "上野": 50, "下野": 37, "陸奥": 167, "出羽": 32, "若狭": 8, "越前": 50,
    "加賀": 35, "能登": 21, "越中": 38, "越後": 39, "佐渡": 2, "丹波": 26, "丹後": 11, "但馬": 11, "因幡": 9, "伯耆": 11,
    "出雲": 18, "石見": 11, "隠岐": 1, "播磨": 36, "美作": 19, "備前": 24, "備中": 18, "備後": 19, "安芸": 19, "周防": 17,
    "長門": 13, "紀伊": 26, "淡路": 4, "阿波": 18, "讃岐": 13, "伊予": 37, "土佐": 10, "豊前": 14, "豊後": 42, "筑前": 33,
    "筑後": 26, "肥前": 35, "肥後": 33, "日向": 12, "大隅": 17, "薩摩": 28, "壱岐": 1, "対馬": 1
}

# Commerce centers
high_commerce = ["山城", "摂津", "和泉", "尾張", "筑前", "肥前", "駿河", "武蔵", "相模"]
gold_silver_mines = ["甲斐", "佐渡", "石見", "但馬", "駿河", "陸奥"]

# Terrain Definitions
# 山地 = Mountains (common in Chubu/Tohoku)
# 河川 = Rivers (Tone, Shinano, Yodo, etc.)
# 要害 = Strongholds/Naturally fortified (e.g. Odawara/Sagami, Kasugayama/Echigo)
# 平地 = Plains (Nobi, Kanto, Kinai plains)
river_provinces = ["摂津", "尾張", "美濃", "信濃", "越後", "武蔵", "下総", "常陸", "紀伊", "阿波"]
stronghold_provinces = ["相模", "甲斐", "越前", "駿河", "大和", "和泉", "播磨", "安芸", "薩摩", "陸奥"]
mountain_provinces = ["伊賀", "飛騨", "上野", "出羽", "但馬", "因幡", "伯耆", "出雲", "石見", "隠岐", "美作", "備中", "備後", "土佐", "日向", "大隅", "佐渡", "対馬", "壱岐", "志摩"]

stats_map = {}
for i, name in enumerate(provinces):
    power = base_power.get(name, 20)
    
    # Commerce base is usually proportional to power but skewed by urban/port centers
    commerce = int(power * 0.8) + random.randint(-5, 5)
    if name in high_commerce: commerce += 40
    if name in gold_silver_mines: commerce += 30
    commerce = max(10, min(100, commerce)) # Clamp 10-100
    
    # Population roughly based on 1.5x to 3x kokudaka (in 10,000s) -> Total pop
    # 1 koku ~ 1 person. So 23 kokudaka (230,000 koku) ~ 230,000 people. 
    population = power * 10000 + random.randint(-2000, 5000)
    if name in high_commerce: population = int(population * 1.3)
    
    # Kawayoke (Flood control logic - rivers need it)
    kawayoke = int(power * 0.5) + random.randint(10, 30)
    kawayoke = max(10, min(100, kawayoke))
    
    # Hiden (Culture/Tech)
    hiden = 20 + random.randint(-10, 20)
    if name in ["山城", "大和", "和泉", "摂津", "尾張", "近江", "駿河", "周防"]: hiden += 30 # Cultural centers
    hiden = max(1, min(100, hiden))
    
    # Fixed Terrain
    if name in river_provinces:
        terrain = "河川"
    elif name in stronghold_provinces:
        terrain = "要害"
    elif name in mountain_provinces:
        terrain = "山地"
    else:
        terrain = "平地"
    
    stats_map[i] = {
        "power": power,
        "commerce": commerce,
        "population": population,
        "kawayoke": kawayoke,
        "hiden": hiden,
        "terrain": terrain
    }

print("const HISTORICAL_PROVINCE_STATS = {")
for k, v in stats_map.items():
    print(f"    {k}: {{ power: {v['power']}, commerce: {v['commerce']}, population: {v['population']}, kawayoke: {v['kawayoke']}, hiden: {v['hiden']}, terrain: '{v['terrain']}' }},")
print("};")
