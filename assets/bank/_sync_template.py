# -*- coding: utf-8 -*-
"""把新 _qdata.js 同步进 assets/_template.html（只替换题库 QDATA 块，其余不动）。"""
import io, re

s = io.open('../_template.html', encoding='utf-8').read()
qd = io.open('_qdata.js', encoding='utf-8').read().rstrip('\n')

# 题库块从 QDATA 头注释开始，到 "题型：勾几类" 注释前结束；只替换 var QDATA = {...};
m = re.search(r'(/\* ---- 五年级上册题库：.*?\*/\s*)?(var QDATA = \{.*?\n\};)', s, re.S)
if not m:
    raise SystemExit('找不到 QDATA 块')
start, end = m.start(0), m.end(0)   # 连同旧注释头一起替换，避免重复注释
s2 = s[:start] + qd.strip() + s[end:]
io.open('../_template.html', 'w', encoding='utf-8').write(s2)
print('QDATA 已同步进模板；块长', end - start, '->', len(qd.strip()))
