import json

PROVINCE_DATA = {
    0: {"name": "山城", "lat": 35.014, "lon": 135.748}, # Kyoto
    1: {"name": "大和", "lat": 34.685, "lon": 135.804}, # Nara
    2: {"name": "河内", "lat": 34.666, "lon": 135.601}, # Osaka East
    3: {"name": "和泉", "lat": 34.485, "lon": 135.471}, # Kishiwada
    4: {"name": "摂津", "lat": 34.686, "lon": 135.525}, # Osaka Castle
    5: {"name": "伊賀", "lat": 34.766, "lon": 136.128}, # Iga Ueno
    6: {"name": "伊勢", "lat": 34.495, "lon": 136.708}, # Ise/Matsusaka
    7: {"name": "志摩", "lat": 34.331, "lon": 136.825}, # Toba
    8: {"name": "尾張", "lat": 35.185, "lon": 136.899}, # Nagoya
    9: {"name": "三河", "lat": 34.953, "lon": 137.165}, # Okazaki
    10: {"name": "遠江", "lat": 34.710, "lon": 137.734}, # Hamamatsu
    11: {"name": "駿河", "lat": 34.976, "lon": 138.383}, # Sunpu/Shizuoka
    12: {"name": "伊豆", "lat": 34.908, "lon": 138.935}, # Mishima
    13: {"name": "甲斐", "lat": 35.666, "lon": 138.568}, # Kofu
    14: {"name": "相模", "lat": 35.253, "lon": 139.155}, # Odawara
    15: {"name": "武蔵", "lat": 35.684, "lon": 139.753}, # Edo/Tokyo
    16: {"name": "安房", "lat": 34.992, "lon": 139.864}, # Tateyama
    17: {"name": "上総", "lat": 35.365, "lon": 140.122}, # Kisarazu
    18: {"name": "下総", "lat": 35.799, "lon": 139.982}, # Sakura/Chiba
    19: {"name": "常陸", "lat": 36.365, "lon": 140.471}, # Mito
    20: {"name": "近江", "lat": 35.226, "lon": 136.096}, # Azuchi/Hikone
    21: {"name": "美濃", "lat": 35.423, "lon": 136.772}, # Gifu
    22: {"name": "飛騨", "lat": 36.146, "lon": 137.252}, # Takayama
    23: {"name": "信濃", "lat": 36.651, "lon": 138.181}, # Nagano/Ueda
    24: {"name": "上野", "lat": 36.390, "lon": 139.060}, # Maebashi/Gunma
    25: {"name": "下野", "lat": 36.561, "lon": 139.882}, # Utsunomiya
    26: {"name": "陸奥", "lat": 38.268, "lon": 140.869}, # Sendai
    27: {"name": "出羽", "lat": 39.718, "lon": 140.102}, # Akita
    28: {"name": "若狭", "lat": 35.495, "lon": 135.746}, # Obama
    29: {"name": "越前", "lat": 36.064, "lon": 136.221}, # Fukui
    30: {"name": "加賀", "lat": 36.561, "lon": 136.656}, # Kanazawa
    31: {"name": "能登", "lat": 37.042, "lon": 136.963}, # Nanao
    32: {"name": "越中", "lat": 36.695, "lon": 137.211}, # Toyama
    33: {"name": "越後", "lat": 37.916, "lon": 139.036}, # Niigata
    34: {"name": "佐渡", "lat": 38.016, "lon": 138.366}, # Sado
    35: {"name": "丹波", "lat": 35.132, "lon": 135.552}, # Kameyama
    36: {"name": "丹後", "lat": 35.535, "lon": 135.195}, # Miyazu
    37: {"name": "但馬", "lat": 35.541, "lon": 134.821}, # Toyooka
    38: {"name": "因幡", "lat": 35.501, "lon": 134.234}, # Tottori
    39: {"name": "伯耆", "lat": 35.428, "lon": 133.331}, # Yonago
    40: {"name": "出雲", "lat": 35.468, "lon": 133.048}, # Matsue
    41: {"name": "石見", "lat": 34.901, "lon": 132.079}, # Hamada
    42: {"name": "隠岐", "lat": 36.204, "lon": 133.324}, # Okinoshima
    43: {"name": "播磨", "lat": 34.839, "lon": 134.693}, # Himeji
    44: {"name": "美作", "lat": 35.060, "lon": 134.002}, # Tsuyama
    45: {"name": "備前", "lat": 34.661, "lon": 133.934}, # Okayama
    46: {"name": "備中", "lat": 34.601, "lon": 133.766}, # Kurashiki/Bitchu
    47: {"name": "備後", "lat": 34.485, "lon": 133.361}, # Fukuyama
    48: {"name": "安芸", "lat": 34.396, "lon": 132.459}, # Hiroshima
    49: {"name": "周防", "lat": 34.178, "lon": 131.473}, # Yamaguchi
    50: {"name": "長門", "lat": 33.951, "lon": 130.933}, # Shimonoseki
    51: {"name": "紀伊", "lat": 34.226, "lon": 135.167}, # Wakayama
    52: {"name": "淡路", "lat": 34.341, "lon": 134.832}, # Sumoto
    53: {"name": "阿波", "lat": 34.070, "lon": 134.554}, # Tokushima
    54: {"name": "讃岐", "lat": 34.340, "lon": 134.043}, # Takamatsu
    55: {"name": "伊予", "lat": 33.841, "lon": 132.765}, # Matsuyama
    56: {"name": "土佐", "lat": 33.559, "lon": 133.531}, # Kochi
    57: {"name": "豊前", "lat": 33.882, "lon": 130.875}, # Kokura
    58: {"name": "豊後", "lat": 33.238, "lon": 131.609}, # Oita
    59: {"name": "筑前", "lat": 33.590, "lon": 130.401}, # Fukuoka
    60: {"name": "筑後", "lat": 33.319, "lon": 130.508}, # Kurume
    61: {"name": "肥前", "lat": 33.263, "lon": 129.873}, # Saga/Nagasaki
    62: {"name": "肥後", "lat": 32.803, "lon": 130.707}, # Kumamoto
    63: {"name": "日向", "lat": 31.907, "lon": 131.420}, # Miyazaki
    64: {"name": "大隅", "lat": 31.378, "lon": 130.853}, # Kanoya
    65: {"name": "薩摩", "lat": 31.596, "lon": 130.557}, # Kagoshima
    66: {"name": "壱岐", "lat": 33.795, "lon": 129.708}, # Iki
    67: {"name": "対馬", "lat": 34.204, "lon": 129.289}, # Tsushima
}

def generate_landmarks():
    db = {}
    for prov_id, data in PROVINCE_DATA.items():
        center_lat = data['lat']
        center_lon = data['lon']
        
        # Calculate a reasonable bounding box around the center
        # For small provinces, a 0.5x0.5 degree box is about 50x50km
        # For larger ones like Mutsu, it's bigger, but let's standardise
        # a slightly larger box 0.6x0.6 so we capture coastlines.
        lat_margin = 0.3
        lon_margin = 0.4
        
        # Exceptions for exceptionally large or oddly shaped provinces
        if prov_id == 26: # Mutsu
            lat_margin, lon_margin = 1.0, 1.0
        elif prov_id == 27: # Dewa
            lat_margin, lon_margin = 0.8, 0.8
        elif prov_id == 0: # Yamashiro is small
            lat_margin, lon_margin = 0.2, 0.2
        elif prov_id == 8: # Owari
            lat_margin, lon_margin = 0.25, 0.25
            
        bounds = {
            "min_lat": round(center_lat - lat_margin, 3),
            "max_lat": round(center_lat + lat_margin, 3),
            "min_lon": round(center_lon - lon_margin, 3),
            "max_lon": round(center_lon + lon_margin, 3)
        }
        
        # Determine target size based on margin
        target_size = int(lon_margin * 100)
        target_size = max(20, min(80, target_size)) # Clamp between 20 and 80 hexes
        
        # Create a central castle
        capital_castle = {"type": "C", "name": f"{data['name']}本城", "lat": center_lat, "lon": center_lon}
        
        # Create a nearby town
        town_lat = round(center_lat - 0.05, 3)
        town_lon = round(center_lon + 0.05, 3)
        capital_town = {"type": "W", "name": f"{data['name']}城下町", "lat": town_lat, "lon": town_lon}
        
        prov_dict = {
            "name": data["name"],
            "bounds": bounds,
            "target_size": target_size,
            "landmarks": [capital_castle, capital_town],
            "routes": [
                [{"lat": center_lat, "lon": center_lon}, {"lat": town_lat, "lon": town_lon}]
            ]
        }
        
        # For Yamashiro and Owari, preserve the detailed handcrafted ones
        if prov_id == 0:
            prov_dict = {
                "name": "山城",
                "bounds": {
                    "min_lat": 34.80, "max_lat": 35.15,
                    "min_lon": 135.60, "max_lon": 135.95
                },
                "target_size": 25,
                "landmarks": [
                    {"type": "C", "name": "二条城", "lat": 35.014, "lon": 135.748},
                    {"type": "W", "name": "京の町", "lat": 35.000, "lon": 135.768},
                    {"type": "C", "name": "淀城", "lat": 34.903, "lon": 135.717}
                ],
                "routes": [
                    [{"lat": 35.014, "lon": 135.748}, {"lat": 34.903, "lon": 135.717}]
                ]
            }
        elif prov_id == 8:
            prov_dict = {
                "name": "尾張",
                "bounds": {
                    "min_lat": 34.95, "max_lat": 35.40,
                    "min_lon": 136.65, "max_lon": 137.05
                },
                "target_size": 35,
                "landmarks": [
                    {"type": "C", "name": "清洲城", "lat": 35.216, "lon": 136.843},
                    {"type": "W", "name": "清洲下町", "lat": 35.210, "lon": 136.845},
                    {"type": "O", "name": "熱田", "lat": 35.126, "lon": 136.908},
                    {"type": "C", "name": "那古野城", "lat": 35.185, "lon": 136.899}
                ],
                "routes": [
                    [{"lat": 35.216, "lon": 136.843}, {"lat": 35.126, "lon": 136.908}],
                    [{"lat": 35.216, "lon": 136.843}, {"lat": 35.185, "lon": 136.899}]
                ]
            }
            
        db[str(prov_id)] = prov_dict

    with open("map_data/landmarks.json", "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=4)
        
    print("Generated map_data/landmarks.json for all 68 provinces.")

if __name__ == "__main__":
    generate_landmarks()
