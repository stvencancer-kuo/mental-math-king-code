import re, random, collections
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
    data[name] = [m.group(1) for m in entry.finditer(seg)]

def content_key(s):
    s = s.replace(" ", "").replace("？", "").replace("（　）", "")
    m = re.match(r"^([\d.]+)([×+−-])([\d.]+)", s)
    if m:
        return "×".join(sorted([m.group(1), m.group(3)])) + s[m.end():]
    m = re.match(r"^(\d+)和(\d+)的", s)
    if m:
        return "和".join(sorted([m.group(1), m.group(2)])) + s[m.end():]
    return s

random.seed(7)

def sim(types, n_questions, trials=3000):
    """按源码算法模拟：等概率选题型 → 该类随机抽一题 → 题干在 recent(6) 里就重试（最多80次）"""
    dup_content = 0      # 抽到的题与本窗口内已有题「内容相同」
    fallback = 0         # 80 次重试全失败
    total = 0
    for _ in range(trials):
        recent = []
        for _ in range(n_questions):
            got = None
            for _ in range(80):
                k = random.choice(types)
                arr = data[k]
                s = random.choice(arr)
                if s in recent:
                    continue
                got = s
                break
            if got is None:
                fallback += 1
                continue
            ck = content_key(got)
            if any(content_key(x) == ck for x in recent):
                dup_content += 1
            recent.append(got)
            if len(recent) > 6:
                recent.pop(0)
            total += 1
    return total, dup_content, fallback

for label, types in [("factor 单类", ["factor"]), ("五类全开", ["addsub", "mul", "unit", "letter", "factor"])]:
    total, dup, fb = sim(types, 30, 2000)
    print(f"{label}: 共抽 {total} 题，窗口内内容重复 {dup} 次 ({dup/total*100:.1f}%)，重试失败 {fb} 次")

# 极端：题库被裁到 6 题以下会怎样
for cut in (6, 5, 3):
    data["_tiny"] = data["addsub"][:cut]
    total, dup, fb = sim(["_tiny"], 30, 300)
    print(f"题库只剩 {cut} 题时: 重试失败并回退到硬编码 0.5+0.5 的比例 {fb/(total+fb)*100:.1f}%")
