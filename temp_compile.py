import json
import heapq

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

# Passable terrains (can be walked on without carving roads)
PASSABLE_TERRAINS = {'P', 'T', 'W', 'H', 'O', 'J', 'j', 'B', 't', 'F', 'b', 'p', 'c', 'r', 'n', 'k', 'A', 'a', 'G', 'V', 'C'}
# Impassable terrains that block armies completely
IMPASSABLE_TERRAINS = {'_', 'S', 'L', 'D'}
# Difficult but passable terrains (high cost)
DIFFICULT_TERRAINS = {'m', 'X', 'x', 'R', 'M', 'd', 'w', 'e'}


def expand_map_mask(raw_map):
    # Just pad the input natively, removing the artificial 2x generator.
    max_len = max(len(row) for row in raw_map)
    padded_map = [row.ljust(max_len, '_') for row in raw_map]
    return padded_map, len(padded_map), max_len


def carve_paths(grid, rows, cols):
    """
    Ensure there is at least one passable path from the Castle to 
    a valid (non-void, non-sea) edge hex on all 4 cardinal directions (N,S,E,W) if that edge exists.
    """
    grid_lists = [list(row) for row in grid]
    
    # 1. Find Castle
    cr, cc = -1, -1
    for r in range(rows):
        for c in range(cols):
            if grid_lists[r][c] == 'C':
                cr, cc = r, c
                break
        if cr != -1: break
        
    if cr == -1: 
        return grid # No castle found, skip
    
    def get_neighbors(r, c):
        res = []
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1), (-1,-1), (1,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                res.append((nr, nc))
        return res
        
    def heuristic(r1, c1, r2, c2):
        return abs(r1 - r2) + abs(c1 - c2)
        
    def a_star(start_r, start_c, target_edge):
        # target_edge in ['N', 'S', 'E', 'W']
        # We want to reach ANY non-void cell on that logical boundary
        
        # Determine valid target cells
        targets = set()
        if target_edge == 'N':
            for r in range(min(5, rows)):
                for c in range(cols):
                    if grid_lists[r][c] != '_': targets.add((r,c))
        elif target_edge == 'S':
            for r in range(max(0, rows-5), rows):
                for c in range(cols):
                    if grid_lists[r][c] != '_': targets.add((r,c))
        elif target_edge == 'W':
            for r in range(rows):
                for c in range(min(5, cols)):
                    if grid_lists[r][c] != '_': targets.add((r,c))
        elif target_edge == 'E':
            for r in range(rows):
                for c in range(max(0, cols-5), cols):
                    if grid_lists[r][c] != '_': targets.add((r,c))
                    
        if not targets: return False # Edge doesn't exist (e.g. strict island)
        
        open_set = []
        heapq.heappush(open_set, (0, start_r, start_c))
        came_from = {}
        g_score = { (r,c): float('inf') for r in range(rows) for c in range(cols) }
        g_score[(start_r, start_c)] = 0
        
        while open_set:
            dist, curr_r, curr_c = heapq.heappop(open_set)
            
            if (curr_r, curr_c) in targets:
                # Reconstruct path and CARVE IT
                curr = (curr_r, curr_c)
                while curr in came_from:
                    pr, pc = curr
                    # Carve only if impassable or sea
                    if grid_lists[pr][pc] in ('S', 'L', 'D', 'X', 'M'):
                        grid_lists[pr][pc] = 'r' # Replace with road
                    curr = came_from[curr]
                return True
                
            for nr, nc in get_neighbors(curr_r, curr_c):
                tile = grid_lists[nr][nc]
                if tile == '_': continue # Never path through void! Must stay in province bounds.
                
                # Dynamic cost: prefer plains, penalize mountains/sea heavily to force carving ONLY if necessary
                cost = 1
                if tile in PASSABLE_TERRAINS: cost = 1
                elif tile in DIFFICULT_TERRAINS: cost = 5
                elif tile in IMPASSABLE_TERRAINS: cost = 50 # Force carving road through here as last resort
                
                tentative_g_score = g_score[(curr_r, curr_c)] + cost
                if tentative_g_score < g_score[(nr, nc)]:
                    came_from[(nr, nc)] = (curr_r, curr_c)
                    g_score[(nr, nc)] = tentative_g_score
                    # Heuristic to closest target
                    h = min(heuristic(nr, nc, tr, tc) for tr, tc in targets)
                    heapq.heappush(open_set, (tentative_g_score + h, nr, nc))
                    
        return False
        
    for edge in ['N', 'S', 'E', 'W']:
        a_star(cr, cc, edge)
        
    return ["".join(row) for row in grid_lists]


if __name__ == "__main__":
    final_maps = {}
    missing = []
    
    for i, name in enumerate(PROVINCES_68):
        if name in ALL_MAPS_DICT:
            raw_map = ALL_MAPS_DICT[name]
            # 1. Native padding to highest width
            expanded_map, rows, cols = expand_map_mask(raw_map)
            # 2. Carve Paths (Guaranteed Pathfinding Anti-Softlock)
            carved_map = carve_paths(expanded_map, rows, cols)
            final_maps[i] = carved_map
        else:
            missing.append(name)
            final_maps[i] = ["PPPP", "PCPW", "PwwP", "PPPP"]
            
    if missing:
        print(f"WARNING: The following {len(missing)} provinces are missing custom maps: {missing}")
    else:
        print("All 68 provinces mapped successfully natively.")

    js_code = f"const TACTICAL_MAPS = {json.dumps(final_maps, indent=4)};\n"
    js_code += "if (typeof module !== 'undefined' && module.exports) { module.exports = TACTICAL_MAPS; }\n"

    with open('tactical_maps.js', 'w', encoding='utf-8') as f:
        f.write(js_code)

    print("tactical_maps.js has been generated completely using native authored maps.")
