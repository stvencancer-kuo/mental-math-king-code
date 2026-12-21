# -*- coding: utf-8 -*-
"""皮肤定价体系改版：精品666/史诗888/传说1288/神话1688；貂蝉、蔡文姬升传说；天命人改名黑悟空。
作用于 assets\\_template_dev.html，幂等。"""
import io, os

DEV = r'C:\Users\Vision\Desktop\王者口算\assets\_template_dev.html'

def sub(html, old, new, tag):
    if old not in html:
        raise SystemExit('未找到段：' + tag)
    if html.count(old) > 1:
        raise SystemExit('段不唯一：' + tag)
    return html.replace(old, new, 1)

def main():
    with open(DEV, 'rb') as f:
        raw = f.read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    html = raw.decode('utf-8-sig')

    if '666' in html and '1288' in html and '黑悟空' in html:
        print('已改过，跳过')
        return

    log = []

    # ---- 1. 定价表 ----
    old_price = """  price: {                       /* 个别款单独定价，不写就按 base */
    'libai:neon': 1888,         /* 青莲醉客：族⑮李白皮肤壁纸配色，传说档 */
    'libai:frost': 1200,         /* 带专属立绘的几款，定得高一档 */
    'dayi:ember': 1200,
    'diaochan:ice': 1200,
    'caiwenji:dream': 1200,
    /* 2026.12.11 第二批上架，按美术投入分档：神话 3 款 / 传说 2 款 / 史诗 2 款 */
    'wukong:mecha': 2088,        /* 孙悟空 · 机神 */
    'houyi:mecha': 2088,         /* 后羿 · 机神 */
    'lvbu:chitu': 2088,          /* 吕布 · 赤日神驹 */
    'yao:dunhuang': 1888,        /* 瑶 · 敦煌伎乐天 */
    'zhugeliang:qinglong': 1888, /* 诸葛亮 · 青冥卧龙 */
    'daqiao:canghai': 1500,      /* 大乔 · 沧海 */
    'hanxin:white': 1500,        /* 韩信 · 白夜玄锋 */
    'wukong:tianming': 1888      /* 孙悟空 · 天命人（2026.12.12，黑神话风格） */
  },"""
    new_price = """  price: {                       /* 个别款单独定价，不写就按 base；分档：精品 666 / 史诗 888 / 传说 1288 / 神话 1688 */
    'libai:neon': 1288,         /* 李白 · 青莲醉客：传说 */
    'libai:frost': 888,          /* 李白 · 墨霜剑歌：史诗 */
    'dayi:ember': 888,          /* 妲己 · 金阙九尾：史诗 */
    'diaochan:ice': 1288,        /* 貂蝉 · 霜月飞凰：传说 */
    'caiwenji:dream': 1288,      /* 蔡文姬 · 星梦摇篮：传说 */
    /* 2026.12.11 第二批上架，按美术投入分档：神话 3 款 / 传说 3 款 / 史诗 2 款 */
    'wukong:mecha': 1688,        /* 孙悟空 · 机神：神话 */
    'houyi:mecha': 1688,         /* 后羿 · 机神：神话 */
    'lvbu:chitu': 1688,          /* 吕布 · 赤日神驹：神话 */
    'yao:dunhuang': 1288,        /* 瑶 · 敦煌伎乐天：传说 */
    'zhugeliang:qinglong': 1288,/* 诸葛亮 · 青冥卧龙：传说 */
    'daqiao:canghai': 888,       /* 大乔 · 沧海：史诗 */
    'hanxin:white': 888,         /* 韩信 · 白夜玄锋：史诗 */
    'wukong:tianming': 1288      /* 孙悟空 · 黑悟空：传说 */
  },"""
    html = sub(html, old_price, new_price, '定价表'); log.append('定价表已重排')

    # ---- 2. 分档阈值 ----
    old_rar = """/* 稀有度：按定价自动分档（2026.12.11 调整：1800 起传说、2000 起神话；限定单独一档） */
var RARITY = {
  normal:{ key:'normal', name:'普通', cls:'rar-normal' },
  brave: { key:'brave',  name:'精品', cls:'rar-brave'  },
  epic:  { key:'epic',   name:'史诗', cls:'rar-epic'   },
  legend:{ key:'legend', name:'传说', cls:'rar-legend' },   /* ≥ 1800 币 */
  myth:  { key:'myth',   name:'神话', cls:'rar-myth'   },   /* ≥ 2000 币 */
  limit: { key:'limit',  name:'限定', cls:'rar-limit'  }    /* 只发不卖 */
};
function rarityOf(id){
  if(!skinSellable(id)) return RARITY.limit;
  var p = skinPrice(id);
  if(p >= 2000) return RARITY.myth;
  if(p >= 1800) return RARITY.legend;
  if(p >= 1200) return RARITY.epic;
  if(p >= 1000) return RARITY.brave;
  return RARITY.normal;
}"""
    new_rar = """/* 稀有度：按定价自动分档（2026.12.15 调整：666 精品 / 888 史诗 / 1288 传说 / 1688 神话；限定单独一档） */
var RARITY = {
  normal:{ key:'normal', name:'普通', cls:'rar-normal' },
  brave: { key:'brave',  name:'精品', cls:'rar-brave'  },
  epic:  { key:'epic',   name:'史诗', cls:'rar-epic'   },
  legend:{ key:'legend', name:'传说', cls:'rar-legend' },   /* ≥ 1288 币 */
  myth:  { key:'myth',   name:'神话', cls:'rar-myth'   },   /* ≥ 1688 币 */
  limit: { key:'limit',  name:'限定', cls:'rar-limit'  }    /* 只发不卖 */
};
function rarityOf(id){
  if(!skinSellable(id)) return RARITY.limit;
  var p = skinPrice(id);
  if(p >= 1688) return RARITY.myth;
  if(p >= 1288) return RARITY.legend;
  if(p >= 888) return RARITY.epic;
  if(p >= 666) return RARITY.brave;
  return RARITY.normal;
}"""
    html = sub(html, old_rar, new_rar, '分档阈值'); log.append('分档阈值已更新')

    # ---- 3. 稀有度注解 ----
    old_note = """var RARITY_NOTE = {
  normal:'（1000 币以下，普通款）',
  brave:'（1000 币档，精品）',
  epic:'（1200 币档，紫金框）',
  legend:'（1800 币档，赤金框）',
  myth:'（2000 币档，白金框）',
  limit:'（只发不卖）'
};"""
    new_note = """var RARITY_NOTE = {
  normal:'（666 币以下，普通款）',
  brave:'（666 币档，精品）',
  epic:'（888 币档，紫金框）',
  legend:'（1288 币档，赤金框）',
  myth:'（1688 币档，白金框）',
  limit:'（只发不卖）'
};"""
    html = sub(html, old_note, new_note, '稀有度注解'); log.append('稀有度注解已更新')

    # ---- 4. 规则弹窗价格表 ----
    old_tbl = """                <tr><td>精品</td><td class="rbNum">1000 币</td><td>暂无在售</td></tr>
                <tr><td>史诗</td><td class="rbNum">1200 币</td><td>李白 · 墨霜剑歌、妲己 · 金阙九尾、貂蝉 · 霜月飞凰、蔡文姬 · 星梦摇篮；大乔 · 沧海、韩信 · 白夜玄锋（1500 币）</td></tr>
                <tr><td>传说</td><td class="rbNum">1800 币起</td><td>李白 · 青莲醉客（1888 币）、瑶 · 敦煌伎乐天（1888 币）、诸葛亮 · 青冥卧龙（1888 币）、孙悟空 · 天命人（1888 币）</td></tr>
                <tr><td>神话</td><td class="rbNum">2000 币起</td><td>孙悟空 · 机神、后羿 · 机神、吕布 · 赤日神驹（均 2088 币，白金框）</td></tr>"""
    new_tbl = """                <tr><td>精品</td><td class="rbNum">666 币</td><td>暂无在售</td></tr>
                <tr><td>史诗</td><td class="rbNum">888 币</td><td>李白 · 墨霜剑歌、妲己 · 金阙九尾、大乔 · 沧海、韩信 · 白夜玄锋</td></tr>
                <tr><td>传说</td><td class="rbNum">1288 币</td><td>李白 · 青莲醉客、貂蝉 · 霜月飞凰、蔡文姬 · 星梦摇篮、瑶 · 敦煌伎乐天、诸葛亮 · 青冥卧龙、孙悟空 · 黑悟空</td></tr>
                <tr><td>神话</td><td class="rbNum">1688 币</td><td>孙悟空 · 机神、后羿 · 机神、吕布 · 赤日神驹（白金框）</td></tr>"""
    html = sub(html, old_tbl, new_tbl, '价格表'); log.append('规则弹窗价格表已更新')

    old_rb = '稀有度按价格自动判：<b>≥2000 神话（白金框）、≥1800 传说（赤金框）、≥1200 史诗、≥1000 精品</b>，限定只发不卖。'
    new_rb = '稀有度按价格自动判：<b>≥1688 神话（白金框）、≥1288 传说（赤金框）、≥888 史诗、≥666 精品</b>，限定只发不卖。'
    html = sub(html, old_rb, new_rb, '分档说明'); log.append('分档说明文案已更新')

    html = sub(html, '<div class="rbCard"><b>商店兑换</b><span>1000 / 1200 币，随时买</span></div>',
               '<div class="rbCard"><b>商店兑换</b><span>666 / 888 币，随时买</span></div>', '来路卡片'); log.append('来路卡片文案已更新')

    # ---- 5. 黑悟空：改名 + 立绘描述 ----
    old_sk = """  /* ↓ 2026.12.12：孙悟空第二款，黑神话·天命人风格 */
  { id:'wukong:tianming', hero:8, name:'天命人', note:'暗金大圣甲 · 凤翅金冠 · 金箍棒', img:'__K15__', card:'__PS15__', sp:null,
    desc:'凤翅紫金冠上一对长雉鸡翎向后扬开，冠前金箍压额，猴面、金睛。暗铁黑的大圣甲：双肩兽首吞肩衔环，胸口整片云雷纹浮雕嵌着红宝珠，赤红绸带与金流苏从肩头垂落；腰束暗红织金，前后两层战裙——上层铁灰鱼鳞甲片，下层暗红缠枝金锦。护臂护胫同为黑金甲片，兽爪护手、赤金靴头。右手斜握如意金箍棒，棍身暗金蟠龙浮雕、两端赤金箍，棍尾点地。' }"""
    new_sk = """  /* ↓ 2026.12.15：孙悟空第二款，黑悟空——紫翎金甲、金雷缠绕 */
  { id:'wukong:tianming', hero:8, name:'黑悟空', note:'紫翎金甲 · 金雷缠绕', img:'__K15__', card:'__PS15__', sp:null,
    desc:'黑面金睛的猴王，凤翅紫金冠插一对紫色雉翎向后扬开；金黑重甲压满龙鳞云雷纹，双肩兽首吞肩衔环，赤红绸带与金流苏垂落，腰束暗红织金。周身金色雷弧缠绕，如意金箍棒斜扛在肩，脚下是崩裂的黑色岩石，气势压人。' }"""
    html = sub(html, old_sk, new_sk, '黑悟空条目'); log.append('黑悟空条目已改名')

    with open(DEV, 'wb') as f:
        if bom:
            f.write(b'\xef\xbb\xbf')
        f.write(html.encode('utf-8'))
    for l in log:
        print(' -', l)
    print('完成，文件 %.1f KB' % (len(html.encode('utf-8')) / 1024))

if __name__ == '__main__':
    main()