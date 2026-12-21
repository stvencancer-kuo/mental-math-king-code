# -*- coding: utf-8 -*-
"""把最新 _qdata.js 替换进模板（只换题库块，不动其他代码）"""
import io, json, os
ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
p = os.path.join(ROOT, 'assets', '_template.html')
s = io.open(p, encoding='utf-8').read()
qd = io.open(os.path.join(ROOT, 'assets', 'bank', '_qdata.js'), encoding='utf-8').read()
d = json.load(open(os.path.join(ROOT, 'assets', 'bank', '_bank_preview.json'), encoding='utf-8'))
n = {k: len(v) for k, v in d.items()}
total = sum(n.values())

header = '''/* =========================================================
   题库：五年级上册 780 题 → %d 题四选一（9~12 秒可算）
   ---------------------------------------------------------
   来源《五年级上册计算专项题库（780题）》：
   - 竖式计算全删；判断题、脱式两步题、竖式类填空全删
   - 口算过难（两位数乘两位小数、小数乘小数进位多）的剔除
   - 已按用户要求剔除：已知梯形面积求上底/下底（逆运算两步）、
     「一个锐角=xx°，另一个锐角=」这类没说直角三角形的残缺题
   - 其余改成四选一，三个干扰项取自同一题型的典型错法
   - 每类题量：加减 %d / 乘法 %d / 单位换算 %d / 三角形 %d / 用字母 %d / 面积 %d / 因数 %d
   ========================================================= */
''' % (total, n['addsub'], n['mul'], n['unit'], n['tri'], n['letter'], n['poly'], n['factor'])

ai = s.index('题库：五年级上册')
i0 = s.rindex('/* =========================================================', 0, ai)
i1 = s.index('/* ---- 题型：勾几类')
s = s[:i0] + header + qd + '\n\n' + s[i1:]
io.open(p, 'w', encoding='utf-8').write(s)
print('replaced, total', total, n)
