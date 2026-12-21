import re, collections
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
    data[name] = [(m.group(1), m.group(2), re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3))) for m in entry.finditer(seg)]

def skeleton(s):
    # 去掉运算符与空格，只留字母/数字/上标，用来衡量“看起来多像”
    return re.sub(r"[+×\-−\s]", "", s)

letter = data["letter"]
bad = []
for stem, a, ws in letter:
    sk = [skeleton(a)] + [skeleton(w) for w in ws]
    c = collections.Counter(sk)
    top = c.most_common(1)[0]
    if top[1] >= 2:
        bad.append((stem, a, ws, top[0], top[1]))
print(f"用字母表示 {len(letter)} 题中，存在“去掉运算符后完全相同”的选项组：{len(bad)} 题")
for b in bad[:12]:
    print(f"  {b[0]}  答案={b[1]}  干扰={b[2]}  → 骨架“{b[3]}”出现 {b[4]} 次")

# 只差一个字符的选项对（逐字比较编辑距离=1，且长度相同）
def one_diff(x, y):
    if len(x) != len(y):
        return False
    return sum(1 for i in range(len(x)) if x[i] != y[i]) == 1

nd = 0
for stem, a, ws in letter:
    for w in ws:
        if one_diff(a, w):
            nd += 1
            break
print(f"\n答案与某个干扰项“只差一个字符”的题：{nd} / {len(letter)}")
