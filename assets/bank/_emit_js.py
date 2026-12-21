# -*- coding: utf-8 -*-
import json, re, os
ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
d = json.load(open(os.path.join(ROOT, 'assets', 'bank', '_bank_preview.json'), encoding='utf-8'))

# 追加课本三页口算（_gen_extra.py）与「省略乘号」一页（_gen_letter.py），同题干不重复
for extra_name in ('_extra_bank.json', '_extra_letter.json', '_extra_unit.json'):
    extra_path = os.path.join(ROOT, 'assets', 'bank', extra_name)
    if not os.path.exists(extra_path):
        continue
    ex = json.load(open(extra_path, encoding='utf-8'))
    for k, lst in ex.items():
        if k not in d:
            continue
        have = set(it['stem'] for it in d[k])
        for it in lst:
            if it['stem'] in have:
                continue
            d[k].append({'stem': it['stem'], 'ans': it['ans'], 'opts': it['opts']})
            have.add(it['stem'])

# 全局去重（同一题干只保留第一次出现）
_gs = set()
for k in ['addsub', 'mul', 'unit', 'letter', 'factor']:
    keep = []
    for it in d.get(k, []):
        if it['stem'] in _gs:
            continue
        _gs.add(it['stem'])
        keep.append(it)
    d[k] = keep

json.dump(d, open(os.path.join(ROOT, 'assets', 'bank', '_bank_final.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

def poly_stem(s):
    for a, b in [('一个平行四边形，', '平行四边形 '), ('一个三角形，', '三角形 '), ('一个梯形，', '梯形 ')]:
        s = s.replace(a, b)
    s = s.replace('是多少？', '=？')
    for a, b in [('面积是', '面积'), ('上底是', '上底'), ('下底是', '下底'),
                 ('底是', '底'), ('高是', '高')]:
        s = s.replace(a, b)
    return s

def esc(s):
    return s.replace('\\', '\\\\').replace('"', '\\"')

order = ['addsub', 'mul', 'unit', 'letter', 'factor']
names = {'addsub': '小数加减法', 'mul': '小数乘法', 'unit': '单位换算',
         'letter': '用字母表示', 'factor': '倍数与因数'}
out = []
out.append('/* ---- 五年级上册题库：780 题筛出 %d 题，全部四选一（9~12 秒可算） ---- */' % sum(len(d[k]) for k in order))
out.append('var QDATA = {')
for k in order:
    out.append('  %s: [' % k)
    rows = []
    for it in d[k]:
        s = it['stem']
        if k == 'poly':
            s = poly_stem(s)
        s = s.replace(' ?', '= ？') if s.endswith(' ?') else s
        w = it['opts']
        rows.append('    {s:"%s",a:"%s",w:["%s","%s","%s"]}' % (esc(s), esc(it['ans']), esc(w[0]), esc(w[1]), esc(w[2])))
    out.append(',\n'.join(rows))
    out.append('  ],')
out.append('};')
js = '\n'.join(out)
open(os.path.join(ROOT, 'assets', 'bank', '_qdata.js'), 'w', encoding='utf-8').write(js)
for k in order:
    print(names[k], len(d[k]))
print('bytes', len(js.encode('utf-8')))
print(js[:600])
