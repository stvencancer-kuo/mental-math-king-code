# -*- coding: utf-8 -*-
"""
题库自动体检
============
跑一遍就能知道题库有没有退化。建议每次改题库后执行：

    python _check_quality.py

检查项
  1. 结构：每题 1 答案 + 3 干扰项，四项互不相同、非空、答案不在干扰项里
  2. 正确性：小数加减/乘法的答案按题干重算；最大公因数/最小公倍数重算
  3. 名次分布【关键】：把答案与三个干扰项按大小排序，看答案排第几。
     如果某一类题有 >40% 的答案都落在同一个名次，说明"不用算也能蒙对"，判 FAIL。
  4. 重复题：题干完全相同、或交换操作数后相同的题
  5. 选项长度：超过 10 个字符的选项在题卡上会换行/溢出
退出码：0 = 全部通过；1 = 有 FAIL 项
"""
import re, sys, math, collections
from decimal import Decimal

TPL = r"C:\Users\Vision\Desktop\DSH\_extract\assets\_template.html"
NUMERIC = ("addsub", "mul", "unit")
RANK_LIMIT = 0.40          # 单个名次占比上限（均匀应为 25%）

ITEM = re.compile(r'\{s:"((?:[^"\\]|\\.)*)",a:"((?:[^"\\]|\\.)*)",w:\[(.*?)\]\}')


def load(path=TPL):
    lines = open(path, encoding='utf-8').read().split('\n')
    start = next(i for i, l in enumerate(lines) if l.startswith('var QDATA'))
    end = next(i for i, l in enumerate(lines) if l.startswith('var TYPES'))
    marks, cur, data, line_of = [], None, {}, {}
    for i in range(start, end):
        m = re.match(r'^\s{2}(\w+)\s*:\s*\[', lines[i])
        if m:
            cur = m.group(1); data[cur] = []; line_of[cur] = []
            continue
        m2 = ITEM.search(lines[i])
        if cur and m2:
            ws = re.findall(r'"((?:[^"\\]|\\.)*)"', m2.group(3))
            data[cur].append((m2.group(1), m2.group(2), ws))
            line_of[cur].append(i + 1)
    return data, line_of


def content_key(s):
    s = s.replace(' ', '').replace('？', '').replace('（　）', '')
    m = re.match(r'^([\d.]+)([×+−-])([\d.]+)', s)
    if m:
        return '×'.join(sorted([m.group(1), m.group(3)])) + s[m.end():]
    m = re.match(r'^(\d+)和(\d+)的', s)
    if m:
        return '和'.join(sorted([m.group(1), m.group(2)])) + s[m.end():]
    return s


def rank_of(a, ws):
    try:
        vals = [Decimal(a)] + [Decimal(w) for w in ws]
    except Exception:
        return None
    if len(set(vals)) != 4:
        return None
    return sorted(vals).index(Decimal(a))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else TPL
    data, line_of = load(path)
    fails, warns = [], []

    # ---- 1. 结构 ----
    for t, items in data.items():
        for k, (s, a, ws) in enumerate(items):
            ln = line_of[t][k]
            tag = f'[{t}] L{ln} 「{s}」'
            if len(ws) != 3:
                fails.append(f'{tag} 干扰项不是 3 个（{len(ws)}）')
            if not a or not s:
                fails.append(f'{tag} 题干或答案为空')
            if a in ws:
                fails.append(f'{tag} 答案出现在干扰项里')
            if len(set(ws)) != len(ws):
                fails.append(f'{tag} 干扰项重复：{ws}')
            if any((not w) for w in ws):
                fails.append(f'{tag} 有空干扰项')
            for v in [a] + ws:
                if len(v) > 10:
                    warns.append(f'{tag} 选项过长（{len(v)} 字符）：{v}')

    # ---- 2. 正确性（数值计算题）----
    for t in ('addsub', 'mul'):
        for k, (s, a, ws) in enumerate(data[t]):
            expr = re.split(r'[=＝]|（', s)[0].replace(' ', '').replace('×', '*').replace('−', '-')
            m = re.fullmatch(r'(-?\d*\.?\d+)([+\-*])(-?\d*\.?\d+)', expr)
            if not m:
                continue                      # 「已知…」类多步题跳过
            x, op, y = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
            v = x + y if op == '+' else (x - y if op == '-' else x * y)
            if v != Decimal(a):
                fails.append(f'[{t}] L{line_of[t][k]} 「{s}」答案 {a} 应为 {v}')

    for k, (s, a, ws) in enumerate(data['factor']):
        m = re.search(r'(\d+) 和 (\d+) 的(最大公因数|最小公倍数)', s)
        if not m:
            warns.append(f'[factor] L{line_of["factor"][k]} 题干格式没识别：{s}')
            continue
        x, y = int(m.group(1)), int(m.group(2))
        v = math.gcd(x, y) if m.group(3) == '最大公因数' else x * y // math.gcd(x, y)
        if str(v) != a:
            fails.append(f'[factor] L{line_of["factor"][k]} 「{s}」答案 {a} 应为 {v}')

    # ---- 3. 名次分布【关键】----
    print('\n答案大小名次分布（0=最小，3=最大；均匀应为各 25%）')
    print('-' * 62)
    overall = collections.Counter()
    for t in NUMERIC + ('factor',):
        c = collections.Counter()
        for (s, a, ws) in data[t]:
            r = rank_of(a, ws)
            if r is None:
                fails.append(f'[{t}] 「{s}」选项数值无法比较（可能有重复值）')
                continue
            c[r] += 1
        n = sum(c.values())
        dist = '  '.join(f'{r}:{c[r] * 100 // n:>2}%' for r in range(4))
        print(f'  {t:<8} n={n:<4} {dist}')
        for r in range(4):
            if n and c[r] / n > RANK_LIMIT:
                fails.append(f'[{t}] 有 {c[r]}/{n}（{c[r]*100//n}%）的答案排第 {r} 位，'
                             f'超过 {int(RANK_LIMIT*100)}% 上限 → 可被口诀蒙对')
        overall.update(c)
        if t != 'factor':
            # 数值题单独再查一条：答案绝不该清一色同一边
            if c[0] + c[1] == n or c[2] + c[3] == n:
                fails.append(f'[{t}] 答案全部偏小或全部偏大')
    n = sum(overall.values())
    print(f'  {"合计":<8} n={n:<4} ' + '  '.join(f'{r}:{overall[r]*100//n:>2}%' for r in range(4)))

    # ---- 4. 重复题 ----
    stems = [(t, s) for t in data for (s, a, ws) in data[t]]
    dup = [k for k, v in collections.Counter(s for _, s in stems).items() if v > 1]
    key = [(t, content_key(s)) for t, s in stems]
    cdup = [k for k, v in collections.Counter(k for _, k in key).items() if v > 1]
    if dup:
        fails.append('题干完全重复：' + '；'.join(dup[:5]))
    if cdup:
        warns.append('内容重复（操作数顺序不同）：' + '；'.join(list(dict.fromkeys(cdup))[:6]))

    # ---- 5. 汇总 ----
    total = sum(len(v) for v in data.values())
    print('\n' + '=' * 62)
    print(f'题量：{total}  ' + '  '.join(f'{t}={len(v)}' for t, v in data.items()))
    if warns:
        print(f'\n提醒 {len(warns)} 条：')
        for w in warns[:10]:
            print('  · ' + w)
        if len(warns) > 10:
            print(f'  … 其余 {len(warns) - 10} 条略')
    if fails:
        print(f'\n不通过 {len(fails)} 条：')
        for f in fails[:20]:
            print('  ✗ ' + f)
        if len(fails) > 20:
            print(f'  … 其余 {len(fails) - 20} 条略')
        print('\n结果：FAIL')
        return 1
    print('\n结果：PASS（结构 / 答案 / 名次分布 / 重复题 全部通过）')
    return 0


if __name__ == '__main__':
    sys.exit(main())
