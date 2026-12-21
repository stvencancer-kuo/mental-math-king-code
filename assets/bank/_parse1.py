# -*- coding: utf-8 -*-
"""从《五年级上册计算专项题库（780题）》PDF 文本里抽取题目，按 7 类重组，并生成选择题干扰项。"""
import re, json, os, math
from decimal import Decimal

ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
RAW = os.path.join(ROOT, 'assets', 'bank', '_raw_text.txt')
lines = open(RAW, encoding='utf-8').read().split('\n')

UNIT_RE = re.compile(r'^(U\d-\d\d|C\d-\d\d|M-\d\d|Z-\d\d)$')
ITEM_RE = re.compile(r'^(\d{1,3})\.(?=\D)\s*(.*)$')

items = []
unit = None
i = 0
while i < len(lines):
    l = lines[i].strip()
    m = UNIT_RE.match(l)
    if m:
        unit = m.group(1); i += 1; continue
    m = ITEM_RE.match(l)
    if m:
        no = int(m.group(1)); stem_head = m.group(2).strip()
        j = i + 1; block = []
        while j < len(lines):
            t = lines[j].strip()
            if ITEM_RE.match(t) or UNIT_RE.match(t) or t.startswith('===== PAGE'):
                break
            if t.startswith('五上计算专项题库') or re.match(r'^\d+\s*/\s*21$', t):
                j += 1; continue
            if t:
                block.append(t)
            j += 1
        ans = block[-1] if block else ''
        mid = block[:-1]
        stem = ' '.join([stem_head] + mid).strip()
        items.append(dict(no=no, unit=unit, stem=stem, ans=ans))
        i = j; continue
    i += 1

print('parsed items:', len(items))
missing = [it for it in items if not it['ans']]
print('no answer:', len(missing), [it['no'] for it in missing][:10])

# ---------------- 分类 ----------------
UNIT_WORDS = ['千米','米','分米','厘米','毫米','克','千克','吨','元','角','分',
              '平方米','平方分米','平方厘米','平方千米','公顷','升','毫升']

def num_of(s):
    s = s.replace('−', '-').strip()
    m = re.match(r'^(-?\d+(?:\.\d+)?)', s)
    return float(m.group(1)) if m else None

def has_letter(s):
    return bool(re.search(r'[a-z]', s))

def classify(it):
    u, s, a = it['unit'], it['stem'], it['ans']
    # 图形面积/底高
    if re.search(r'平行四边形|三角形|梯形|阴影|组合图形|求下面', s):
        return 'poly'
    if '∠' in s or '锐角' in s or '内角' in s:
        return 'tri'
    if has_letter(s) and '×' in s:
        return 'letter'
    if ('因数' in s or '倍数' in s) and not has_letter(s):
        return 'factor'
    if ('(' in s or '（' in s) and any(w in s for w in UNIT_WORDS) and '=' in s:
        return 'unit'
    if re.match(r'^-?\d+(?:\.\d+)?\s*[+−+\-×]\s*-?\d+(?:\.\d+)?\s*=?\s*$', s):
        return 'mul' if '×' in s else 'addsub'
    return None

for it in items:
    it['cat'] = classify(it)

from collections import Counter
print(Counter([it['cat'] for it in items]))
json.dump(items, open(os.path.join(ROOT,'assets','bank','_items.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
