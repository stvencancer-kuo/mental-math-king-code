import re
from decimal import Decimal
p = r"C:\Users\Vision\Desktop\DSH\_extract\assets\_template.html"
src = open(p, encoding="utf-8").read()
lines = src.split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("var QDATA"))
end = next(i for i, l in enumerate(lines) if l.startswith("var TYPES"))
block = "\n".join(lines[start:end])
pat = re.compile(r'^\s{2}(\w+)\s*:\s*\[', re.M)
marks = [(m.group(1), m.start()) for m in pat.finditer(block)]
entry = re.compile(r'\{s:"((?:[^"\\]|\\.)*)",a:"((?:[^"\\]|\\.)*)",w:\[(.*?)\]\}')
data = {}
for idx, (name, pos) in enumerate(marks):
    seg = block[pos: marks[idx + 1][1] if idx + 1 < len(marks) else len(block)]
    data[name] = [(m.group(1), m.group(2)) for m in entry.finditer(seg)]

bad, checked, skipped = [], 0, []
for name in ("addsub", "mul"):
    for i, (s, a) in enumerate(data[name]):
        expr = re.split(r"[=＝]|（", s)[0].replace(" ", "").replace("×", "*").replace("−", "-").replace("＋", "+")
        m = re.fullmatch(r"(-?\d*\.?\d+)([+\-*])(-?\d*\.?\d+)", expr)
        if not m:
            skipped.append((name, s)); continue
        x, op, y = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
        v = x + y if op == "+" else (x - y if op == "-" else x * y)
        checked += 1
        if v != Decimal(a):
            bad.append((name, s, a, str(v)))

print(f"可自动核算的题：{checked} 道（{len(bad)} 道答案不符）")
for b in bad:
    print("  MISMATCH", b)
print(f"跳过（多步/已知类）：{len(skipped)} 道")
for s in skipped[:6]:
    print("  skip:", s)

# gcd/lcm 复核
import math
bad2 = 0
for s, a in data["factor"]:
    m = re.search(r"(\d+) 和 (\d+) 的(最大公因数|最小公倍数)", s)
    if not m:
        print("  factor 未识别:", s); continue
    x, y, kind = int(m.group(1)), int(m.group(2)), m.group(3)
    v = math.gcd(x, y) if kind == "最大公因数" else x * y // math.gcd(x, y)
    if str(v) != a:
        bad2 += 1; print("  MISMATCH factor", s, a, v)
print(f"倍数与因数 {len(data['factor'])} 道，错 {bad2} 道")
