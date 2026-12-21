# -*- coding: utf-8 -*-
"""把 780 题按 7 类重组为选择题数据（含干扰项）。输出 _bank_preview.json 供检查。"""
import re, json, os
from decimal import Decimal, InvalidOperation

ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
items = json.load(open(os.path.join(ROOT, 'assets', 'bank', '_items.json'), encoding='utf-8'))

def clean(s):
    s = s.replace('\u3000', ' ')
    s = re.sub(r'\s+', '', s)
    return s

def fnum(s):
    s = s.replace('−', '-')
    m = re.match(r'^(-?\d+(?:\.\d+)?)', s)
    if not m:
        return None
    try:
        return Decimal(m.group(1))
    except InvalidOperation:
        return None

def fmt(d):
    d = Decimal(d).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s or '0'

def sig_digits(s):
    s = s.replace('.', '').lstrip('0')
    return len(s)

CATS = {
    'addsub': '小数加减法',
    'mul': '小数乘法',
    'unit': '单位换算',
    'tri': '三角形再认识',
    'letter': '用字母表示',
    'poly': '多边形的面积',
    'factor': '倍数与因数',
}

UNIT_ONLY = {'U1-01', 'U1-02', 'U5-10', 'U5-11', 'U6-01'}
ADDSUB_UNITS = {'U1-07','U1-08','U1-09','U1-10','U1-11','U1-12','U1-13','C1-01','U2-03','U2-04','U4-05'}
TRI_UNITS = {'U2-01','U2-02','U2-05','U2-06'}
MUL_UNITS = {'U3-01','U3-02'}
LETTER_UNITS = {'U4-03','U4-04'}
POLY_UNITS = {'U5-03','U5-04','U5-05','U5-06','U5-07','U5-08','U5-09','U5-12','U5-13','U6-02','U6-03','M-01'}
FACTOR_UNITS = {'U7-02','U7-07','U7-08'}
MIXED_UNITS = {'U5-02','U8-01','U8-02','U8-03','C2-01','C2-02','C2-03','C2-04','Z-01','Z-02'}

SIMPLE = re.compile(r'^(-?\d+(?:\.\d+)?)([+−+\-×])(-?\d+(?:\.\d+)?)=?$')

def parse_simple(s):
    m = SIMPLE.match(s)
    if not m:
        return None
    a, op, b = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
    if op in '+−-':
        op = '+' if op == '+' else '-'
        if sig_digits(str(a)) > 3 or sig_digits(str(b)) > 3:
            return None
        if max(-a.as_tuple().exponent, -b.as_tuple().exponent) > 2:
            return None
        ans = a + b if op == '+' else a - b
        if ans <= 0:
            return None
        return ('addsub', a, op, b, ans)
    # 乘法：至少一个因数只有 1 位有效数字，避免两位数乘两位数心算
    sa, sb = sig_digits(str(a)), sig_digits(str(b))
    if sa > 2 or sb > 2:
        return None
    if sa != 1 and sb != 1:
        return None
    if max(-a.as_tuple().exponent, -b.as_tuple().exponent) > 2:
        return None
    return ('mul', a, '×', b, a * b)

def unit_options(ans_str, ans):
    base = [ans * 10, ans / 10, ans * 100]
    out = []
    for v in base:
        if v <= 0:
            continue
        s = fmt(v)
        if s != ans_str and s not in out and len(s) <= 8:
            out.append(s)
    return out

def num_options(ans_str, ans, kind='plain'):
    cand = []
    if kind == 'poly':
        cand = [ans * 2, ans / 2, ans + 10]
    else:
        cand = [ans * 10, ans / 10, ans + 1, ans - 1]
    out = []
    for v in cand:
        if v <= 0:
            continue
        s = fmt(v)
        if s != ans_str and s not in out and len(s) <= 8:
            out.append(s)
    return out

def tri_options(ans):
    out = []
    for v in [Decimal(180) - ans, ans + 10, ans - 10, Decimal(90) - ans]:
        if v <= 0:
            continue
        s = fmt(v)
        if s != fmt(ans) and s not in out:
            out.append(s)
    return out

def letter_options(ans, stem):
    letters = sorted(set(re.findall(r'[a-z]', stem)))
    cand = []
    if re.match(r'^\d+[a-z]', ans):
        coef = re.match(r'^(\d+)', ans).group(1)
        core = ans[len(coef):]
        cand.append(core)                 # 漏系数
        cand.append(coef + '+' + core)    # 写成加号
        cand.append(core + coef)          # 字母在前
        if core and core[-1] != '²':
            cand.append(coef + core + '²')
    elif '²' in ans:
        coef = re.match(r'^(\d*)', ans).group(1) or ''
        cand.append(coef + ans.replace('²', ''))
        cand.append(coef + ans.replace('²', '3'))
    out = []
    for c in cand:
        if c and c != ans and c not in out and len(c) <= 8:
            out.append(c)
    return out

def poly_split(ans):
    m = re.match(r'^(\d+(?:\.\d+)?)(平方厘米|平方分米|平方米|厘米|分米|米)$', ans)
    if not m:
        return None, None
    return m.group(1), m.group(2)

result = {k: [] for k in CATS}
dropped = []

for it in items:
    u, stem, ans, no = it['unit'], clean(it['stem']), it['ans'].strip(), it['no']
    stem = stem.replace('(　)', '（　）').replace('()', '（　）')
    cat = None

    # --- 单位换算 ---
    if u in UNIT_ONLY and '，' not in ans:
        v = fnum(ans)
        if v is None or v <= 0:
            dropped.append((no, 'unit-ans')); continue
        if stem.count('（　）') != 1:
            dropped.append((no, 'unit-blank')); continue
        cat = 'unit'; ans_s = fmt(v); opts = unit_options(ans_s, v); kind='unit'
    # --- 纯计算题 ---
    else:
        ps = parse_simple(stem)
        if ps and ps[0] in ('addsub', 'mul'):
            c, a, op, b, res = ps
            if u in UNIT_ONLY:
                dropped.append((no, 'calc-in-unit')); continue
            cat = c
            ans_s = stem and fmt(res)
            opts = num_options(ans_s, res)
            # 原题答案与算出来的不一致就丢掉，避免错题
            pdf_ans = fnum(ans)
            if pdf_ans is None or abs(pdf_ans - res) > Decimal('0.0001'):
                dropped.append((no, 'ans-mismatch %s vs %s' % (ans, fmt(res)))); cat = None
            kind = 'plain'
        else:
            # --- 三角形 ---
            if u in TRI_UNITS:
                v = fnum(ans)
                if v is not None and 0 < v < 180:
                    cat = 'tri'; ans_s = fmt(v); opts = tri_options(v); kind='tri'
            # --- 字母表示 ---
            if cat is None and u in LETTER_UNITS:
                if re.match(r'^[0-9a-z²+]+$', ans) and re.search(r'[a-z]', ans):
                    cat = 'letter'; ans_s = ans; opts = letter_options(ans, stem); kind='letter'
            # --- 多边形面积 ---
            if cat is None and u in POLY_UNITS:
                if not re.search(r'比|倍|组合图形|阴影|求下面|答：', stem):
                    num, unit = poly_split(ans)
                    if num:
                        v = Decimal(num)
                        cat = 'poly'; ans_s = num + unit; opts = num_options(num, v, 'poly') and [o + unit for o in num_options(num, v, 'poly')]; kind='poly'
            # --- 倍数与因数 ---
            if cat is None and u in FACTOR_UNITS:
                v = fnum(ans)
                if v is not None and v > 0 and v == int(v):
                    cat = 'factor'
                    ans_s = fmt(v)
                    opts = num_options(ans_s, v, 'poly')
                    kind = 'factor'
                    pairs = re.match(r'^(\d+)和(\d+)', stem)
                    if pairs:
                        a1, b1 = int(pairs.group(1)), int(pairs.group(2))
                        if u == 'U7-07':
                            stem = f'{a1} 和 {b1} 的最大公因数是（　）'
                        elif u == 'U7-08':
                            stem = f'{a1} 和 {b1} 的最小公倍数是（　）'
                    elif u == 'U7-02':
                        m2 = re.match(r'^(\d+)的因数有', stem)
                        if m2:
                            stem = f'{m2.group(1)} 最小的因数是（　）'

    if cat is None:
        continue
    if len(opts) < 3:
        dropped.append((no, 'few-opts'))
        continue
    result[cat].append(dict(no=no, unit=u, sub=CATS[cat], stem=stem, ans=ans_s, opts=opts[:3]))

for k, v in result.items():
    print(k, CATS[k], len(v))
print('dropped', len(dropped))
json.dump(result, open(os.path.join(ROOT, 'assets', 'bank', '_bank_preview.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

for k in result:
    print('\n===', k, '===')
    for s in result[k][:4]:
        print(' ', s['no'], '|', s['stem'], '| 答案', s['ans'], '| 干扰', s['opts'])
