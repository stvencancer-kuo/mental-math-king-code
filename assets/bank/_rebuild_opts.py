# -*- coding: utf-8 -*-
"""
重做数值题干扰项（addsub / mul / unit / factor）
------------------------------------------------
问题：原干扰项由固定公式生成（a×10、a÷10、a+1），乱序只改位置不改大小关系，
      导致 264 道数值题的正确答案永远是四个选项里「第二小」的那个，学生不计算也能蒙对。

做法：按错因建候选池（小数点错位 / 进率错 / 粗心加减 / 数位颠倒 / 倍数与因数常见错），
      再按「目标名次」轮流取（0/1/2/3 各约 25%），让答案的大小名次均匀分布，
      「选第二小 / 不选最大」这类口诀就失效了。

用法：python _rebuild_opts.py [--dry]
"""
import re, sys, random
from decimal import Decimal, getcontext

getcontext().prec = 28
TPL = r"C:\Users\Vision\Desktop\DSH\_extract\assets\_template.html"
SEED = 20261214          # 固定种子：结果可复现
TARGET_TYPES = ("addsub", "mul", "unit", "factor")

ITEM = re.compile(r'(\{s:"(?:[^"\\]|\\.)*",a:"(?:[^"\\]|\\.)*",w:\[)([^\]]*)(\]\})')


def fmt(d):
    """Decimal -> 简洁十进制字符串（无指数、不补尾零）"""
    if d == d.to_integral_value():
        s = str(d.to_integral_value())
    else:
        s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s


def digit_shuffle(d):
    """数位颠倒：整数部分与小数部分各自反转（0.48 <-> 0.84）"""
    s = fmt(d)
    if '.' in s:
        i, f = s.split('.')
        if not i or not f:
            return None
        return Decimal(f[::-1] + '.' + i[::-1])
    return Decimal(s[::-1])


def build(a, kind):
    """按题型建候选池，返回 (below, above)"""
    below, above, seen = [], [], set()

    def push(v, lo, hi):
        if v is None or v <= 0 or v == a:
            return
        if v > hi or v < lo:
            return
        s = fmt(v)
        if not s or len(s) > 7 or s in seen:      # 选项超过 7 个字符，题卡上会挤/换行
            return
        seen.add(s)
        (above if v > a else below).append(s)

    if kind == 'unit':
        # 单位换算的错因只有一种：进率错 / 小数点错位（都是 10 的幂）
        lo, hi = a / 10000, a * 10000
        for f in (Decimal(10), Decimal(100), Decimal(1000)):
            push(a * f, lo, hi)
            push(a / f, lo, hi)
    else:
        lo, hi = a / 100, a * 100
        # 小数加减/乘法最典型的错：小数点错一位（×10 / ÷10），乘数题再多一个"忘点小数点"
        for f in ((Decimal(10),) if kind == 'addsub' else (Decimal(10), Decimal(100))):
            push(a * f, lo, hi)
            push(a / f, lo, hi)
        for d in (Decimal('0.1'), Decimal('0.2'), Decimal('0.5'), Decimal(1)):
            push(a + d, lo, hi)
            push(a - d, lo, hi)
        if a >= 10:
            # 大数才用 ±10：小数题出现 ±10 会一眼假
            push(a + 10, lo, hi)
            push(a - 10, lo, hi)
        if kind == 'mul':
            push(a * 2, lo, hi)
            push(a / 2, lo, hi)
        push(digit_shuffle(a), lo, hi)

    # 兜底：池子不够时用相邻数补（仅数值题，保证任何名次都取得到）
    n = 1
    while len(below) < 3 and n < 300:
        push(a - n * (Decimal('0.1') if a < 10 else Decimal(1)), a / 10000, a * 10000)
        n += 1
    n = 1
    while len(above) < 3 and n < 500:
        push(a + n * (Decimal('0.1') if a < 10 else Decimal(1)), a / 10000, a * 10000)
        n += 1
    return below, above


def build_factor(s, a):
    """倍数与因数：干扰项用「另一个数 / 两数之和 / 乘积 / 倍数 / 相邻数」"""
    below, above, seen = [], [], set()
    m = re.search(r'(\d+) 和 (\d+) 的(最大公因数|最小公倍数)', s)
    if not m:
        return None, None
    x, y = int(m.group(1)), int(m.group(2))
    is_gcd = m.group(3) == '最大公因数'

    def push(v):
        if v is None or v <= 1 or v == a or v in seen:
            return
        if len(str(v)) > 8:
            return
        seen.add(v)
        (above if v > a else below).append(str(v))

    common = [x, y, x * y, x + y, abs(x - y), a * 2, a * 3]
    if is_gcd:
        # 公约数的常见错答：只含其中一个数的因数、或另一个数本身；不用 a±1（不像因数的错法）
        common += [a * 4, x // 2 if x % 2 == 0 else None, y // 2 if y % 2 == 0 else None]
        for v in (x, y):
            for d in range(2, min(v, a)):
                if v % d == 0:
                    common.append(d)
    else:
        common += [a // 2, a * 2 + x, a * 10, a + 1, a - 1]
    for v in common:
        push(v)
    # 不用 ±n 硬凑：倍数与因数的干扰项必须是"看起来像那么回事"的数
    return below, above


def pick(below, above, rank):
    """取 rank 个比答案小的 + (3-rank) 个比答案大的；池子不够时自动降级"""
    need_b, need_a = rank, 3 - rank
    if len(below) < need_b:
        need_a += need_b - len(below)
        need_b = len(below)
    if len(above) < need_a:
        need_b = min(len(below), 3 - len(above))
        need_a = 3 - need_b
    b = random.sample(below, need_b)
    u = random.sample(above, need_a)
    return b + u


def achievable(below, above):
    """这道题真正能让答案排到第几（不做降级，池子不够的档位直接排除）"""
    return [r for r in range(4) if len(below) >= r and len(above) >= 3 - r]


def main():
    dry = '--dry' in sys.argv
    random.seed(SEED)
    raw = open(TPL, encoding='utf-8').read()
    lines = raw.split('\n')

    start = next(i for i, l in enumerate(lines) if l.startswith('var QDATA'))
    end = next(i for i, l in enumerate(lines) if l.startswith('var TYPES'))
    seg_of, cur = {}, None
    for i in range(start, end):
        m = re.match(r'^\s{2}(\w+)\s*:\s*\[', lines[i])
        if m:
            cur = m.group(1)
            continue
        if cur in TARGET_TYPES and ITEM.search(lines[i]):
            seg_of.setdefault(cur, []).append(i)

    changed, skipped = 0, []
    for t in TARGET_TYPES:
        idxs = seg_of.get(t, [])
        used = {0: 0, 1: 0, 2: 0, 3: 0}      # 本题型内各名次已用几次 → 优先补最少的
        for i in idxs:
            line = lines[i]
            m = ITEM.search(line)
            if not m:
                continue
            head, tail = m.group(1), m.group(3)
            a_str = re.search(r'a:"([^"]*)"', line).group(1)
            s_str = re.search(r's:"([^"]*)"', line).group(1)
            a = Decimal(a_str)
            if t == 'factor':
                below, above = build_factor(s_str, int(a))
            else:
                if a <= 0:
                    continue
                below, above = build(a, t)
            if below is None:
                skipped.append(s_str); continue
            rk = achievable(below, above)
            if not rk:
                skipped.append(s_str); continue
            # 平衡策略：在"排得到的名次"里挑用得最少的，让全库名次分布尽量均匀
            best = min(used[r] for r in rk)
            rank = random.choice([r for r in rk if used[r] == best])
            used[rank] += 1
            opts = pick(below, above, rank)
            if len(opts) != 3:
                skipped.append(s_str); continue
            # 只替换 w:[...] 这一段，行首缩进和行尾逗号必须原样保留
            newline = line[:m.start()] + head + ','.join('"%s"' % o for o in opts) + tail + line[m.end():]
            if newline != line:
                lines[i] = newline
                changed += 1

    print('改动题目数：', changed)
    if skipped:
        print('跳过：', len(skipped), skipped[:5])
    if dry:
        print('（dry-run，未写盘）')
        return
    open(TPL, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('已写回：', TPL)


if __name__ == '__main__':
    main()
