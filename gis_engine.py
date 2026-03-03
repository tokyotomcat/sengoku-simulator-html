import math
import urllib.request
import json


def latlon_to_tile(lat, lon, zoom=10):
    """Converts Latitude/Longitude to GSI XYZ tile coordinates."""
    lat_rad = math.radians(lat)
    n = 2.0 ** zoom
    xtile = int((lon + 180.0) / 360.0 * n)
    ytile = int((1.0 - math.asinh(math.tan(lat_rad)) / math.pi) / 2.0 * n)
    return xtile, ytile

def get_elevation_gsi(lat, lon):
    """
    Fetches elevation for a specific point using the GSI API.
    Used for ad-hoc point queries.
    """
    url = f"https://cyberjapandata2.gsi.go.jp/general/dem/scripts/getelevation.php?lon={lon}&lat={lat}&outtype=JSON"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode('utf-8'))
        elevation = data.get('elevation')
        if elevation == '-----' or elevation is None:
            return 0.0 # Treat invalid/no data as sea level
        return float(elevation)
    except Exception as e:
        print(f"Error fetching elevation for {lat},{lon}: {e}")
        return 0.0

def fetch_dem_tile_csv(z, x, y):
    """
    Fetches a 256x256 DEM tile from GSI.
    """
    url = f"https://cyberjapandata.gsi.go.jp/xyz/dem10b/{z}/{x}/{y}.txt"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req, timeout=5) as response:
                text = response.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                url = f"https://cyberjapandata.gsi.go.jp/xyz/dem5a/{z}/{x}/{y}.txt"
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=5) as response:
                    text = response.read().decode('utf-8')
            else:
                raise
                
        lines = text.strip().split('\n')
        grid = []
        for line in lines:
            row = []
            for val in line.split(','):
                if val == 'e':
                    row.append(0.0)
                else:
                    try:
                        row.append(float(val))
                    except ValueError:
                        row.append(0.0)
            grid.append(row)
        return grid
    except Exception as e:
        print(f"Error fetching DEM tile {z}/{x}/{y}: {e}")
        return None

def elevation_to_terrain(elevation):
    """Converts raw elevation in meters to our Hex ASCII character format."""
    if elevation <= 0.5:
        return 'S' # Sea
    elif elevation < 100:
        return 'P' # Plain
    elif elevation < 300:
        return 'F' # Forest
    elif elevation < 1000:
        return 'm' # Mountain
    else:
        return 'X' # High Mountain

def generate_province_base_map(min_lat, max_lat, min_lon, max_lon, target_w=30, target_h=25):
    """
    Generates a Hex ASCII map for a bounding box by fetching GSI DEM data tiles,
    stitching them together, and sampling at the target resolution.
    """
    grid = []
    zoom = 10 # Good balance of resolution and area coverage
    
    # Get tile bounds
    min_x, max_y = latlon_to_tile(max_lat, min_lon, zoom)
    max_x, min_y = latlon_to_tile(min_lat, max_lon, zoom)
    
    # Handle wrap-around or edge cases if any (unlikely for Japan, but safe)
    if min_x > max_x: min_x, max_x = max_x, min_x
    if min_y > max_y: min_y, max_y = max_y, min_y
    
    print(f"Fetching DEM tiles from X:{min_x}-{max_x}, Y:{min_y}-{max_y} (Zoom: {zoom})")
    tiles = {}
    for tx in range(min_x, max_x + 1):
        for ty in range(min_y, max_y + 1):
            tile_data = fetch_dem_tile_csv(zoom, tx, ty)
            tiles[(tx, ty)] = tile_data
            
    # Sample the grid
    lat_step = (max_lat - min_lat) / (target_h - 1) if target_h > 1 else 0
    lon_step = (max_lon - min_lon) / (target_w - 1) if target_w > 1 else 0
    
    for r in range(target_h):
        current_lat = max_lat - (r * lat_step)
        row_chars = []
        for c in range(target_w):
            current_lon = min_lon + (c * lon_step)
            
            # Find which tile this lat/lon lands in, and which pixel
            tx, ty = latlon_to_tile(current_lat, current_lon, zoom)
            
            # Pixel coordinate logic within the tile 
            # A tile covers 360 / 2^z degrees longitude and similar latitude.
            # Faster approximation: Just use get_elevation_gsi for now if tile is complex?
            # No, let's just calculate the pixel (0-255) based on fractional tile coordinate.
            n = 2.0 ** zoom
            xtile_float = (current_lon + 180.0) / 360.0 * n
            ytile_float = (1.0 - math.asinh(math.tan(math.radians(current_lat))) / math.pi) / 2.0 * n
            
            px = int((xtile_float - tx) * 256)
            py = int((ytile_float - ty) * 256)
            
            # Bound pixels
            px = max(0, min(255, px))
            py = max(0, min(255, py))
            
            elevation = 0.0
            tile = tiles.get((tx, ty))
            if tile:
                if py < len(tile) and px < len(tile[py]):
                    elevation = tile[py][px]
                    
            terrain_char = elevation_to_terrain(elevation)
            row_chars.append(terrain_char)
            
        grid.append("".join(row_chars))
        
    return grid

if __name__ == "__main__":
    # Test Kyoto/Yamashiro Bounding Box
    # Roughly: 34.8 to 35.1 Lat, 135.6 to 135.9 Lon
    kyoto_map = generate_province_base_map(34.8, 35.1, 135.6, 135.9, target_w=20, target_h=15)
    print("\n--- Yamashiro GIS Topography Output ---")
    for row in kyoto_map:
        print(row)
