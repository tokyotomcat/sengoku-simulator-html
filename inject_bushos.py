import sys

with open("index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("bushos_output.txt", "r", encoding="utf-8") as f:
    bushos_js = f.read()

# Try to find existing block to replace
start_idx = -1
end_idx = -1

# Look for either the 300 array (legacy) or 700 array
for i, line in enumerate(lines):
    if "const HISTORICAL_BUSHOS_300 = [" in line or "const HISTORICAL_BUSHOS_700 = [" in line:
        start_idx = i
        break

if start_idx != -1:
    for i in range(start_idx, len(lines)):
        if "];" in lines[i]:
            end_idx = i
            break

if start_idx != -1 and end_idx != -1:
    # Replace the existing block
    del lines[start_idx:end_idx + 1]
    lines.insert(start_idx, bushos_js + "\n")
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.writelines(lines)
    print("Successfully replaced existing bushos in index.html")
else:
    # Fallback to appending before Game Init Logic
    insert_idx = -1
    for i, line in enumerate(lines):
        if "Game Init Logic moved to initGame()" in line:
            insert_idx = i
            break

    if insert_idx != -1:
        lines.insert(insert_idx, "\n" + bushos_js + "\n")
        with open("index.html", "w", encoding="utf-8") as f:
            f.writelines(lines)
        print("Successfully injected bushos into index.html")
    else:
        print("Could not find insertion point!")
