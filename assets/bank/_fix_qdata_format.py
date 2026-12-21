# -*- coding: utf-8 -*-
"""修复 _qdata.js：给每个题库条目补回逗号与缩进（条目间必须有逗号，否则 JS 语法错误）。"""
import io

p = '_qdata.js'
lines = io.open(p, encoding='utf-8').read().splitlines()
out = []
n = 0
for i, line in enumerate(lines):
    st = line.strip()
    if st.startswith('{s:') and st.endswith('}'):
        nxt = ''
        for j in range(i + 1, len(lines)):
            if lines[j].strip():
                nxt = lines[j].strip()
                break
        comma = '' if nxt.startswith(']') else ','
        out.append('    ' + st + comma)
        n += 1
    else:
        out.append(line)
io.open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('已修复条目数:', n)
