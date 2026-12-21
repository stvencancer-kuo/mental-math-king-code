# -*- coding: utf-8 -*-
"""把 three.js、GLTFLoader、两个 GLB 全部 base64 内联进演示页，生成离线单文件。"""
import base64, os

base = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(base, '王者口算_3D效果演示.html'), encoding='utf-8').read()
three = open(os.path.join(base, 'lib', 'three.min.js'), encoding='utf-8').read()
loader_js = open(os.path.join(base, 'lib', 'GLTFLoader.js'), encoding='utf-8').read()

lvbu_b64 = base64.b64encode(open(os.path.join(base, 'lvbu_1024.glb'), 'rb').read()).decode('ascii')
wukong_b64 = base64.b64encode(open(os.path.join(base, 'wukong_1024.glb'), 'rb').read()).decode('ascii')

# 内联库
tpl = tpl.replace('<script src="lib/three.min.js"></script>',
                  '<script>\n' + three + '\n</script>')
tpl = tpl.replace('<script src="lib/GLTFLoader.js"></script>',
                  '<script>\n' + loader_js + '\n</script>')

# 注入内联模型数据（放在主脚本开头）
embed = '<script>window.__EMBEDDED_MODELS__={lvbu:"' + lvbu_b64 + '",wukong:"' + wukong_b64 + '"};</script>\n'
tpl = tpl.replace('<script>\n/* ============ 基础场景 ============ */',
                  embed + '<script>\n/* ============ 基础场景 ============ */')

out = os.path.join(base, '王者口算_3D演示_离线版.html')
open(out, 'w', encoding='utf-8').write(tpl)
print('生成:', out)
print('大小: %.2f MB' % (os.path.getsize(out) / 1048576))
print('内联模型: lvbu %d KB, wukong %d KB' % (len(lvbu_b64)//1024, len(wukong_b64)//1024))
