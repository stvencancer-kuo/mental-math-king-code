# -*- coding: utf-8 -*-
"""把开场欢迎界面补进 _template_dev.html，并让 build.ps1 支持 dev 模板与开场素材占位符。
可重复运行：已插入过会直接退出，不会重复叠加。"""
import io, os, sys

BASE = r'C:\Users\Vision\Desktop\王者口算'
ASSETS = os.path.join(BASE, 'assets')
DEV = os.path.join(ASSETS, '_template_dev.html')
TPL = os.path.join(ASSETS, '_template.html')
BUILD = os.path.join(ASSETS, 'build.ps1')
SN = os.path.join(ASSETS, 'splash')


def read_text(path):
    with open(path, 'rb') as f:
        raw = f.read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    return raw.decode('utf-8-sig'), bom


def write_text(path, text, bom=False):
    with open(path, 'wb') as f:
        if bom:
            f.write(b'\xef\xbb\xbf')
        f.write(text.encode('utf-8'))


def seg(name):
    p = os.path.join(SN, name)
    with open(p, 'rb') as f:
        return f.read().decode('utf-8').strip('\n')


def patch_template():
    html, bom = read_text(DEV)
    if 'id="splash"' in html:
        print('template: 已包含开场界面，跳过')
        return

    css = seg('intro_css.txt')
    dom = seg('intro_dom.txt')
    js = seg('intro_js.txt')

    # 1) CSS：插到最后一个 </style> 之前
    i = html.rfind('</style>')
    if i < 0:
        raise SystemExit('找不到 </style>')
    html = html[:i] + css + '\n' + html[i:]

    # 2) DOM：插到 #wrap 之前（必须早于脚本执行，脚本在文件末尾读它）
    i = html.find('<div id="wrap">')
    if i < 0:
        raise SystemExit('找不到 <div id="wrap">')
    html = html[:i] + dom + '\n' + html[i:]

    # 3) JS：插到主 IIFE 收尾 })(); 之前（这样才能拿到 ROSTER）
    i = html.rfind('})();')
    if i < 0:
        raise SystemExit('找不到 IIFE 收尾')
    html = html[:i] + js + '\n' + html[i:]

    assert html.count('id="splash"') == 1
    assert html.count('#splash{') == 1
    write_text(DEV, html, bom)
    print('template: 已插入 CSS/DOM/JS，文件 %.1f KB' % (len(html.encode('utf-8')) / 1024))


def patch_build():
    src, bom = read_text(BUILD)
    if '__SNV__' in src:
        print('build.ps1: 已支持开场素材，跳过')
        return

    old_param = "param([string]$Out = '王者口算.html')"
    new_param = "param([string]$Out = '王者口算.html', [string]$Template = '_template.html')"
    if old_param not in src:
        raise SystemExit('build.ps1 参数行不匹配')
    src = src.replace(old_param, new_param, 1)

    old_read = "$html = [IO.File]::ReadAllText((Join-Path $assets '_template.html'))"
    new_read = ("$tplPath = Join-Path $assets $Template\n"
                "if(-not (Test-Path -LiteralPath $tplPath)){ throw \"缺少模板：$tplPath\" }\n"
                "$html = [IO.File]::ReadAllText($tplPath)")
    if old_read not in src:
        raise SystemExit('build.ps1 读取模板行不匹配')
    src = src.replace(old_read, new_read, 1)

    anchor = "# 16 位英雄的必杀语音"
    if anchor not in src:
        raise SystemExit('build.ps1 找不到语音段落锚点')
    splash_block = (
        "# 开场欢迎界面：城门战场背景 + 三轨音效（欢迎语音 / 关门轰鸣 / 门缝迸光）\n"
        "$html = $html.Replace('__BGGATE__', 'data:image/jpeg;base64,' + (B64 (Join-Path $hero 'bg_gate.jpg')))\n"
        "$snDir = Join-Path $assets 'audio\\splash'\n"
        "$snAudio = [ordered]@{\n"
        "  '__SNV__' = '欢迎_英气女声.wav'\n"
        "  '__SND__' = '关门轰鸣.wav'\n"
        "  '__SNB__' = '迸光轰鸣.wav'\n"
        "}\n"
        "foreach($k in $snAudio.Keys){\n"
        "  $html = $html.Replace($k, 'data:audio/wav;base64,' + (B64 (Join-Path $snDir $snAudio[$k])))\n"
        "}\n\n"
    )
    src = src.replace(anchor, splash_block + anchor, 1)
    write_text(BUILD, src, bom)
    print('build.ps1: 已增加 -Template 参数与开场素材占位符')


if __name__ == '__main__':
    patch_template()
    patch_build()