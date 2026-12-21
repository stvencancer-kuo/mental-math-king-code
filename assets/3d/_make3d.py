# -*- coding: utf-8 -*-
"""图生3D：调用内置多模态生成脚本，生成并下载 GLB 模型。
用法: python _make3d.py <名字> <图片路径> <token>
"""
import sys, os, base64, json, importlib.util

SCRIPT = r'C:\Users\Vision\AppData\Local\Programs\WorkBuddy\versions\5.13.2\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\buddy-multimodal-generation\scripts\buddy-multimodal-generation.py'
spec = importlib.util.spec_from_file_location("bmg", SCRIPT)
bmg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bmg)

name = sys.argv[1]
img_path = sys.argv[2]
token = sys.argv[3]

raw = open(img_path, 'rb').read()
if len(raw) > 6 * 1024 * 1024:
    raise SystemExit('图片超过 6MB 限制: %.2f MB' % (len(raw) / 1048576))
b64 = base64.b64encode(raw).decode('ascii')

body = bmg._build_3d_body(
    prompt='', model='3.1',
    image_base64=b64,
    enable_pbr=True,
    face_count=40000,
)
cfg = bmg._PROVIDER_MAP['3d']
ep = bmg._DEFAULT_ENDPOINT

print('[提交] 生成 %s ...' % name, file=sys.stderr)
resp = bmg._call_api(ep, cfg['provider'], cfg['service'], cfg['version'],
                     cfg['submit_action'], body, token)
job_id = resp.get('JobId')
if not job_id:
    raise SystemExit('没有 JobId: ' + json.dumps(resp, ensure_ascii=False))
print('[提交] job_id=%s' % job_id, file=sys.stderr)

result = bmg._poll_job(ep, cfg['provider'], cfg['service'], cfg['version'],
                       cfg['query_action'], job_id, token, 5, 900)

# 找模型下载地址：混元返回 ResultFile3Ds 列表，含 OBJ/GLB 两种
files = result.get('ResultFile3Ds') or []
glb_url = None
preview_url = None
for f in files:
    if f.get('Type', '').upper() == 'GLB' and f.get('Url'):
        glb_url = f['Url']
    if f.get('PreviewImageUrl'):
        preview_url = f['PreviewImageUrl']
print('[结果] keys=%s' % list(result.keys()), file=sys.stderr)
print('[结果] glb_url=%s' % glb_url, file=sys.stderr)
if not glb_url:
    open(os.path.join(os.path.dirname(os.path.abspath(img_path)), name + '_result.json'),
         'w', encoding='utf-8').write(json.dumps(result, ensure_ascii=False))
    raise SystemExit('没有拿到 GLB 地址，结果已存 %s_result.json' % name)

# 下载 GLB + 预览图
import requests
out_dir = os.path.dirname(os.path.abspath(img_path))
final = os.path.join(out_dir, name + '.glb')
r = requests.get(glb_url, timeout=300)
r.raise_for_status()
open(final, 'wb').write(r.content)
print('[下载] GLB %d bytes -> %s' % (len(r.content), final), file=sys.stderr)
if preview_url:
    pp = os.path.join(out_dir, name + '_preview.png')
    pr = requests.get(preview_url, timeout=120)
    pr.raise_for_status()
    open(pp, 'wb').write(pr.content)
    print('[下载] 预览图 %d bytes' % len(pr.content), file=sys.stderr)
print(json.dumps({'name': name, 'glb': final,
                  'size': os.path.getsize(final) if os.path.exists(final) else 0},
                 ensure_ascii=False))
