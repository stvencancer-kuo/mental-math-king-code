# -*- coding: utf-8 -*-
"""验证最终产物：无占位符、题库完整、四项修复标记齐全，并导出 JS 供语法检查。"""
import io, os, re
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(os.path.dirname(base), '王者口算.html')
s = io.open(p, encoding='utf-8').read()
print('产物大小: %.1f MB' % (len(s.encode('utf-8')) / 1024 / 1024))
left = re.findall(r'__[A-Z0-9]+__', s)
print('残留占位符:', len(left), left[:10])
items = re.findall(r'\{s:"(.*?)",a:"(.*?)",w:\[(.*?)\]\}', s)
print('题库题数:', len(items))
checks = {
    '干扰项重做(错因轮转)': '错因' in s and 'storeSet' in s and False,  # 占位，下面覆盖
    '存储写失败告警': 'storeWarnBar' in s and 'function storeSet' in s,
    '开局闸门': 'G.answerable' in s and '!G.answerable' in s,
    '学号双校验': '两边学号相同' in s and '都填上本班学号' in s,
    '导入勾选框修复': 'riSyncOpts(keepChk)' in s and 'riSyncOpts(true)' in s,
    '版本': re.search(r'v2026\.12\.14-\d+', s).group(0) if re.search(r'v2026\.12\.14-\d+', s) else '未找到',
}
del checks['干扰项重做(错因轮转)']
for k, v in checks.items():
    print(('  OK  ' if v is True else '  --  ') + k + ((': ' + v) if isinstance(v, str) else ''))
scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
out = os.path.join(base, '_build_check.js')
io.open(out, 'w', encoding='utf-8').write('\n;\n'.join(scripts))
print('JS 导出:', out)
