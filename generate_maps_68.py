import json
import heapq
import re
from gis_engine import generate_province_base_map

PROVINCES_68 = [
    "山城", "大和", "河内", "和泉", "摂津", "伊賀", "伊勢", "志摩", "尾張", "三河",
    "遠江", "駿河", "伊豆", "甲斐", "相模", "武蔵", "安房", "上総", "下総", "常陸",
    "近江", "美濃", "飛騨", "信濃", "上野", "下野", "陸奥", "出羽", "若狭", "越前",
    "加賀", "能登", "越中", "越後", "佐渡", "丹波", "丹後", "但馬", "因幡", "伯耆",
    "出雲", "石見", "隠岐", "播磨", "美作", "備前", "備中", "備後", "安芸", "周防",
    "長門", "紀伊", "淡路", "阿波", "讃岐", "伊予", "土佐", "豊前", "豊後", "筑前",
    "筑後", "肥前", "肥後", "日向", "大隅", "薩摩", "壱岐", "対馬"
]

def hex_distance(r1, c1, r2, c2):
    q1 = c1 - (r1 - (r1 & 1)) // 2
    r_ax1 = r1
    q2 = c2 - (r2 - (r2 & 1)) // 2
    r_ax2 = r2
    return (abs(q1 - q2) + abs(q1 + r_ax1 - q2 - r_ax2) + abs(r_ax1 - r_ax2)) // 2

def get_neighbors(r, c):
    if r % 2 == 0:
        dirs = [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0)]
    else:
        dirs = [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, 0), (1, 1)]
    return [(r + dr, c + dc) for dr, dc in dirs]

def draw_path(grid, start, end, char, weight_func):
    rows = len(grid)
    cols = len(grid[0])
    sr, sc = start
    er, ec = end
    
    open_set = []
    heapq.heappush(open_set, (0, sr, sc))
    came_from = {}
    g_score = {(sr, sc): 0}
    
    while open_set:
        _, curr_r, curr_c = heapq.heappop(open_set)
        
        if (curr_r, curr_c) == (er, ec):
            path = []
            curr = (er, ec)
            while curr in came_from:
                path.append(curr)
                curr = came_from[curr]
            path.append((sr, sc))
            for pr, pc in path:
                if grid[pr][pc] not in ['C', 'W', 'O', 'H', 'J', 'j', 'T', 'S']:
                    grid[pr][pc] = char
            return True
            
        for nr, nc in get_neighbors(curr_r, curr_c):
            if 0 <= nr < rows and 0 <= nc < cols:
                cost = weight_func(grid[nr][nc])
                tentative_g_score = g_score[(curr_r, curr_c)] + cost
                
                if (nr, nc) not in g_score or tentative_g_score < g_score[(nr, nc)]:
                    came_from[(nr, nc)] = (curr_r, curr_c)
                    g_score[(nr, nc)] = tentative_g_score
                    h = hex_distance(nr, nc, er, ec)
                    heapq.heappush(open_set, (tentative_g_score + h, nr, nc))
    return False

def road_weight(c):
    if c in ['P', 'r']: return 1
    if c in ['F', 'm']: return 3
    if c == 'X': return 10
    if c in ['R', 'S']: return 50
    return 1

def generate_province_map(prov_id, data):
    bounds = data['bounds']
    min_lat, max_lat = bounds['min_lat'], bounds['max_lat']
    min_lon, max_lon = bounds['min_lon'], bounds['max_lon']
    
    target_w = data.get('target_size', 30)
    # Estimate height based on aspect ratio considering mercator
    aspect = (max_lat - min_lat) / (max_lon - min_lon)
    target_h = max(10, int(target_w * aspect * 1.2)) # 1.2 for hex squish factor approximation
    
    # 1. Fetch raw topography from GSI
    raw_bg = generate_province_base_map(min_lat, max_lat, min_lon, max_lon, target_w, target_h)
    grid = [list(row) for row in raw_bg]
    
    # Projection math
    lat_step = (max_lat - min_lat) / (target_h - 1) if target_h > 1 else 0
    lon_step = (max_lon - min_lon) / (target_w - 1) if target_w > 1 else 0
    
    def project_coord(lat, lon):
        r = int(round((max_lat - lat) / lat_step)) if lat_step > 0 else 0
        c = int(round((lon - min_lon) / lon_step)) if lon_step > 0 else 0
        r = max(0, min(target_h - 1, r))
        c = max(0, min(target_w - 1, c))
        return r, c

    # 2. Plot Point Landmarks
    landmarks = data.get('landmarks', [])
    placed = {}
    for lm in landmarks:
        r, c = project_coord(lm['lat'], lm['lon'])
        grid[r][c] = lm['type']
        placed[(lm['lat'], lm['lon'])] = (r, c)
        
    # 3. Draw Routes
    routes = data.get('routes', [])
    for route in routes:
        if len(route) < 2: continue
        for i in range(len(route)-1):
            p1 = route[i]
            p2 = route[i+1]
            sr, sc = project_coord(p1['lat'], p1['lon'])
            er, ec = project_coord(p2['lat'], p2['lon'])
            draw_path(grid, (sr, sc), (er, ec), 'r', road_weight)
            
    return ["".join(row) for row in grid]

if __name__ == "__main__":
    
    try:
        with open('map_data/landmarks.json', 'r') as f:
            landmarks_db = json.load(f)
    except FileNotFoundError:
        print("Error: map_data/landmarks.json not found.")
        sys.exit(1)
        
    final_maps = {}
    
    for prov_id_str, data in landmarks_db.items():
        prov_id = int(prov_id_str)
        print(f"Generating GIS Map for province ID {prov_id} ({data['name']})...")
        final_maps[prov_id] = generate_province_map(prov_id, data)
            
    print("GIS maps generated. Integrating into HTML...")

    # For any missing maps, insert a fallback (e.g. province 1 which we didn't mock yet)
    for i in range(68):
        if i not in final_maps:
             final_maps[i] = ["PPP", "PCP", "PPP"]
    js_code = f"\n        const TACTICAL_MAPS = {json.dumps(final_maps, indent=4)};\n        "

    with open('index.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    pattern = r'(// --- TACTICAL_MAPS_START ---).*?(// --- TACTICAL_MAPS_END ---)'
    replacement = r'\1' + js_code + r'\2'
    new_html = re.sub(pattern, replacement, html_content, flags=re.DOTALL)

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_html)

    print("index.html has been updated with True GIS Map data.")
