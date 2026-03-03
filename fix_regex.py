import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Fix the broken replacement: ${\p.name} -> ${p.name}
html = re.sub(r'\$\{\\([^}]+)\.name\}', r'${\1.name}', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Regex fix applied")
