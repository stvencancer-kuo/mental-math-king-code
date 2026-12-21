import sys, collections
sys.path.insert(0, r"C:\Users\Vision\Desktop\DSH\_extract\assets\bank")
from _check_quality import load
data,_=load()
lens=collections.Counter()
worst=[]
for t in ("addsub","mul","unit","factor"):
    for s,a,ws in data[t]:
        for v in [a]+ws:
            lens[len(v)]+=1
        worst.append((max(len(x) for x in [a]+ws), t, s, a, ws))
print("选项长度分布:", dict(sorted(lens.items())))
worst.sort(reverse=True)
print("\n最长的 8 题:")
for w in worst[:8]:
    print("  len=%d [%s] %s  a=%s  w=%s" % (w[0], w[1], w[2], w[3], w[4]))
print("\n超过 6 字符的选项数:", sum(v for k,v in lens.items() if k>6))