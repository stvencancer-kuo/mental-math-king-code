# -*- coding: utf-8 -*-
"""780 题 -> 7 类选择题（带校验与干扰项）。"""
import re, json, os
from decimal import Decimal, InvalidOperation

ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
items = json.load(open(os.path.join(ROOT, 'assets', 'bank', '_items.json'), encoding='utf-8'))

def clean(s):
    return re.sub(r'\s+', '', s.replace('\u3000', ' '))

def fnum(s):
    s = s.replace('−', '-')
    m = re.match(r'^(-?\d+(?:\.\d+)?)', s)
    try:
        return Decimal(m.group(1)) if m else None
    except InvalidOperation:
        return None

def fmt(d):
    d = Decimal(d).normalize()
    s = format(d, 'f')
    return (s.rstrip('0').rstrip('.') if '.' in s else s) or '0'

def sig(s):
    return len(s.replace('.', '').replace('-', '').lstrip('0'))

CATS = {'addsub':'小数加减法','mul':'小数乘法','unit':'单位换算',
        'letter':'用字母表示','poly':'多边形的面积','factor':'倍数与因数'}

UNIT_ONLY = {'U1-01','U1-02','U5-10','U5-11','U6-01'}
TRI_UNITS = {'U2-01','U2-02','U2-05','U2-06'}
LETTER_UNITS = {'U4-03','U4-04'}
POLY_UNITS = {'U5-03','U5-04','U5-05','U5-06','U5-07','U5-08','U5-12','U5-13','U6-02','U6-03','M-01'}
FACTOR_UNITS = {'U7-07','U7-08'}

SIMPLE = re.compile(r'^(-?\d+(?:\.\d+)?)([+−+\-×])(-?\d+(?:\.\d+)?)=?$')

def opts_from(vals, ans_s):
    out = []
    for v in vals:
        if v is None or v <= 0:
            continue
        s = fmt(v)
        if s == ans_s or s in out or len(s) > 8:
            continue
        out.append(s)
    return out

def num_opts(ans, kind='plain'):
    ans_s = fmt(ans)
    vals = [ans*2, ans/2, ans+10] if kind == 'poly' else [ans*10, ans/10, ans+1, ans-1]
    return opts_from(vals, ans_s)

def unit_opts(ans):
    ans_s = fmt(ans)
    return opts_from([ans*10, ans/10, ans*100, ans/100], ans_s)

def tri_opts(ans):
    ans_s = fmt(ans)
    return opts_from([Decimal(180)-ans, ans+10, ans-10, Decimal(90)-ans], ans_s)

def letter_opts(ans):
    """按书写规则造 3 个像样的错误写法"""
    cand = []
    m = re.match(r'^(\d*)([a-z]+)(²?)$', ans)
    mpar = re.match(r'^(\d*)\(([a-z])\+([a-z])\)$', ans)
    if mpar:
        coef, x, y = mpar.group(1), mpar.group(2), mpar.group(3)
        cand += [f'{x}+{y}', f'{coef}+{x}+{y}', f'{coef}{x}+{y}']
    elif m:
        coef, letters, sq = m.group(1), m.group(2), m.group(3)
        if sq:
            cand += [letters, (coef or '2') + letters, (coef or '1') + '+' + letters + sq]
        else:
            cand += [letters, (coef or '1') + '+' + letters,
                     str(int(coef or 1) + 1) + letters]
    elif '+' in ans or '-' in ans:
        terms = re.split(r'([+\-])', ans)
        head, last = terms[0], terms[-1]
        m1 = re.match(r'^(\d*)([a-z]+)$', head)
        m2 = re.match(r'^(\d*)([a-z]+)$', last)
        if m1 and m2:
            cand.append(m1.group(2) + ''.join(terms[1:]))        # 漏首项系数
            cand.append(head + ''.join(terms[1:-1]) + m2.group(1))  # 漏末项字母
            coefs = re.findall(r'\d+', ans)
            if len(coefs) == 2:
                cand.append(str(int(coefs[0]) + int(coefs[1])) + m1.group(2) + '+' + last)
        elif m1:
            cand.append(m1.group(2) + ''.join(terms[1:]))
            cand.append(head)
            cand.append(m1.group(2) + '+' + last)
    out = []
    for c in cand:
        if c and c != ans and c not in out and len(c) <= 10 and not c.endswith(('+', '-')):
            out.append(c)
    return out

def check_poly(stem, ans_val, unit):
    """只保留能按公式核对通过的图形面积题"""
    n = [Decimal(x) for x in re.findall(r'\d+(?:\.\d+)?', stem)]
    if '平行四边形' in stem:
        if '面积是多少' in stem and '底是' in stem and '高是' in stem and len(n) >= 2:
            return abs(n[0]*n[1] - ans_val) < Decimal('0.01')
        if '底是多少' in stem and '面积是' in stem and '高是' in stem and len(n) >= 2:
            return abs(n[0]/n[1] - ans_val) < Decimal('0.01')
        if '高是多少' in stem and '面积是' in stem and '底是' in stem and len(n) >= 2:
            return abs(n[0]/n[1] - ans_val) < Decimal('0.01')
    if '三角形' in stem:
        if '面积是多少' in stem and '底是' in stem and '高是' in stem and len(n) >= 2:
            return abs(n[0]*n[1]/2 - ans_val) < Decimal('0.01')
        if '底是多少' in stem and '面积是' in stem and '高是' in stem and len(n) >= 2:
            return abs(n[0]*2/n[1] - ans_val) < Decimal('0.01')
        if '高是多少' in stem and '面积是' in stem and '底是' in stem and len(n) >= 2:
            return abs(n[0]*2/n[1] - ans_val) < Decimal('0.01')
    if '梯形' in stem and len(n) >= 3:
        if '面积是多少' in stem and '上底是' in stem and '下底是' in stem and '高是' in stem:
            return abs((n[0]+n[1])*n[2]/2 - ans_val) < Decimal('0.01')
        if '下底是多少' in stem and '面积是' in stem and '上底是' in stem and '高是' in stem:
            return abs(n[0]*2/n[2] - n[1] - ans_val) < Decimal('0.01')
        if '上底是多少' in stem and '面积是' in stem and '下底是' in stem and '高是' in stem:
            return abs(n[0]*2/n[2] - n[1] - ans_val) < Decimal('0.01')
        if '高是多少' in stem and '面积是' in stem and '上底是' in stem and '下底是' in stem:
            return abs(n[0]*2/(n[1]+n[2]) - ans_val) < Decimal('0.01')
    return False

result = {k: [] for k in CATS}
skip = {'trivial':0,'verify':0,'few':0,'other':0}

for it in items:
    u, stem, ans, no = it['unit'], clean(it['stem']), it['ans'].strip(), it['no']
    stem = stem.replace('(　)','（　）').replace('()','（　）')
    cat, ans_s, opts, sub = None, None, None, None

    # 用户点名剔除的两类：
    # 1) 已知梯形面积求上底/下底（两步逆运算，超出口算范围）
    if '梯形' in stem and '面积是' in stem and ('上底是多少' in stem or '下底是多少' in stem):
        skip['other'] += 1; continue
    # 3) 已知面积、上底、下底求高（同样两步逆运算，用户要求整类删除）
    if '梯形' in stem and '面积是' in stem and '高是多少' in stem:
        skip['other'] += 1; continue
    # 2) 「一个锐角=55°，另一个锐角=」——题干没写「直角三角形」，条件不足无法作答
    if '另一个锐角' in stem:
        skip['other'] += 1; continue

    ps = SIMPLE.match(stem)
    known = re.match(r'^已知(\d+(?:\.\d+)?)×(\d+(?:\.\d+)?)=(\d+(?:\.\d+)?)，(\d+(?:\.\d+)?)×(\d+(?:\.\d+)?)=?（　）$', stem)
    if known:
        base_a, base_b, base_p = Decimal(known.group(1)), Decimal(known.group(2)), Decimal(known.group(3))
        qa, qb = Decimal(known.group(4)), Decimal(known.group(5))
        if base_a * base_b == base_p:
            res = base_p * (qa / base_a) * (qb / base_b)
            pdf = fnum(ans)
            if pdf is not None and abs(res - pdf) < Decimal('0.000001'):
                cat, ans_s, opts = 'mul', fmt(pdf), num_opts(pdf)
                sub = CATS[cat]
                stem = f'已知 {known.group(1)}×{known.group(2)}={known.group(3)}，{known.group(4)}×{known.group(5)}=（　）'
    if ps and cat is None:
        a, op, b = Decimal(ps.group(1)), ps.group(2), Decimal(ps.group(3))
        okd, res = False, None
        if op in '+−-':
            if sig(str(a)) <= 3 and sig(str(b)) <= 3 and max(-a.as_tuple().exponent, -b.as_tuple().exponent) <= 2:
                res = a + b if op == '+' else a - b
                okd = res > 0
            if okd:
                cat = 'addsub'
        else:
            if a > 1 and b > 1:
                okd = True
                if a not in (10, 100, 1000) and b not in (10, 100, 1000):
                    sa, sb = sig(str(a)), sig(str(b))
                    okd = not (sa > 2 or sb > 2 or sa + sb > 3)
                res = a * b
            if okd:
                cat = 'mul'
        if not okd:
            skip['trivial'] += 1
        else:
            pdf = fnum(ans)
            if pdf is None or abs(pdf - res) > Decimal('0.0001'):
                skip['verify'] += 1; continue
            ans_s, opts = fmt(res), num_opts(res)
            stem = stem[:-1] + ' ?' if stem.endswith('=') else stem
            sub = CATS[cat]

    if cat is None and u in UNIT_ONLY and '，' not in ans:
        v = fnum(ans)
        if v is None or v <= 0 or stem.count('（　）') != 1:
            skip['other'] += 1; continue
        cat, ans_s, opts = 'unit', fmt(v), unit_opts(v)
        sub = CATS[cat]

    # 三角形题整类剔除（用户要求）：∠A、∠B 求 ∠C 不下发
    if cat is None and u in TRI_UNITS:
        skip['other'] += 1; continue

    if cat is None and u in LETTER_UNITS:
        if re.match(r'^[0-9a-z²+\-]+$', ans) and re.search(r'[a-z]', ans) and ans != '8米':
            cat, ans_s, opts = 'letter', ans, letter_opts(ans)
            sub = CATS[cat]

    if cat is None and u in POLY_UNITS:
        if not re.search(r'比|倍|组合图形|阴影|求下面|答：', stem):
            m = re.match(r'^(\d+(?:\.\d+)?)(平方厘米|平方分米|平方米|厘米|分米|米)$', ans)
            if m:
                v, unit = Decimal(m.group(1)), m.group(2)
                if check_poly(stem, v, unit):
                    ans_s = fmt(v) + unit
                    opts = [o + unit for o in num_opts(v, 'poly')]
                    cat, sub = 'poly', CATS['poly']

    if cat is None and u in FACTOR_UNITS:
        v = fnum(ans)
        pairs = re.match(r'^(\d+)和(\d+)', stem)
        if v is not None and v == int(v) and v > 0 and pairs:
            a1, b1 = int(pairs.group(1)), int(pairs.group(2))
            import math
            if a1 == b1:          # 同一个数求公因数/公倍数，题面无意义
                skip['other'] += 1; continue
            if u == 'U7-07':
                ok = math.gcd(a1, b1) == int(v)
                stem = f'{a1} 和 {b1} 的最大公因数是（　）'
            else:
                ok = (a1*b1//math.gcd(a1,b1)) == int(v)
                stem = f'{a1} 和 {b1} 的最小公倍数是（　）'
            if ok:
                n1 = int(v)
                pool = ([n1*2, n1-1, n1+1, min(a1,b1), max(a1,b1)//2] if u == 'U7-07'
                        else [n1*2, n1//2, a1*b1, max(a1,b1)])
                opts = []
                for x in pool:
                    if 0 < x and x != n1 and str(x) not in opts:
                        opts.append(str(x))
                opts = opts[:3]
                cat, ans_s, opts, sub = 'factor', fmt(v), opts, CATS['factor']

    if cat is None:
        continue
    if not opts or len(opts) < 3:
        skip['few'] += 1; continue
    result[cat].append(dict(no=no, sub=sub, stem=stem, ans=ans_s, opts=opts[:3]))

for k, v in result.items():
    print(k, CATS[k], len(v))
print('skip', skip)

json.dump(result, open(os.path.join(ROOT,'assets','bank','_bank_preview.json'),'w',encoding='utf-8'),
          ensure_ascii=False, indent=1)
for k in result:
    print('\n===', k, '===')
    for s in result[k][:3]:
        print(' ', s['no'], '|', s['stem'], '|', s['ans'], '|', s['opts'])
