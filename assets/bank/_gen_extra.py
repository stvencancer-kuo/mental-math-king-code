# -*- coding: utf-8 -*-
"""从三页课本口算（第5课时/第6课时/整理与复习）生成新课题目，输出 _extra_bank.json"""
import json, os, re
from decimal import Decimal

ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'

# (页码, 题目)  —— 按图片逐题录入
ITEMS = [
    # 第 29 页（第5课时 手拉手）口算 24 题
    ('p29', '400×0.6'), ('p29', '14×0.3'), ('p29', '7.3×0.3'), ('p29', '0.08×50'),
    ('p29', '4−2.1'), ('p29', '8.9−2.8'), ('p29', '5.03×4'), ('p29', '0.2×0.07'),
    ('p29', '1.5×60'), ('p29', '21.7×0.01'), ('p29', '0.08×7'), ('p29', '48×0.2'),
    ('p29', '12+3.7'), ('p29', '0.29×200'), ('p29', '6.67+0.03'),
    ('p29', '3×0.9'), ('p29', '0.5×0.4'), ('p29', '0.06×0.09'),
    ('p29', '0.1−0.02'), ('p29', '0.14×0.6'), ('p29', '2.7+7.1'),
    # 第 31 页（整理与复习）口算 24 题
    ('p31', '0.3×7'), ('p31', '3×1.01'), ('p31', '0.8×0.8'), ('p31', '2.4×5'),
    ('p31', '7.3×0.2'), ('p31', '400×0.5'), ('p31', '1.9×0.3'), ('p31', '0.02×0.6'),
    ('p31', '1.5×5'), ('p31', '6.6×0.1'), ('p31', '0.8×0.25'), ('p31', '42×0.2'),
    ('p31', '80×2.1'), ('p31', '1.4×7'), ('p31', '1.99×100'),
    ('p31', '9×0.07'), ('p31', '170×0.1'), ('p31', '3.06×0.2'),
    ('p31', '2.6×0.4'), ('p31', '4×0.24'),
    # 第 30 页（第6课时 购物）口算 24 题
    ('p30', '0.4×7'), ('p30', '6×0.05'), ('p30', '1.02×40'), ('p30', '0.23×0.03'),
    ('p30', '600×0.8'), ('p30', '43+0.52'), ('p30', '1.5×0.6'), ('p30', '2.5×0.4'),
    ('p30', '100×0.75'), ('p30', '4.2×0.4'), ('p30', '6×1.6'),
    ('p30', '3.6×20'), ('p30', '9.1−7'), ('p30', '0.98−0.02'), ('p30', '0.04×0.2'),
    ('p30', '1.25×0.8'), ('p30', '0.3×0.5'), ('p30', '4.06×0.2'), ('p30', '10.3×0.3'),
    ('p30', '7.8−4.6'), ('p30', '0.9×0.4'), ('p30', '0.14×5'),
]

# 明确不收的（两步混合、纯除法、含 0 的平凡题），以及理由
SKIP = {
    '0×3.7+4.2': '两步混合',
    '3.9×10÷10': '两步混合（点移动）',
    '25×0.24×4': '三数相乘，口算步骤多',
    '12−12×0.5': '两步混合',
    '6×0.2+0.8': '两步混合',
    '22÷100': '小数除法，不属现有题型',
    '10−2.3−2.7': '两步连减',
    '0×53.4': '含 0 的平凡题，无区分度',
    '12.3÷10': '小数除法，不属现有题型',
}

def fmt(d):
    d = Decimal(d).normalize()
    s = format(d, 'f')
    return (s.rstrip('0').rstrip('.') if '.' in s else s) or '0'

def calc(expr):
    m = re.fullmatch(r'(\d+(?:\.\d+)?)([×+−-])(\d+(?:\.\d+)?)', expr)
    a, op, b = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
    if op == '×':
        return a * b, 'mul'
    if op == '+':
        return a + b, 'addsub'
    return a - b, 'addsub'

def opts_for(ans, cat):
    pool = ([ans * 10, ans / 10, ans * 100, ans + 1] if ans < 1
            else [ans * 10, ans / 10, ans + 1, ans - 1])
    out = []
    for v in pool:
        v = Decimal(v)
        if v <= 0:
            continue
        s = fmt(v)
        if s == fmt(ans) or s in out or len(s) > 7:
            continue
        out.append(s)
    return out[:3]

extra = {'addsub': [], 'mul': []}
skipped = []
seen = set()
for page, expr in ITEMS:
    if expr in SKIP:
        skipped.append([expr, SKIP[expr]])
        continue
    ans, cat = calc(expr)
    stem = expr + '= ？'
    if stem in seen:
        continue
    seen.add(stem)
    o = opts_for(ans, cat)
    if len(o) < 3:
        skipped.append([expr, '凑不出 3 个干扰项'])
        continue
    extra[cat].append({'stem': stem, 'ans': fmt(ans), 'opts': o, 'from': page})

json.dump(extra, open(os.path.join(ROOT, 'assets', 'bank', '_extra_bank.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

for k in ('addsub', 'mul'):
    print('==', k, len(extra[k]))
    for it in extra[k]:
        print('  ', it['stem'], '=>', it['ans'], '|', ' / '.join(it['opts']))
print('skipped', len(skipped))
for s in skipped:
    print('  ', s[0], '-', s[1])
