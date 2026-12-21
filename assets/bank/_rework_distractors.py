# -*- coding: utf-8 -*-
"""重做数值题(addsub/mul/unit)干扰项。
目标：去掉"答案×10 / ÷10 / ±1"这种固定套路——学生靠选项量级就能反推答案。
做法：按真实错因生成候选，并按题号轮转错因组合，让"哪几个错因同时出现"不固定。
约束：干扰项 >0、≠答案、互不重复、写法规范、与答案同为合理小数位；不修改题干与答案。
确定性：不用随机数，按题号取模轮转，可反复跑结果一致。
"""
import re, io
from decimal import Decimal, InvalidOperation

QFILE = '_qdata.js'
src = io.open(QFILE, encoding='utf-8').read()
pat = re.compile(r'(\{s:")(.*?)(",a:")(.*?)(",w:\[)(.*?)(\]\})(,?)')

def fmt(d):
    d = Decimal(d).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s or '0'

def todec(s):
    try: return Decimal(str(s).replace('−', '-'))
    except (InvalidOperation, ValueError): return None

def ok(s, ans_s, used):
    return s not in used and s != ans_s and len(s) <= 9 and Decimal(s) > 0

def decimals_places(ans_s):
    return len(ans_s.split('.')[1]) if '.' in ans_s else 0

def step_for(ans_s, b=None):
    """抄错末位的步长：优先跟第二个因数/减数的小数位，其次跟答案"""
    if b is not None and '.' in str(b):
        return Decimal(1).scaleb(-decimals_places(str(b)))
    dp = decimals_places(ans_s)
    return Decimal(1).scaleb(-dp) if dp else Decimal(1)

def assemble(groups, ans_s, rot):
    """groups: [(tag,[Decimal候选...]), ...]；rot 决定从哪个错因开始轮转。
       每个错因最多取1个，凑够3个；再不足则顺序补。"""
    used = {ans_s}
    chosen, tags = [], []
    n = len(groups)
    order = [(rot + k) % n for k in range(n)]
    for gi in order:
        if len(chosen) >= 3: break
        tag, cands = groups[gi]
        for d in cands:
            if d is None or d <= 0: continue
            s = fmt(d)
            if ok(s, ans_s, used):
                chosen.append(s); tags.append(tag); used.add(s); break
    if len(chosen) < 3:
        for gi in order:
            tag, cands = groups[gi]
            for d in cands:
                if len(chosen) >= 3: break
                if d is None or d <= 0: continue
                s = fmt(d)
                if ok(s, ans_s, used):
                    chosen.append(s); tags.append(tag + '*'); used.add(s)
            if len(chosen) >= 3: break
    return chosen[:3], tags[:3]

def addsub(stem, ans_s, idx):
    ans = todec(ans_s)
    m = re.match(r'^([\d.]+)\s*([+−-])\s*([\d.]+)\s*=\s*？', stem)
    groups = []
    if m and ans is not None:
        a, op, b = todec(m.group(1)), m.group(2), todec(m.group(3))
        sgn = 1 if op == '+' else -1
        st = step_for(ans_s, b)
        # G0 小数点没对齐：把第二个数当 10 倍/0.1 倍
        groups.append(('小数点错位', [a + sgn * b * 10, a + sgn * b / Decimal(10)]))
        # G1 看错符号：加看成减 / 减看成加
        groups.append(('符号看反', [a - b] if op == '+' else [a + b]))
        # G2 末位进退位错：答案末位 ±1 步长（同量级，学生必须真的算）
        groups.append(('进退位错', [ans + st, ans - st]))
        # G3 抄错末位：把 b 末位 ± 步长后重算
        groups.append(('抄错数字', [a + sgn * (b + st), a + sgn * (b - st)]))
        # G4 整十整百看成整数
        groups.append(('漏小数', [a + sgn * Decimal(int(b)), ans * 2, ans / 2]))
    else:
        d = step_for(ans_s); a = todec(ans_s)
        groups.append(('进退位错', [a + d, a - d]))
        groups.append(('倍数错', [a * 2, a / 2]))
    return assemble(groups, ans_s, idx % len(groups) if groups else 0)

def mul(stem, ans_s, idx):
    ans = todec(ans_s)
    groups = []
    m = re.match(r'^([\d.]+)\s*×\s*([\d.]+)\s*=\s*？', stem)
    if m and ans is not None:
        a, b = todec(m.group(1)), todec(m.group(2))
        st = step_for(ans_s, b)
        # G0 积的小数点位置数错
        groups.append(('小数点错位', [ans * 10, ans / Decimal(10), ans * 100, ans / Decimal(100)]))
        # G1 因数末位看错（同量级偏大/偏小）
        groups.append(('因数看错', [a * (b + st), a * (b - st)]))
        # G2 乘看成加
        groups.append(('符号看反', [a + b, a - b]))
        # G3 末位乘积算错 ± 步长
        groups.append(('末位算错', [ans + st, ans - st]))
        # G4 倍数错
        groups.append(('倍数错', [ans * 2, ans / Decimal(2)]))
    else:
        # "已知 A×B=C，x×y=?" 本质也是小数点点错
        if ans is not None:
            groups.append(('小数点错位', [ans * 10, ans / Decimal(10), ans * 100, ans / Decimal(100)]))
            groups.append(('倍数错', [ans * 2, ans / Decimal(2)]))
            st = step_for(ans_s)
            groups.append(('末位算错', [ans + st, ans - st]))
    return assemble(groups, ans_s, idx % len(groups) if groups else 0)

def unit(stem, ans_s, idx):
    ans = todec(ans_s)
    groups = []
    if ans is not None:
        st = step_for(ans_s)
        # 大数用更大的抄错步长，避免 500→501 这种过于弱智的干扰项
        mag = abs(ans)
        if mag >= 100: st = max(st, Decimal(10))
        elif mag >= 10: st = max(st, Decimal(1))
        # G0 进率记错一位
        groups.append(('进率记错', [ans * 10, ans / Decimal(10)]))
        # G1 进率记错两位
        groups.append(('进率记错2', [ans * 100, ans / Decimal(100)]))
        # G2 数值抄错末位（同量级）
        groups.append(('数值抄错', [ans + st, ans - st]))
        # G3 翻倍/减半
        groups.append(('倍数错', [ans * 2, ans / Decimal(2)]))
        # G4 把复名数的小数部分直接当答案（针对"1吨5千克"这类）
        mm = re.match(r'^(\d+)(吨|千克|元|米|平方米|公顷)(\d+)(千克|克|角|分|厘米|分米|平方米)(?:（|＝|=)', stem)
        if mm:
            whole = Decimal(mm.group(1)); part = Decimal(mm.group(3))
            groups.append(('复名数拆错', [whole + part, part, whole]))
    return assemble(groups, ans_s, idx % len(groups) if groups else 0)

def make_w(cat, stem, ans_s, idx):
    if cat == 'addsub': return addsub(stem, ans_s, idx)
    if cat == 'mul': return mul(stem, ans_s, idx)
    if cat == 'unit': return unit(stem, ans_s, idx)
    return None, None

cur = None
idx = {'addsub':0, 'mul':0, 'unit':0}
out_lines, log, counts = [], [], {}
for line in src.splitlines():
    mm = re.match(r'\s*(addsub|mul|unit|letter|factor)\s*:\s*\[', line)
    if mm:
        cur = mm.group(1); out_lines.append(line); continue
    m = pat.search(line)
    if m and cur in idx:
        stem, ans_s = m.group(2), m.group(4)
        i = idx[cur]; idx[cur] += 1
        w_new, tags = make_w(cur, stem, ans_s, i)
        if w_new and len(w_new) == 3:
            newline = line[:m.start()] + m.group(1) + stem + m.group(3) + ans_s + m.group(5) + \
                ','.join('"%s"' % x for x in w_new) + m.group(7) + m.group(8)  # 保留缩进与尾随逗号
            out_lines.append(newline)
            log.append((cur, stem, ans_s, w_new, tags)); counts[cur] = counts.get(cur, 0) + 1
            continue
    out_lines.append(line)

io.open(QFILE, 'w', encoding='utf-8').write('\n'.join(out_lines) + '\n')
print('重写题数：', counts)
for cat in ('addsub', 'mul', 'unit'):
    print('\n===== %s 抽检第 0,1,2,5,9 题（看错因组合是否轮转）=====' % cat)
    picks = [x for x in log if x[0] == cat]
    for j in (0, 1, 2, 5, 9):
        if j < len(picks):
            c, s, a, w, t = picks[j]
            print('  #%-2d %-26s a=%-8s w=%-26s 错因=%s' % (j, s, a, '/'.join(w), '/'.join(t)))
