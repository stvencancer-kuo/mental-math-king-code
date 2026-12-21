# -*- coding: utf-8 -*-
"""题库自动体检：干扰项数量/重复/等于答案、以及数值题答案与干扰项的数值合理性。只读，不改数据。"""
import re, sys
from decimal import Decimal, InvalidOperation

src = open('_qdata.js', encoding='utf-8').read()
pat = re.compile(r'\{s:"(.*?)",a:"(.*?)",w:\[(.*?)\]\}')
items = []
for m in pat.finditer(src):
    ws = re.findall(r'"(.*?)"', m.group(3))
    items.append((m.group(1), m.group(2), ws))

print('题目总数:', len(items))

bad_len = [x for x in items if len(x[2]) != 3]
print('干扰项不是3个:', len(bad_len))
for x in bad_len[:20]: print('   ', x)

dup_ans = [x for x in items if x[1] in x[2]]
print('干扰项含答案:', len(dup_ans))
for x in dup_ans[:30]: print('   ', x)

dup_in = [x for x in items if len(set(x[2])) < len(x[2])]
print('干扰项内部重复:', len(dup_in))
for x in dup_in[:30]: print('   ', x)

# 数值题：答案与干扰项都应能转成 Decimal；检查干扰项与答案是否数值相等（不同写法）
def dec(s):
    try: return Decimal(s.replace('−','-'))
    except (InvalidOperation, ValueError): return None

num_eq = []
for s, a, ws in items:
    da = dec(a)
    if da is None: continue
    for w in ws:
        dw = dec(w)
        if dw is not None and dw == da and w != a:
            num_eq.append((s, a, w))
print('干扰项与答案数值相等(写法不同):', len(num_eq))
for x in num_eq[:30]: print('   ', x)

# 干扰项含非数值字符（针对纯数值答案题）
nonnum = []
for s, a, ws in items:
    if dec(a) is None: continue   # 只看数值答案题
    for w in ws:
        if dec(w) is None:
            nonnum.append((s, a, w))
print('数值题里干扰项非数值:', len(nonnum))
for x in nonnum[:30]: print('   ', x)
