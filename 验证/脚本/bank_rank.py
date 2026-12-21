import re, json, sys, collections
from decimal import Decimal

p = r"C:\Users\Vision\Desktop\DSH\_extract\assets\_template.html"
src = open(p, encoding="utf-8").read()
lines = src.split("\n")

# 定位 QDATA 块
start = next(i for i, l in enumerate(lines) if l.startswith("var QDATA"))
end = next(i for i, l in enumerate(lines) if l.startswith("var TYPES"))
block = "\n".join(lines[start:end])

# 按题型切分：addsub:{...}
pat = re.compile(r'^\s{2}(\w+)\s*:\s*\[', re.M)
marks = [(m.group(1), m.start()) for m in pat.finditer(block)]
print("题型段:", [m[0] for m in marks])

entry = re.compile(r'\{s:"((?:[^"\\]|\\.)*)",a:"((?:[^"\\]|\\.)*)",w:\[(.*?)\]\}')
res = {}
for idx, (name, pos) in enumerate(marks):
    seg = block[pos: marks[idx + 1][1] if idx + 1 < len(marks) else len(block)]
    items = []
    for m in entry.finditer(seg):
        ws = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3))
        items.append((m.group(1), m.group(2), ws))
    res[name] = items
    print(name, len(items), "条")

def rank(a, ws):
    try:
        vals = [Decimal(x) for x in [a] + ws]
    except Exception:
        return None
    if len(set(vals)) != 4:
        return "DUPVAL"
    s = sorted(vals)
    return s.index(Decimal(a))

total_rank = collections.Counter()
per = {}
for name in ("addsub", "mul", "unit", "factor"):
    c = collections.Counter()
    for s, a, ws in res[name]:
        r = rank(a, ws)
        c[r] += 1
    per[name] = dict(c)
    print(f"{name:8s} 答案名次分布(0=最小): {dict(sorted(c.items(), key=lambda x: str(x[0])))}")

num_total = sum(1 for n in ("addsub", "mul", "unit") for _ in res[n])
num_second = sum(per[n].get(1, 0) for n in ("addsub", "mul", "unit"))
print(f"\n数值三类共 {num_total} 题，答案=第二小 的 {num_second} 题 ({num_second/num_total*100:.1f}%)")
allr = collections.Counter()
for n in ("addsub", "mul", "unit", "factor"):
    allr.update(per[n])
print("四类合计名次分布:", dict(sorted(allr.items(), key=lambda x: str(x[0]))))
print("答案从不是最大项(rank<3)的题数:",
      sum(v for k, v in allr.items() if isinstance(k, int) and k < 3), "/", sum(allr.values()))

# 重复题干
stems = [(n, s) for n in res for s, a, w in res[n]]
dup = [k for k, v in collections.Counter(s for _, s in stems).items() if v > 1]
print("\n完全重复的题干:", len(dup), dup[:5])

# 归一化重复（操作数交换）
def norm(s):
    s = s.replace(" ", "").replace("？", "").replace("（　）", "")
    m = re.match(r"^([\d.]+)[×+−-]([\d.]+)", s)
    if m:
        a, b = m.group(1), m.group(2)
        return "×".join(sorted([a, b])) + s[m.end():]
    m = re.match(r"^(\d+)和(\d+)的", s)
    if m:
        return "和".join(sorted([m.group(1), m.group(2)])) + s[m.end():]
    return s
norms = collections.Counter(norm(s) for _, s in stems)
print("归一化后重复组:", [(k, v) for k, v in norms.items() if v > 1])
print("唯一题目数:", len(norms))
