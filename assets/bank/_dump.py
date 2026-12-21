import json
d = json.load(open('_bank_preview.json', encoding='utf-8'))
out = []
for k, v in d.items():
    out.append(f'## {k} ({len(v)})')
    for s in v:
        out.append(f"{s['no']} | {s['stem']} | {s['ans']} | {' / '.join(s['opts'])}")
open('_review.txt', 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
