#!/usr/bin/env python3
"""Extract string literals from the Vite JS bundle that look user-facing."""
import re, sys

path = sys.argv[1] if len(sys.argv) > 1 else '/home/z/my-project/brew/site/assets/index-D25d9i4M.js'
src = open(path, encoding='utf-8').read()
n = len(src)

def scan(quote, start):
    i = start + 1
    buf = []
    while i < n:
        c = src[i]
        if c == '\\':
            nxt = src[i+1] if i+1 < n else ''
            mapping = {'n':'\n','t':'\t','r':'\r','"':'"',"'":"'",'\\':'\\','`':'`','0':'\0'}
            buf.append(mapping.get(nxt, nxt))
            i += 2
            continue
        if c == quote:
            return ''.join(buf), i+1
        buf.append(c)
        i += 1
    return None, n

consumed = []
seen = set()
res = []
for m in re.finditer(r'["\'`]', src):
    start = m.start()
    if consumed and start < consumed[-1][1]:
        continue
    q = src[start]
    s, end = scan(q, start)
    consumed.append((start, end))
    if s is None:
        continue
    if s in seen:
        continue
    seen.add(s)
    res.append((start, q, s))

def user_facing(s):
    if len(s) < 2: return False
    letters = sum(ch.isalpha() for ch in s)
    if letters == 0: return False
    bad_tokens = ['react.', 'webkit', '--tw', 'createElement', 'fontFamily', 'text-decoration']
    if any(b in s for b in bad_tokens): return False
    if ' ' in s and letters / max(1, len(s)) > 0.35:
        return True
    return False

sel = [(p, q, s) for p, q, s in res if user_facing(s)]
print(f"TOTAL strings: {len(res)}, user-facing: {len(sel)}")
for p, q, s in sel:
    print(f"--- @{p} [{q}]")
    print(s)
