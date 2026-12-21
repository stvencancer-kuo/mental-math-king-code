# -*- coding: utf-8 -*-
"""按题号顺序解析 PDF 文本（题号 1..780 连续），输出结构化题目。"""
import re, json, os

ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
RAW = os.path.join(ROOT, 'assets', 'bank', '_raw_text.txt')
lines = [l.rstrip() for l in open(RAW, encoding='utf-8').read().split('\n')]

UNIT_RE = re.compile(r'^(U\d-\d\d|C\d-\d\d|M-\d\d|Z-\d\d)$')
NUM_RE = re.compile(r'^(\d{1,3})\.')

def is_noise(t):
    return (t.startswith('五上计算专项题库') or re.match(r'^\d+\s*/\s*21$', t)
            or t.startswith('===== PAGE') or t.startswith('北师大版') or t == '')

items = []
unit = None
expected = 1
i = 0
while i < len(lines):
    t = lines[i].strip()
    if UNIT_RE.match(t):
        unit = t; i += 1; continue
    m = NUM_RE.match(t)
    if m and int(m.group(1)) == expected:
        stem_head = t[m.end():].strip()
        j = i + 1; block = []
        while j < len(lines):
            u = lines[j].strip()
            if is_noise(u):
                j += 1; continue
            if UNIT_RE.match(u):
                break
            m2 = NUM_RE.match(u)
            if m2 and int(m2.group(1)) == expected + 1:
                break
            block.append(u); j += 1
        ans = block[-1] if block else ''
        stem = ' '.join([stem_head] + block[:-1]).strip()
        items.append(dict(no=expected, unit=unit, stem=stem, ans=ans))
        expected += 1
        i = j; continue
    i += 1

print('parsed:', len(items), 'first/last:', items[0]['no'] if items else None, items[-1]['no'] if items else None)
gaps = [n for n in range(1, 781) if n not in {it['no'] for it in items}]
print('missing numbers:', len(gaps), gaps[:20])

json.dump(items, open(os.path.join(ROOT, 'assets', 'bank', '_items.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
