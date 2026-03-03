import math
import heapq

# --- NOISE FUNCTION ---
def noise(x, y):
    n = x + y * 57
    n = (n<<13) ^ n
    res = ( 1.0 - ( (n * (n * n * 15731 + 789221) + 1376312589) & 0x7fffffff) / 1073741824.0)
    return (res + 1.0) / 2.0

def smooth_noise(x, y):
    corners = (noise(x-1, y-1)+noise(x+1, y-1)+noise(x-1, y+1)+noise(x+1, y+1)) / 16
    sides = (noise(x-1, y)+noise(x+1, y)+noise(x, y-1)+noise(x, y+1)) / 8
    center = noise(x, y) / 4
    return corners + sides + center

def interpolate(a, b, x):
    ft = x * math.pi
    f = (1 - math.cos(ft)) * 0.5
    return  a*(1-f) + b*f

def interpolated_noise(x, y):
    iX, fX = int(x), x - int(x)
    iY, fY = int(y), y - int(y)
    v1 = smooth_noise(iX, iY)
    v2 = smooth_noise(iX + 1, iY)
    v3 = smooth_noise(iX, iY + 1)
    v4 = smooth_noise(iX + 1, iY + 1)
    return interpolate(interpolate(v1, v2, fX), interpolate(v3, v4, fX), fY)

def perlin_noise(x, y, octaves=4, persistence=0.5):
    total = 0
    p = persistence
    n = octaves - 1
    for i in range(n):
        frequency = 2**i
        amplitude = p**i
        total += interpolated_noise(x * frequency, y * frequency) * amplitude
    return total

# --- HEX GRID UTILS ---
def get_neighbors(r, c):
    if r % 2 == 0:
        dirs = [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0)]
    else:
        dirs = [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, 0), (1, 1)]
    return [(r + dr, c + dc) for dr, dc in dirs]

def heuristic_hex(r1, c1, r2, c2):
    # Axial coordinates conversion
    q1 = c1 - (r1 - (r1 & 1)) // 2
    r_ax1 = r1
    q2 = c2 - (r2 - (r2 & 1)) // 2
    r_ax2 = r2
    return (abs(q1 - q2) + abs(q1 + r_ax1 - q2 - r_ax2) + abs(r_ax1 - r_ax2)) // 2

# --- PATHFINDING (A*) ---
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
            # Reconstruct path
            path = []
            curr = (er, ec)
            while curr in came_from:
                path.append(curr)
                curr = came_from[curr]
            path.append((sr, sc))
            for pr, pc in path:
                if grid[pr][pc] not in ['C', 'W', 'T', 'H', 'J', 'S', 'O']: # Don't overwrite towns/castles
                    grid[pr][pc] = char
            return True
            
        for nr, nc in get_neighbors(curr_r, curr_c):
            if 0 <= nr < rows and 0 <= nc < cols:
                cost = weight_func(grid[nr][nc])
                tentative_g_score = g_score[(curr_r, curr_c)] + cost
                
                if (nr, nc) not in g_score or tentative_g_score < g_score[(nr, nc)]:
                    came_from[(nr, nc)] = (curr_r, curr_c)
                    g_score[(nr, nc)] = tentative_g_score
                    h = heuristic_hex(nr, nc, er, ec)
                    heapq.heappush(open_set, (tentative_g_score + h, nr, nc))
    return False

# --- GENERATOR ENGINE ---
def generate_province(width, height, seed, landmarks):
    # 1. Base Topography
    grid = []
    for y in range(height):
        row = []
        for x in range(width):
            nx = x * 0.15 + seed * 100
            ny = y * 0.15 + seed * 100
            val = perlin_noise(nx, ny)
            if val > 0.65: char = 'X' # High mountain
            elif val > 0.5: char = 'm' # Mountain
            elif val > 0.4: char = 'F' # Forest
            else: char = 'P' # Plain
            row.append(char)
        grid.append(row)
        
    # 2. Draw Regions (e.g. Sea or Lake areas defined by bounding boxes or masks in landmarks)
    for sea_rect in landmarks.get('sea_rects', []):
        r1, c1, r2, c2 = sea_rect
        for y in range(r1, r2+1):
            for x in range(c1, c2+1):
                if 0 <= y < height and 0 <= x < width:
                    grid[y][x] = 'S' # Sea
                    
    # 3. Draw Points of Interest
    if 'castle' in landmarks:
        cr, cc = landmarks['castle']
        grid[cr][cc] = 'C'
        
    for tr, tc, t_type in landmarks.get('towns', []):
        if 0 <= tr < height and 0 <= tc < width:
            grid[tr][tc] = t_type
            
    # 4. Draw Rivers (Prefer plains, valleys)
    def river_weight(char):
        if char == 'P': return 1
        if char == 'F': return 2
        if char == 'm': return 5
        if char == 'X': return 10
        if char in ['S', 'R']: return 1 # Connects easily to sea/other rivers
        return 1
        
    for river_path in landmarks.get('rivers', []):
        for i in range(len(river_path)-1):
            draw_path(grid, river_path[i], river_path[i+1], 'R', river_weight)
            
    # 5. Draw Roads (Prefer plains, avoid rivers unless bridging, avoid sea)
    def road_weight(char):
        if char in ['P', 'r']: return 1
        if char in ['F', 'm']: return 3 # Can pass mountains if needed (pass)
        if char == 'X': return 10
        if char in ['R', 'D']: return 5 # Bridge cost
        if char == 'S': return 999
        return 1
        
    for road_path in landmarks.get('roads', []):
        for i in range(len(road_path)-1):
            draw_path(grid, road_path[i], road_path[i+1], 'r', road_weight)
            
    return ["".join(r) for r in grid]

# --- TEST OWARI ---
owari_landmarks = {
    'castle': (10, 10), # Kiyosu
    'sea_rects': [(15, 0, 19, 19)], # Ise Bay to the south
    'towns': [
        (10, 11, 'W'), # Kiyosu town
        (14, 10, 'O'), # Atsuta Port
        (8, 5, 'H')    # Post town
    ],
    'rivers': [
        [(0, 2), (10, 5), (15, 8)] # Kiso River flowing into bay
    ],
    'roads': [
        [(0, 10), (10, 10), (14, 10)], # North-South road (Mino to Atsuta)
        [(10, 0), (10, 10), (10, 19)]  # East-West road
    ]
}

owari_map = generate_province(20, 20, seed=8, landmarks=owari_landmarks)
print("--- Owari Prototype ---")
for r in owari_map: print(r)

