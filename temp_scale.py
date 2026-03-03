import re
import math

html = open("index.html").read()

coords_match = re.search(r"const PROVINCE_COORDS = {(.*?)\n        };", html, re.DOTALL)
coords_str = coords_match.group(1)
coords = {}
for m in re.finditer(r"(\d+):\s*{\s*x:\s*(\d+),\s*y:\s*(\d+)\s*}", coords_str):
    coords[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))

adj_match = re.search(r"const adjacents = {(.*?)\n        };", html, re.DOTALL)
adj_str = adj_match.group(1)
adjacents = {}
for m in re.finditer(r"(\d+):\s*\[(.*?)\]", adj_str):
    adjacents[int(m.group(1))] = [int(x.strip()) for x in m.group(2).split(",")]

# Calculate "radius" based on distance to neighbors
radii = {}
for pid, c in coords.items():
    if pid not in adjacents or not adjacents[pid]:
        radii[pid] = 5.0
        continue
    dists = []
    for nid in adjacents[pid]:
        nc = coords[nid]
        d = math.sqrt((c[0]-nc[0])**2 + (c[1]-nc[1])**2)
        dists.append(d)
    radii[pid] = sum(dists)/len(dists) / 2.0

# Base scale: 1 coordinate unit = X hexes
# Let's say radius of 2 units = 10 hexes -> multiplier of 5
MULTIPLIER = 5.0

print("PROVINCE_TARGET_SIZES = {")
for pid in range(68):
    rad = radii.get(pid, 2.0)
    # width is approx 2 * rad * multiplier
    size = int(round(2 * rad * MULTIPLIER))
    size = max(5, size) # minimum 5x5
    print(f"    {pid}: {size},")
print("}")
