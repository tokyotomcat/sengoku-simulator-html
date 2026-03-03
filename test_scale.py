def scale_map(raw_map, target_dim):
    source_h = len(raw_map)
    source_w = max(len(row) for row in raw_map)
    
    if source_w >= source_h:
        target_w = target_dim
        target_h = int(target_dim * (source_h / source_w))
    else:
        target_h = target_dim
        target_w = int(target_dim * (source_w / source_h))
        
    target_w = max(5, target_w)
    target_h = max(5, target_h)
    
    scaled = []
    for y in range(target_h):
        row = ""
        for x in range(target_w):
            sy = int(y * (source_h / target_h))
            sx = int(x * (source_w / target_w))
            
            # bounds check
            sy = min(sy, source_h - 1)
            sx = min(sx, len(raw_map[sy]) - 1)
            
            char = raw_map[sy][sx]
            row += char
        scaled.append(row)
    return scaled

test_map = [
    "__PPP__",
    "_PMMM__",
    "PPMM_P_",
    "P___P__"
]
print("Original:")
for r in test_map: print(r)

print("\nScaled (dim 15):")
for r in scale_map(test_map, 15): print(r)

