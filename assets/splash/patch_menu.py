# -*- coding: utf-8 -*-
"""选人界面五项改版：皮肤卡面背景 / 题型节奏同行 / 说明并入规则 / 版本号居中 / 副标题换序。
只改 assets\\_template_dev.html，幂等（已改过会跳过）。"""
import re, os

DEV = r'C:\Users\Vision\Desktop\王者口算\assets\_template_dev.html'

CSS_BLOCK = """
/* ================= 2026-12-15 选人界面改版 ================= */
/* 版本号：单独一行，居中落在「王者口算」下方 */
#menu .ver{display:block;position:static;top:auto;left:auto;margin:8px 0 0;
  font-size:15px;font-weight:800;letter-spacing:2px;color:rgba(255,255,255,.42);
  text-shadow:none;text-align:center}
/* 题型 + 节奏 同一行 */
#menu .row.typeRow{display:flex;align-items:center;justify-content:center;gap:30px}
#menu .row.typeRow .rowLabel{width:auto;text-align:left}
#menu .row.typeRow .typeDrop{flex:0 0 auto}
.spWrap{display:flex;align-items:center;gap:12px}
#menu .spWrap .rowLabel{width:auto}
/* 选人框内内容整体放大一档（省下来的那一行高度换成立绘和卡面） */
#menu .pickCol{width:770px}
#menu .pickBody .rchar{width:var(--cardW,75px);height:var(--cardH,91px)}
#menu .pickBig{flex-basis:var(--bigW,256px)}
/* 规则弹窗顶部：操作要点（原来菜单底部那两行） */
.rbQuick{margin:2px 0 10px;padding:9px 16px;text-align:center;
  background:rgba(230,0,18,.12);border:2px solid rgba(255,255,255,.22);
  font-size:14px;line-height:1.85;color:#cbd8ee;letter-spacing:.5px}
.rbQuick b{color:#ffd23f}
.rbQuick kbd{font-family:inherit;font-size:13px;font-weight:900;color:#fff;
  background:#22222c;border:1px solid rgba(255,255,255,.38);padding:1px 6px;margin:0 2px}
/* 选人展示框：皮肤自带卡面时，把它虚化成背景衬在立绘后面（避免两张人叠一起） */
.pickBig.hasCard::before{content:"";position:absolute;inset:-10px;z-index:0;
  background-image:var(--cardBg);background-size:cover;background-position:50% 14%;background-repeat:no-repeat;
  filter:blur(3px) brightness(.66) saturate(.95);
  box-shadow:inset 0 -70px 70px -20px rgba(0,0,0,.8),inset 0 0 40px rgba(0,0,0,.35)}
.pickBig img{position:relative;z-index:1}
.pickBig::after{z-index:2}
.pickBig .pbName,.pickBig .pbSkin{z-index:3}
/* 框内不再出现角色名，皮肤名挪到框的底部居中 */
.pickBig .pbName{display:none}
.pickBig .pbSkin{top:auto;bottom:10px;left:50%;transform:translateX(-50%);
  max-width:calc(100% - 20px);font-size:13px;letter-spacing:1px;padding:3px 12px;
  background:rgba(0,0,0,.62)}
"""

RB_QUICK = """    <div class="rbQuick">
      两人各站屏幕一侧，只点自己这半边的四个选项　·　一台笔记本两人同按：蓝方 <kbd>1</kbd><kbd>2</kbd><kbd>3</kbd><kbd>4</kbd>　红方 <kbd>7</kbd><kbd>8</kbd><kbd>9</kbd><kbd>0</kbd>　·　按 <kbd>F</kbd> 全屏<br>
      血量低于 <b>30%</b> 自动「背水一战」：受伤 <b>−40%</b>、必杀最多 <b>18</b>、连对 <b>2</b> 题可放必杀
    </div>
"""


def main():
    with open(DEV, 'rb') as f:
        raw = f.read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    html = raw.decode('utf-8-sig')

    if 'rbQuick' in html:
        print('已改过，跳过')
        return

    log = []

    # ---------- 1. 提取节奏 seg，移到题型行里，实现同一行 ----------
    s = html.index('<div class="seg" data-group="speed">')
    e = html.index('</div>', html.index('进阶 9 秒', s)) + len('</div>')
    seg_html = html[s:e]

    row_start = html.rindex('\n    <div class="row">', 0, s)
    row_end = html.index('</div>', e) + len('</div>')
    html = html[:row_start] + html[row_end:]
    log.append('节奏行已从原位置摘除')

    marker = '\n    </div>\n    <div class="typeTip">'
    if marker not in html:
        raise SystemExit('找不到题型行的收尾位置')
    insert = ('\n      <div class="spWrap"><div class="rowLabel">节奏</div>' + seg_html + '</div>\n    </div>\n    <div class="typeTip">')
    html = html.replace(marker, insert, 1)
    log.append('节奏已并入题型行')

    # ---------- 2. 题型行标记 topRow ----------
    html = html.replace('<div class="row typeRow">', '<div class="row typeRow topRow">', 1)

    # ---------- 3. 删掉菜单底部那两行操作说明，改放规则弹窗 ----------
    ti = html.index('<div class="typeTip">')
    te = html.index('</div>', ti) + len('</div>')
    # 连同换行一起删掉
    tip_block = html[ti:te]
    html = html.replace(tip_block, '', 1)
    log.append('题型提示行已移除（并入规则说明）')

    hi = html.rindex('<div class="hint">', 0, html.index('两人各站屏幕一侧'))
    he = html.index('</div>', hi) + len('</div>')
    hint_block = html[hi:he]
    html = html.replace(hint_block, '', 1)
    log.append('菜单底部说明已移除')

    rb = '<div class="rbSub">积分 · 段位 · 皮肤币 · 赛季奖励</div>\n'
    if rb not in html:
        raise SystemExit('找不到规则弹窗副标题')
    html = html.replace(rb, rb + RB_QUICK, 1)
    log.append('规则弹窗顶部已加入操作要点')

    # ---------- 4. 按钮改名 ----------
    old_btn = '<button id="ruleBtn" type="button" title="积分、段位、皮肤币、赛季奖励都在这里">规则</button>'
    new_btn = '<button id="ruleBtn" type="button" title="操作要点、积分、段位、皮肤币、赛季奖励都在这里">规则说明</button>'
    if old_btn not in html:
        raise SystemExit('找不到规则按钮')
    html = html.replace(old_btn, new_btn, 1)
    log.append('规则按钮改名「规则说明」')

    # ---------- 5. 版本号拆到标题下方，副标题换序 ----------
    old_title = '<div class="title">王者口算<span class="ver">__VER__</span></div>'
    new_title = '<div class="title">王者口算</div>\n    <div class="ver">__VER__</div>'
    if old_title not in html:
        raise SystemExit('找不到标题行')
    html = html.replace(old_title, new_title, 1)
    log.append('版本号已独立成行')

    old_sub = '<div class="subtitle">五年级 · 双人抢答对战</div>'
    if old_sub not in html:
        raise SystemExit('找不到副标题')
    html = html.replace(old_sub, '<div class="subtitle">双人抢答对战 · 五年级</div>', 1)
    log.append('副标题改为「双人抢答对战 · 五年级」')

    # ---------- 6. 选人展示框：皮肤卡面做背景 ----------
    old_js = """    if(bigBox){
      bigBox.className = 'pickBig p' + (p+1) +
        (sk ? (' ' + rar.cls) : '');
      bigBox.title = r.role + ' · ' + r.name + (sk ? '（' + sk.name + '）' : '');
    }"""
    new_js = """    if(bigBox){
      var cardSrc = (sk && sk.card) ? sk.card : '';
      bigBox.className = 'pickBig p' + (p+1) + (sk ? (' ' + rar.cls) : '') + (cardSrc ? ' hasCard' : '');
      bigBox.style.setProperty('--cardBg', cardSrc ? ('url("' + cardSrc + '")') : 'none');
      bigBox.title = r.role + ' · ' + r.name + (sk ? '（' + sk.name + '）' : '');
    }"""
    if old_js not in html:
        raise SystemExit('找不到大立绘框渲染代码')
    html = html.replace(old_js, new_js, 1)
    log.append('展示框背景已接皮肤卡面')

    # ---------- 7. 追加 CSS ----------
    i = html.rfind('</style>')
    html = html[:i] + CSS_BLOCK + html[i:]
    log.append('CSS 已追加')

    with open(DEV, 'wb') as f:
        if bom:
            f.write(b'\xef\xbb\xbf')
        f.write(html.encode('utf-8'))

    for l in log:
        print(' -', l)
    print('完成，文件 %.1f KB' % (len(html.encode('utf-8')) / 1024))


if __name__ == '__main__':
    main()