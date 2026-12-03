#!/usr/bin/env python3
"""Self-host Google Fonts: download woff2 (all subsets), replace @import with local @font-face."""
import re, os, urllib.request, sys

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
CSS_URL = ("https://fonts.googleapis.com/css2?"
           "family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&"
           "family=Inter:wght@300;400;500;600&display=swap")

TARGETS = [
    '/home/z/my-project/public/assets/index-D0monTQb.css',
    '/home/z/my-project/brew/site/assets/index-D0monTQb.css',
]
FONT_DIRS = ['/home/z/my-project/public/fonts', '/home/z/my-project/brew/site/fonts']

req = urllib.request.Request(CSS_URL, headers={"User-Agent": UA})
css = urllib.request.urlopen(req, timeout=40).read().decode('utf-8')

blocks = re.findall(r'/\*\s*([a-z0-9-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})', css)
print(f"Parsed {len(blocks)} @font-face blocks")

os.makedirs(FONT_DIRS[0], exist_ok=True)
os.makedirs(FONT_DIRS[1], exist_ok=True)

new_css_parts = []
downloaded = 0
for subset, block in blocks:
    fam = re.search(r"font-family:\s*'([^']+)'", block).group(1)
    style = re.search(r"font-style:\s*(\w+)", block).group(1)
    weight = re.search(r"font-weight:\s*(\d+)", block).group(1)
    url = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", block).group(1)
    fname = f"{fam.lower().replace(' ', '')}-{subset}-{'i' if style == 'italic' else 'n'}{weight}.woff2"
    data = urllib.request.urlopen(
        urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read()
    for d in FONT_DIRS:
        with open(os.path.join(d, fname), 'wb') as f:
            f.write(data)
    downloaded += 1
    nb = block.replace(url, f"/fonts/{fname}")
    new_css_parts.append(f"/* {subset} */\n{nb}")

fonts_css = "\n".join(new_css_parts)
print(f"Downloaded {downloaded} woff2 files")

pat = re.compile(r'@import"https://fonts\.googleapis\.com/[^"]*";')
ok = True
for target in TARGETS:
    src = open(target, encoding='utf-8').read()
    if not pat.search(src):
        print(f"WARN: no google @import in {target}")
        ok = False
        continue
    src = pat.sub(fonts_css, src, count=1)
    open(target, 'w', encoding='utf-8').write(src)
    print(f"Updated {target} ({len(src)} bytes)")

if not ok:
    sys.exit(1)
print("DONE")
