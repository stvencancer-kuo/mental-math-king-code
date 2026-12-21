# -*- coding: utf-8 -*-
"""把最新 _qdata.js 替换进模板（只换题库块，不动其他代码）—— 5 类版（已去多边形面积）"""
import io, json, os
ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
p = os.path.join(ROOT, 'assets', '_template.html')
s = io.open(p, encoding='utf-8').read()
qd = io.open(os.path.join(ROOT, 'assets', 'bank', '_qdata.js'), encoding='utf-8').read()
d = json.load(open(os.path.join(ROOT, 'assets', 'bank', '_bank_final.json'), encoding='utf-8'))
keys = ['addsub', 'mul', 'unit', 'letter', 'factor']
n = {k: len(d.get(k, [])) for k in keys}
total = sum(n.values())

header = '''/* =========================================================
   题库：五年级上册 780 题 → %d 题四选一（9~12 秒可算）
   ---------------------------------------------------------
   来源 1《五年级上册计算专项题库（780题）》：
   - 竖式计算全删；判断题、脱式两步题、竖式类填空全删
   - 口算过难（两位数乘两位小数、小数乘小数进位多）的剔除
   - 已按用户要求剔除：已知梯形面积求上底/下底/高、三角形已知两角求第三角
   - 其余改成四选一，三个干扰项取自同一题型的典型错法
   来源 2 课本口算页（第29页 手拉手 / 第30页 购物 / 第31页 整理与复习）：
   - 只收一步口算，两步混合（如 12−12×0.5）、纯小数除法（如 22÷100）、
     含 0 的平凡题（0×53.4）不收
   来源 3「省略乘号」整页 51 题（原式 / 答案 / 三个典型错法选项）
   来源 4 两页「填一填」单位换算（双空题改写成等值单空题）
   - 多边形面积整类已按用户要求删除（数据仍留在 _bank_final.json 里备查）
   - 每类题量：加减 %d / 乘法 %d / 单位换算 %d / 用字母 %d / 因数 %d
   ========================================================= */
''' % (total, n['addsub'], n['mul'], n['unit'], n['letter'], n['factor'])

ai = s.index('题库：五年级上册')
i0 = s.rindex('/* =========================================================', 0, ai)
i1 = s.index('/* ---- 题型：勾几类')
s = s[:i0] + header + qd + '\n\n' + s[i1:]
io.open(p, 'w', encoding='utf-8').write(s)
print('replaced, total', total, n)
