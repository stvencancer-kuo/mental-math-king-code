# -*- coding: utf-8 -*-
"""
扩充「倍数与因数」题库（GCD / LCM）。
- 不依赖教材：最大公因数/最小公倍数是定义明确的运算，用 math.gcd/lcm 程序化生成并验算。
- 与现有题去重（题干完全一致、或两操作数交换后相同）。
- 干扰项按典型错因生成，并控制「答案在四选项中的大小名次」均匀分布，避免被口诀蒙对。
- 固定随机种子，可复现。

用法（在任意目录）：
    python _gen_factor_extra.py --dry     # 只预览，不写文件
    python _gen_factor_extra.py           # 生成新题并写回 _bank_final.json + 重建 _qdata.js + 替换模板 QDATA
"""
import os, re, sys, json, math, random, io, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # assets/
PROJ = os.path.dirname(ROOT)                       # 项目根
BANK = os.path.join(HERE, '_bank_final.json')
QDATA = os.path.join(HERE, '_qdata.js')
TPL = os.path.join(ROOT, '_template.html')

SEED = 20261217
random.seed(SEED)
TARGET_ADD = 42                                    # 新增题数（GCD / LCM 交替）


def fmt(s):
    return s.replace(' ?', '= ？') if s.endswith(' ?') else s


def content_key(stem):
    m = re.match(r'^(\d+) 和 (\d+) 的', stem)
    if m:
        return '和'.join(sorted([m.group(1), m.group(2)])) + stem[m.end():]
    return stem


def distractors_gcd(x, y, g, want_rank):
    """为最大公因数生成 3 个干扰项，使 g 的名次 == want_rank（0..3）。
       典型错因：把公因数当成其中一数、相邻数、倍数。"""
    cands = set()
    for v in (g * 2, g + 1, max(1, g - 1), x if x != g else y,
              y if y != g else x, g * 3, g + 2, max(1, g - 2), g * x, g * y):
        if v > 0 and v != g and len(str(v)) <= 10:
            cands.add(v)
    nums = sorted(cands)
    return _pick_by_rank(nums, g, want_rank)


def distractors_lcm(x, y, l, want_rank):
    """为最小公倍数生成干扰项：典型错因是当成两数乘积、其中一数、乘积的一半/2 倍。"""
    prod = x * y
    cands = set()
    for v in (prod, l // 2 if l % 2 == 0 else l * 2, l * 2, x if x != l else y,
              y if y != l else x, l + 1, max(1, l - 1), l * 3,
              prod // 2 if prod % 2 == 0 else prod * 2):
        if v > 0 and v != l and len(str(v)) <= 10:
            cands.add(v)
    nums = sorted(cands)
    return _pick_by_rank(nums, l, want_rank)


def _pick_by_rank(nums, ans, want):
    below = [v for v in nums if v < ans]
    above = [v for v in nums if v > ans]
    if want == 0:
        pick = random.sample(above, 3) if len(above) >= 3 else None
    elif want == 3:
        pick = random.sample(below, 3) if len(below) >= 3 else None
    elif want == 1:
        pick = [random.choice(below)] + random.sample(above, 2) if len(below) >= 1 and len(above) >= 2 else None
    else:
        pick = random.sample(below, 2) + [random.choice(above)] if len(below) >= 2 and len(above) >= 1 else None
    if not pick or len(set(pick + [ans])) != 4:
        return None
    return [str(v) for v in pick]


def gen_pairs():
    pairs = []
    for x in range(4, 61):
        for y in range(4, 61):
            if x < y:
                pairs.append((x, y))
    random.shuffle(pairs)
    return pairs


def rank_of(a, ws):
    v = [int(a)] + [int(w) for w in ws]
    if len(set(v)) != 4:
        return -1
    return sorted(v).index(int(a))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry', action='store_true')
    args = ap.parse_args()

    d = json.load(open(BANK, encoding='utf-8'))
    have = {content_key(it['stem']): True for it in d['factor']}
    # 幂等：题库已达标（原 18 + 新增 42 = 60）就不再扩，避免每次运行重复追加。
    target_total = 18 + TARGET_ADD
    if len(d['factor']) >= target_total:
        print(f'factor 已有 {len(d["factor"])} 题，达到目标 {target_total}，无需扩充。')
        return

    ranks = [0, 1, 2, 3] * (TARGET_ADD // 4) + [0, 1][:TARGET_ADD % 4]
    random.shuffle(ranks)

    new = []
    pairs = gen_pairs()
    for want in ranks:
        # rank=0（答案最小）用 GCD：GCD 值小，容易找 3 个比它大的干扰项；
        # rank=3（答案最大）用 LCM：LCM 值大，容易找 3 个比它小的干扰项（x/y/乘积之半等）；
        # rank=1/2 交替出题，保持两类题量平衡。
        if want == 3:
            prefer_gcd = False
        elif want == 0:
            prefer_gcd = True
        else:
            n_g = sum(1 for q in new if '最大公因数' in q['stem'])
            n_l = len(new) - n_g
            prefer_gcd = (n_g <= n_l)
        # 每一题都独立遍历完整数对表：同一数对可分别出 GCD 题和 LCM 题，互不消耗。
        made = None
        for x, y in pairs:
            is_gcd = prefer_gcd
            g = math.gcd(x, y)
            l = x * y // g
            if is_gcd:
                if g == 1 or x <= 9:       # 答案恒 1 太机械、x 太小偏简单
                    continue
                ws = distractors_gcd(x, y, g, want)
                if not ws:
                    continue
                stem = f'{x} 和 {y} 的最大公因数是（　）'
                ans = str(g)
            else:
                if x <= 6:
                    continue
                ws = distractors_lcm(x, y, l, want)
                if not ws:
                    continue
                stem = f'{x} 和 {y} 的最小公倍数是（　）'
                ans = str(l)
            if content_key(stem) in have:
                continue
            have[content_key(stem)] = True
            made = {'no': 0, 'sub': '倍数与因数', 'stem': stem, 'ans': ans, 'opts': ws}
            break
        if made:
            new.append(made)

    dist = {i: 0 for i in range(4)}
    for q in new:
        dist[rank_of(q['ans'], q['opts'])] += 1
    print(f'新增 {len(new)} 题，答案名次分布：{dist}')
    for q in new[:8]:
        print(' ', q['stem'], '=>', q['ans'], q['opts'], 'rank', rank_of(q['ans'], q['opts']))

    if args.dry:
        return
    if len(new) < 30:
        raise RuntimeError(f'新增题数偏少（{len(new)}），未写入')

    d['factor'].extend(new)
    json.dump(d, open(BANK, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # 关键：其它 4 类的干扰项在历史脚本里做过"按错因重排"，_bank_final.json 的 opts 是重排前的原始顺序。
    # 所以绝不能用 _bank_final.json 重建整个 QDATA；只从快照取其它 4 类，只重建 factor 块。
    base = io.open(os.path.join(HERE, '_qdata_base.js'), encoding='utf-8').read().rstrip()
    esc = lambda t: t.replace('\\', '\\\\').replace('"', '\\"')
    rows = []
    for it in d['factor']:
        s = fmt(it['stem']); w = it['opts']
        rows.append('    {s:"%s",a:"%s",w:["%s","%s","%s"]}' % (esc(s), esc(it['ans']), esc(w[0]), esc(w[1]), esc(w[2])))
    factor_block = '  factor: [\n' + ',\n'.join(rows) + '\n  ],\n};'
    js = base + '\n' + factor_block
    io.open(QDATA, 'w', encoding='utf-8').write(js)

    # 只替换 QDATA 整块（其它代码块保持不动）
    s = io.open(TPL, encoding='utf-8').read()
    a = s.index('var QDATA = {')
    b = s.index('var TYPES')
    s = s[:a] + js + '\n\n' + s[b:]
    io.open(TPL, 'w', encoding='utf-8').write(s)

    print('已写回：_bank_final.json / _qdata.js / _template.html')
    print('factor 总数：', len(d['factor']))


if __name__ == '__main__':
    main()
