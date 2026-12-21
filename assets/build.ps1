# 构建脚本：把 assets/hero 里的英雄立绘与峡谷背景以 base64 内联进 HTML，输出单文件游戏
# 修改 _template.html 后，在 PowerShell 里执行： & ".\assets\build.ps1"
param([string]$Out = '王者口算.html', [string]$Template = '_template.html')
$ErrorActionPreference = 'Stop'
$dir    = Split-Path -Parent $PSScriptRoot   # 交接包内自动定位，原版为硬编码绝对路径
$assets = Join-Path $dir 'assets'
$hero   = Join-Path $assets 'hero'

function B64([string]$path){
  if(-not (Test-Path -LiteralPath $path)){ throw "缺少素材：$path" }
  return [Convert]::ToBase64String([IO.File]::ReadAllBytes($path))
}

$tplPath = Join-Path $assets $Template
if(-not (Test-Path -LiteralPath $tplPath)){ throw "缺少模板：$tplPath" }
$html = [IO.File]::ReadAllText($tplPath)

# 版本号：按构建时间自动生成，形如 v2026.12.02-1530
$ver = 'v' + (Get-Date).ToString('yyyy.MM.dd-HHmm')
$html = $html.Replace('__VER__', $ver)

# 峡谷背景
$html = $html.Replace('__BG__', 'data:image/jpeg;base64,' + (B64 (Join-Path $hero 'bg_arena.jpg')))

# 12 位英雄（顺序对应 ROSTER：中路3 / 上路3 / 打野3 / 辅助3 / 射手3）
$chars = @(
  '01_dayi.webp','02_diaochan.webp','03_zhugeliang.webp',
  '04_zhubajie.webp','05_lvbu.webp','06_huamulan.webp',
  '07_libai.webp','08_hanxin.webp','09_sunwukong.webp',
  '10_caiwenji.webp','11_yao.webp','12_daqiao.webp',
  '13_houyi.webp','14_luban.webp','15_sunshangxiang.webp',
  '16_nezha.webp'
)
for($i=0; $i -lt $chars.Count; $i++){
  $ph = '__C' + ($i+1) + '__'
  $html = $html.Replace($ph, 'data:image/webp;base64,' + (B64 (Join-Path $hero $chars[$i])))
}

# 结算页专属特写（半身立绘，15 位齐全）
$splash = [ordered]@{
  '__S1__'  = 'sp01_dayi.webp'
  '__S2__'  = 'sp02_diaochan.webp'
  '__S3__'  = 'sp03_zhugeliang.webp'
  '__S4__'  = 'sp04_zhubajie.webp'
  '__S5__'  = 'sp05_lvbu.webp'
  '__S6__'  = 'sp06_huamulan.webp'
  '__S7__'  = 'sp07_libai.webp'
  '__S8__'  = 'sp08_hanxin.webp'
  '__S9__'  = 'sp09_sunwukong.webp'
  '__S10__' = 'sp10_caiwenji.webp'
  '__S11__' = 'sp11_yao.webp'
  '__S12__' = 'sp12_daqiao.webp'
  '__S13__' = 'sp13_houyi.webp'
  '__S14__' = 'sp14_luban.webp'
  '__S15__' = 'sp15_sunshangxiang.webp'
  '__S16__' = 'sp16_nezha.webp'
}
foreach($k in $splash.Keys){
  if($html.Contains($k)){
    $html = $html.Replace($k, 'data:image/webp;base64,' + (B64 (Join-Path $hero $splash[$k])))
  }
}

# 皮肤专属立绘（带透明通道，商店大牌与对局里都换成这张）
$skinDir = Join-Path $assets 'skin'
$skinArt = [ordered]@{
  '__K1__' = 'libai_frost.webp'    # 李白 · 墨霜剑歌
  '__K2__' = 'dayi_ember.webp'     # 妲己 · 金阙九尾
  '__K3__' = 'diaochan_ice.webp'   # 貂蝉 · 霜月飞凰
  '__K4__' = 'caiwenji_dream.webp' # 蔡文姬 · 星梦摇篮
  '__K4G__' = 'caiwenji_dream_game.webp' # 蔡文姬 · 星梦摇篮（对局持星版）
  '__K5__' = 'libai_neon.webp'     # 李白 · 青莲醉月
  '__K6__' = 'dayi_cyber.webp'    # 妲己 · 紫夜魅影
  '__K7__' = 'libai_jianxian.webp' # 李白 · 赛季限定·青莲剑仙
  # 2026.12.11 第二批上架（7 款）
  '__K8__'  = 'yao_dunhuang_cut.webp'      # 瑶 · 敦煌伎乐天
  '__K9__'  = 'daqiao_tide.webp'           # 大乔 · 沧海
  '__K10__' = 'hanxin_white.webp'          # 韩信 · 白夜玄锋
  '__K11__' = 'wukong_mecha.webp'          # 孙悟空 · 机神
  '__K12__' = 'houyi_mecha.webp'           # 后羿 · 机神
  '__K13__' = 'lvbu_chitu.webp'            # 吕布 · 赤日神驹
  '__K14__' = 'zhugeliang_qinglong.webp'   # 诸葛亮 · 青冥卧龙
  '__K15__' = 'wukong_tianming.webp'       # 孙悟空 · 黑悟空（紫翎金甲、金雷缠绕）
  '__K16__' = 'sunshangxiang_mecha.webp'   # 孙尚香 · 末日机甲（黑绿机甲、重型弩炮）
  '__K17__' = 'lvbu_wushuang.webp'         # 吕布 · 无双魔神（黑红机甲、赤龙魔戟）
  # 商店翻页卡用的场景海报（4:3 整幅插画）
  '__PS1__' = 'libai_neon_card.webp'    # 青莲醉月 · 月下荷塘
  '__PS2__' = 'libai_frost_card.webp'   # 墨霜剑歌 · 霜夜孤峰（2026.12.16 去月亮版）
  '__PS3__' = 'dayi_ember_card.webp'    # 金阙九尾 · 赤金宫阙
  '__PS4__' = 'diaochan_card.webp'      # 霜月飞凰 · 月夜水晶水榭
  '__PS5__' = 'caiwenji_card.webp'      # 星梦摇篮 · 星空云端
  '__PS6__' = 'dayi_cyber_card.webp'  # 紫夜魅影 · 星夜紫晶宫阙
  '__PS7__' = 'libai_jianxian_card.webp'  # 青莲剑仙 · 青莲池月夜
  # 2026.12.12 第三批：给店里其他 8 款补上 4:3 卡面
  '__PS8__'  = 'yao_dunhuang_card.webp'        # 瑶 · 敦煌伎乐天 · 石窟藻井
  '__PS9__'  = 'daqiao_canghai_card.webp'      # 大乔 · 沧海 · 月夜海上仙岛
  '__PS10__' = 'hanxin_white_card.webp'        # 韩信 · 白夜玄锋 · 赛博天台
  '__PS11__' = 'wukong_mecha_card.webp'        # 孙悟空 · 机神 · 浮空机械都市
  '__PS12__' = 'houyi_mecha_card.webp'         # 后羿 · 机神 · 赤日金乌
  '__PS13__' = 'lvbu_chitu_card.webp'          # 吕布 · 赤日神驹 · 赤焰云海
  '__PS14__' = 'zhugeliang_qinglong_card.webp' # 诸葛亮 · 青冥卧龙 · 青龙穿云
  '__PS15__' = 'wukong_tianming_card.webp'     # 孙悟空 · 黑悟空 · 金色法相新背景（2026.12.18 定稿）
  '__PS16__' = 'sunshangxiang_mecha_card.webp' # 孙尚香 · 末日机甲 · 末日废土机甲空景
  '__PS17__' = 'lvbu_wushuang_card.webp'      # 吕布 · 无双魔神 · 赤龙魔城
  # 选人展示框专用「空场景」底图（1200x900，已在原卡面上去掉人物，避免和立绘重影）
  '__PB1__'  = 'libai_neon_bg.webp'            # 青莲醉月 · 月下荷塘
  '__PB2__'  = 'libai_frost_bg.webp'           # 墨霜剑歌 · 霜夜孤峰（2026.12.16 去月亮版）
  '__PB3__'  = 'dayi_ember_bg.webp'            # 金阙九尾 · 赤金宫阙
  '__PB4__'  = 'diaochan_bg.webp'              # 霜月飞凰 · 月夜水榭
  '__PB5__'  = 'caiwenji_bg.webp'              # 星梦摇篮 · 星空云端
  '__PB6__'  = 'dayi_cyber_bg.webp'            # 紫夜魅影 · 紫晶宫阙
  '__PB7__'  = 'libai_jianxian_bg.webp'        # 青莲剑仙 · 青莲池
  '__PB8__'  = 'yao_dunhuang_bg.webp'          # 敦煌伎乐天 · 石窟藻井
  '__PB9__'  = 'daqiao_canghai_bg.webp'        # 沧海 · 月夜海面
  '__PB10__' = 'hanxin_white_bg.webp'          # 白夜玄锋 · 赛博天台
  '__PB11__' = 'wukong_mecha_bg.webp'          # 机神 · 浮空机械都市
  '__PB12__' = 'houyi_mecha_bg.webp'           # 机神 · 赤日金乌
  '__PB13__' = 'wukong_tianming_bg.webp'       # 黑悟空 · 金色法相暗黑神庙空景（2026.12.18 定稿）
  '__PB14__' = 'sunshangxiang_mecha_bg.webp'   # 末日机甲 · 末日废土机甲空景
  '__PB15__' = 'lvbu_wushuang_bg.webp'        # 无双魔神 · 赤龙魔城空景
}
foreach($k in $skinArt.Keys){
  $html = $html.Replace($k, 'data:image/webp;base64,' + (B64 (Join-Path $skinDir $skinArt[$k])))
}

# 有皮肤英雄的胜利结算人物特写（750x1000 透明底 webp，2026.12.17 定稿）
$vicDir = Join-Path $skinDir 'victory'
$victoryArt = [ordered]@{
  '__SP1__'  = 'sp_dayi_cyber.webp'      # 妲己 · 紫夜魅影
  '__SP2__'  = 'sp_libai_neon.webp'      # 李白 · 青莲醉月
  '__SP3__'  = 'sp_libai_frost.webp'     # 李白 · 墨霜剑歌
  '__SP4__'  = 'sp_dayi_ember.webp'      # 妲己 · 金阙九尾
  '__SP5__'  = 'sp_diaochan_ice.webp'    # 貂蝉 · 霜月飞凰
  '__SP6__'  = 'sp_caiwenji_dream.webp'  # 蔡文姬 · 星梦摇篮
  '__SP7__'  = 'sp_libai_jianxian.webp'  # 李白 · 青莲剑仙
  '__SP8__'  = 'sp_yao_dunhuang.webp'    # 瑶 · 敦煌伎乐天
  '__SP9__'  = 'sp_daqiao_tide.webp'     # 大乔 · 沧海
  '__SP10__' = 'sp_hanxin_white.webp'    # 韩信 · 白夜玄锋
  '__SP11__' = 'sp_wukong_mecha.webp'    # 孙悟空 · 机神
  '__SP12__' = 'sp_houyi_mecha.webp'     # 后羿 · 机神
  '__SP13__' = 'sp_wukong_tianming.webp' # 孙悟空 · 黑悟空
  '__SP14__' = 'sp_sunshangxiang_mecha.webp' # 孙尚香 · 末日机甲
  '__SP15__' = 'sp_lvbu_wushuang.webp'   # 吕布 · 无双魔神
}
foreach($k in $victoryArt.Keys){
  $html = $html.Replace($k, 'data:image/webp;base64,' + (B64 (Join-Path $vicDir $victoryArt[$k])))
}

# 选人页段位加载框（2026.12.20 重做：7 档图素材版，透明/黑底叠在选人展示框上）
$rankDir = Join-Path $skinDir 'rank'
$rankArt = [ordered]@{
  '__RK0__' = 'rk_0.webp'   # 青铜
  '__RK1__' = 'rk_1.webp'   # 白银
  '__RK2__' = 'rk_2.webp'   # 黄金
  '__RK3__' = 'rk_3.webp'   # 铂金
  '__RK4__' = 'rk_4.webp'   # 钻石
  '__RK5__' = 'rk_5.webp'   # 星耀
  '__RK6__' = 'rk_6.webp'   # 最强王者
  '__RK6MASK__' = 'rk_6_mask.webp'   # 最强王者框「光栅」用的亮度蒙版（只让光栅落在框体上）
  '__RK0IN__' = 'rk_0_inner.webp'   # 各段位框内腔蒙版：立绘/皮肤卡面背景/底色裁进框内，不压框不出框
  '__RK1IN__' = 'rk_1_inner.webp'
  '__RK2IN__' = 'rk_2_inner.webp'
  '__RK3IN__' = 'rk_3_inner.webp'
  '__RK4IN__' = 'rk_4_inner.webp'
  '__RK5IN__' = 'rk_5_inner.webp'
  '__RK6IN__' = 'rk_6_inner.webp'
}
foreach($k in $rankArt.Keys){
  $html = $html.Replace($k, 'data:image/webp;base64,' + (B64 (Join-Path $rankDir $rankArt[$k])))
}

# 音乐：战斗 BGM（前奏 + 循环主段）与胜利音效，均为 CC0
$music = Join-Path $assets 'music'
$audio = [ordered]@{
  '__AUD_BGM1__' = @{ file = 'battle_jrpg_rock_intro.mp3'; mime = 'audio/mpeg' }
  '__AUD_BGM2__' = @{ file = 'battle_jrpg_rock_loop.mp3';  mime = 'audio/mpeg' }
  '__AUD_WIN__'  = @{ file = 'win_winneris.ogg';           mime = 'audio/ogg'  }
}
foreach($k in $audio.Keys){
  $m = $audio[$k]
  $html = $html.Replace($k, 'data:' + $m.mime + ';base64,' + (B64 (Join-Path $music $m.file)))
}

# 开场欢迎界面：城门战场背景 + 三轨音效（欢迎语音 / 关门轰鸣 / 门缝迸光）
$html = $html.Replace('__BGGATE__', 'data:image/jpeg;base64,' + (B64 (Join-Path $hero 'bg_gate.jpg')))
$snDir = Join-Path $assets 'audio\splash'
$snAudio = [ordered]@{
  '__SNV__' = '欢迎_英气女声.wav'
  '__SND__' = '关门轰鸣.wav'
  '__SNB__' = '迸光轰鸣.wav'
}
foreach($k in $snAudio.Keys){
  $html = $html.Replace($k, 'data:audio/wav;base64,' + (B64 (Join-Path $snDir $snAudio[$k])))
}

# 16 位英雄的必杀语音（编号与 ROSTER 顺序一致，男女声已按角色性别分开）
# 2026.12.14 起支持 wav（第 16 位哪吒为文字配音 wav），按扩展名给对应 mime
$voiceDir = Join-Path $assets 'voice_mp3'
$vparts = @()
$vfiles = Get-ChildItem -LiteralPath $voiceDir -File | Where-Object { $_.Extension -in '.mp3','.wav' } | Sort-Object Name
if($vfiles.Count -ne 16){ throw "必杀语音数量不对：$($vfiles.Count)（应为 16）" }
for($i = 0; $i -lt $vfiles.Count; $i++){
  $mime = if($vfiles[$i].Extension -eq '.wav'){ 'audio/wav' } else { 'audio/mpeg' }
  $vparts += ('"' + ($i + 1) + '":"data:' + $mime + ';base64,' + (B64 $vfiles[$i].FullName) + '"')
}
$html = $html.Replace('__VOICE__', '{' + ($vparts -join ',') + '}')

$left = [regex]::Matches($html, '__[A-Z0-9]+__')
if($left.Count -gt 0){ throw "还有未替换的占位符：$($left.Value -join ', ')" }

$out = Join-Path $dir $Out

# ---- 版本更新策略：覆盖前先自动归档旧版 ----
# 固定入口仍叫 $Out（默认 王者口算.html），保证浏览器 localStorage 存档不断档；
# 旧产物按它自身的版本号另存到 历史归档\自动归档\，需要回滚或对比时直接取用。
if(Test-Path -LiteralPath $out){
  $oldText = [IO.File]::ReadAllText($out, [Text.Encoding]::UTF8)
  $om = [regex]::Match($oldText, 'v20\d\d\.\d\d\.\d\d-\d{4}')
  if($om.Success){ $oldVer = $om.Value } else { $oldVer = 'unknown-' + (Get-Date).ToString('yyyyMMdd-HHmmss') }
  $arcDir = Join-Path $dir '历史归档\自动归档'
  if(-not (Test-Path -LiteralPath $arcDir)){ New-Item -ItemType Directory -Path $arcDir -Force | Out-Null }
  $arcFile = Join-Path $arcDir ('王者口算_' + $oldVer + '.html')
  if(-not (Test-Path -LiteralPath $arcFile)){
    Copy-Item -LiteralPath $out -Destination $arcFile
    "archived: $arcFile"
  }
}

[IO.File]::WriteAllText($out, $html, (New-Object System.Text.UTF8Encoding($false)))
"built: $out  ($([math]::Round((Get-Item -LiteralPath $out).Length / 1KB)) KB)  $ver"
