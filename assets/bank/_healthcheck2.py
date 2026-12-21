# -*- coding: utf-8 -*-
"""体检2：验证 addsub / mul 的答案是否等于题干算式结果；统计干扰项模式是否机械固定。只读。"""
import re
from decimal import Decimal, InvalidOperation

src = open('_qdata.js', encoding='utf-8').read()
# 按类别切块
blocks = {}
cur = None
for line in src.splitlines():
    m = re.match(r'\s*(addsub|mul|unit|letter|factor)\s*:\s*\[', line)
    if m:
        cur = m.group(1); blocks[cur] = []; continue
    if cur and re.match(r'\s*\]', line):
        cur = None; continue
    if cur:
        for mm in re.finditer(r'\{s:"(.*?)",a:"(.*?)",w:\[(.*?)\]\}', line):
            ws = re.findall(r'"(.*?)"', mm.group(3))
            blocks[cur].append((mm.group(1), mm.group(2), ws))

def dec(s):
    try: return Decimal(s.replace('−','-').replace('×','*'))
    except Exception: return None

def verify(stem, ans):
    """解析 x+y / x−y / x×y = ? 验证答案"""
    m = re.match(r'^([\d.]+)\s*([+−\-×])\s*([\d.]+)\s*=\s*？', stem)
    if not m: return None
    a, op, b = dec(m.group(1)), m.group(2), dec(m.group(3))
    da = dec(ans)
    if a is None or b is None or da is None: return None
    if op == '+': r = a + b
    elif op in ('−','-'): r = a - b
    elif op == '×': r = a * b
    else: return None
    return (r == da, r)

for cat in ('addsub','mul'):
    items = blocks.get(cat, [])
    bad = []; checked = 0; unver = 0
    for s, a, w in items:
        v = verify(s, a)
        if v is None: unver += 1; continue
        checked += 1
        if not v[0]: bad.append((s, a, str(v[1]), w))
    print(f'[{cat}] 共{len(items)} 验证{checked} 未覆盖{unver} 答案错误{len(bad)}')
    for x in bad[:40]: print('   ', x)

# 干扰项模式统计：在数值题里，干扰项是否恰好是 答案×10/÷10/±1
def patterns(cat):
    stat = {'x10':0,'div10':0,'plus1':0,'minus1':0,'x100':0,'other':0}
    n = 0
    for s, a, w in blocks.get(cat, []):
        da = dec(a)
        if da is None: continue
        n += 1
        for ww in w:
            dw = dec(ww)
            if dw is None: stat['other']+=1; continue
            if dw == da*10: stat['x10']+=1
            elif dw == da/10: stat['div10']+=1
            elif dw == da+1: stat['plus1']+=1
            elif dw == da-1: stat['minus1']+=1
            elif dw == da*100: stat['x100']+=1
            else: stat['other']+=1
    print(f'[{cat}] 干扰项分布(题{n}):', stat)
for c in ('addsub','mul','unit'):
    patterns(c)
