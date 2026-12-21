# -*- coding: utf-8 -*-
import pymupdf, os, json, re
p = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1\assets\bank\五年级上册计算专项题库（780题）.pdf'
doc = pymupdf.open(p)
print('pages', doc.page_count)
out = []
for i, page in enumerate(doc):
    out.append(f'===== PAGE {i+1} =====\n' + page.get_text())
txt = '\n'.join(out)
q = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1\assets\bank\_raw_text.txt'
open(q, 'w', encoding='utf-8').write(txt)
print('chars', len(txt))
print(txt[:1500])
