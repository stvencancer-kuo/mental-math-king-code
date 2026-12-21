import re, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(base, '_template.html'), encoding='utf-8').read()
scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
print('script blocks:', len(scripts))
out = '\n;\n'.join(scripts)
p = os.path.join(base, '_syntax_tmp.js')
open(p, 'w', encoding='utf-8').write(out)
print('js chars:', len(out), '->', p)
