# -*- coding: utf-8 -*-
import re
s = open('../_template.html', encoding='utf-8').read()
qs = open('_qdata.js', encoding='utf-8').read()
pat = re.compile(r'\{s:"(.*?)",a:"(.*?)",w:\[(.*?)\]\}')
a = pat.findall(s); b = pat.findall(qs)
print('模板题数', len(a), 'qdata题数', len(b))
print('是否完全一致', a == b)
if a != b:
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            print('首个差异', i, a[i], b[i]); break
print('有题库头标记', '/* =========================================================' in s)
print('题型标记位置', s.find('/* ---- 题型：勾几类'))
