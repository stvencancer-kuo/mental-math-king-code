# -*- coding: utf-8 -*-
"""压缩 GLB：把内嵌 4K PNG 贴图缩到指定尺寸并转 JPEG，重建 GLB。
用法: python _compress_glb.py <输入.glb> <输出.glb> [贴图尺寸，默认1024] [质量，默认82]
"""
import struct, json, io, sys
from PIL import Image

src = sys.argv[1]
dst = sys.argv[2]
TEX = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
QUALITY = int(sys.argv[4]) if len(sys.argv) > 4 else 82

def pad4(n):
    return (n + 3) // 4 * 4

with open(src, 'rb') as f:
    magic, ver, total = struct.unpack('<III', f.read(12))
    assert magic == 0x46546C67, 'not glb'
    clen, ctype = struct.unpack('<II', f.read(8))
    j = json.loads(f.read(clen).decode('utf-8'))
    blen, btype = struct.unpack('<II', f.read(8))
    bin_data = f.read(blen)

# 逐张贴图处理，收集替换后的字节
replacements = {}  # bufferView index -> new bytes
for im in j.get('images', []):
    if 'bufferView' not in im:
        continue
    bvi = im['bufferView']
    bv = j['bufferViews'][bvi]
    off = bv.get('byteOffset', 0)
    data = bin_data[off:off + bv['byteLength']]
    img = Image.open(io.BytesIO(data)).convert('RGB')
    img = img.resize((TEX, TEX), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, 'JPEG', quality=QUALITY, optimize=True)
    replacements[bvi] = buf.getvalue()
    im['mimeType'] = 'image/jpeg'
    im['name'] = (im.get('name', 'tex') + '_jpg')[:60]

# 重建 BIN：按顺序拼接所有 bufferView，更新时间/长度
new_bin = bytearray()
new_views = []
for i, bv in enumerate(j['bufferViews']):
    off = bv.get('byteOffset', 0)
    length = bv['byteLength']
    payload = replacements[i] if i in replacements else bin_data[off:off + length]
    # 对齐到4字节
    while len(new_bin) % 4 != 0:
        new_bin.append(0)
    start = len(new_bin)
    new_bin.extend(payload)
    nb = dict(bv)
    nb['byteOffset'] = start
    nb['byteLength'] = len(payload)
    new_views.append(nb)
j['bufferViews'] = new_views

# buffer.byteLength 更新
if j.get('buffers'):
    j['buffers'][0]['byteLength'] = len(new_bin)

# 序列化 JSON，padding 到4
json_bytes = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
json_pad = b' ' * (pad4(len(json_bytes)) - len(json_bytes))
json_bytes += json_pad
bin_pad = b'\x00' * (pad4(len(new_bin)) - len(new_bin))
new_bin.extend(bin_pad)

total_len = 12 + 8 + len(json_bytes) + 8 + len(new_bin)
with open(dst, 'wb') as f:
    f.write(struct.pack('<III', 0x46546C67, 2, total_len))
    f.write(struct.pack('<II', len(json_bytes), 0x4E4F534A))
    f.write(json_bytes)
    f.write(struct.pack('<II', len(new_bin), 0x004E4942))
    f.write(new_bin)

import os
print('压缩完成: %s -> %s' % (src, dst))
print('  %.1f MB -> %.2f MB (贴图 %dpx, JPEG q%d)' % (
    os.path.getsize(src)/1048576, os.path.getsize(dst)/1048576, TEX, QUALITY))
