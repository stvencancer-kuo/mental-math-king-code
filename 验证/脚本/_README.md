# 验证脚本说明

这些脚本用来**在没有界面的情况下真实跑一遍游戏**（无头 Chrome + CDP），或**离线核算题库**。
不是给老师用的，是改完代码后自证用的。

## 前置

| 依赖 | 路径 |
| --- | --- |
| Node 24 | `C:\Users\Vision\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe` |
| Python 3 | `C:\Users\Vision\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe` |
| Chrome | `C:\Program Files\Google\Chrome\Application\chrome.exe` |

Chrome 需要能创建命名管道（沙箱里跑不了），而且必须是**完整权限**才启动得起来。

## 通用调用

```powershell
$node = "C:\Users\Vision\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe"
$game = "file:///" + ((Resolve-Path '.\王者口算\王者口算.html').Path -replace '\\','/')

# cdp.js 参数：<页面URL> <截图输出，用 - 表示不截> <要执行的脚本>
& $node .\验证\脚本\cdp.js $game .\验证\截图\临时.png .\验证\脚本\t1_match.js
```

脚本内容以**字符串表达式**注入页面执行，返回值会以 JSON 打印；页面里的 `__GAME`、`__DBG`、
`__SEASON`、`__SHOP` 是游戏自带的调试入口（模板末尾），可以直接驱动。

## 浏览器侧脚本（`t*.js`）

| 脚本 | 验什么 |
| --- | --- |
| `t1_match.js` | 整局：出题 → 连对 → 必杀 → K.O. → 结算 → 记分 |
| `t2_edge.js` | 边界：双方答错、超时、背水减伤、背水吃必杀封顶、双杀只结算一次 |
| `t4_ui.js` | 计算字号、血条有没有数字、两侧选项是否独立打乱 |
| `t5_startwin.js` | 开局「准备……」0.7 秒里按键会不会出事（修复后应无异常） |
| `t6_rematch.js` | 第二局会不会沿用上一局题卡（修复后应为 null） |
| `t7_repeat.js` | 按住数字键连发会怎样 |
| `t8_fixes.js` | **四项修复回归**：同号拦截 / 练习局不计分 / 正常局照常计分 / 存储失败横幅 |
| `t9_shot_play.js`、`t10_shot_practice.js` | 出对局页、练习局结算页的截图 |
| `t11_optfit.js` | 长选项（7~9 字符）会不会撑破按钮 |
| `t12_smoke.js` | 冒烟：页面能开、调试入口在 |
| `t13_nezha_ult.js` | 哪吒普攻 + 「三头六臂」必杀逐帧：蓄力、法相三头、六臂连刺、混天绫、收尾共 7 张 |
| `t15_red_seq.js` | 同上但专测红方（P2）：确认镜向后特效方向、位置不反 |
| `shots.js` | 一次跑完 10 个界面并逐屏截图（`$env:WINSIZE` 可改窗口尺寸，如 `1024,768`） |
| `t23_splash_check.js` | 开场界面一次拍 6 帧（对峙→合拢→迸光→白屏→收场），并检查收场后是否露出开始界面 |
| `t24_splash_state.js` | 只打状态时间线：`#splash` 的 class / opacity 每 0.5 秒一行，排查「开场层没消失挡住点击」最快 |
| `t25_splash_timeline.js` | 以关门时刻（脚本内 2.15s）为基准校准后精确取 4 帧：迸光 / 白屏 / 白幕退 / 开始界面 |
| `t26_menu_probe.js` | 选人页探针：题型/节奏同行、卡片与大框布局、版本号、副标题文案 |
| `t27_skin_bg.js` | 选中皮肤时大框是否挂上虚化卡面背景（`--cardBg` 伪元素） |
| `t28_card_preview.js` | 商店翻页卡面缩略图与标题 |
| `t29_rulebook.js` | 规则说明弹窗：顶部操作条、tab 结构、弹窗高度 |
| `t30_skin_real.js` | 皮肤实装到选人 / 对局立绘（透明底 webp 内联） |
| `t32_shop_heiwukong.js` | 商店黑悟空卡片：传说 1288 币、卡面与缩略图均已内联 |
| `t33_shop_detail.js` | 黑悟空详情页：标题、立绘 data URI 已内联 |
| `t34_rule_coin.js` | 规则弹窗「皮肤」页价格档位表（精品 666 / 史诗 888 / 传说 1288 / 神话 1688） |
| `t35_rule_skin_channels.js` | 规则「皮肤」页来路卡片：只剩商店兑换 / 赛季奖励 / 老师发放三条，且不含兑换码 |
| `t36_note_probe.js`、`t37_note_lines.js` | 排查说明文字被手册底边切掉（行框位置、容器高度） |
| `t38_book_heights.js` | 四个页签的内容高度 vs 手册可视高度，判断哪页会溢出被切 |
| `t39_rule_rank_shot.js` | 切到「段位」页后截图，核查整张段位表是否完整 |

## 题库侧脚本（`*.py`）

| 脚本 | 作用 |
| --- | --- |
| `bank_math.py` | 逐题复算小数加减/乘法与 gcd/lcm |
| `bank_rank.py` | 统计答案在四个选项里的大小名次（就是"264/264 第二小"那条证据） |
| `bank_sim.py` | 按源码算法模拟抽题，测重复率与兜底触发率 |
| `letter_confuse.py` | 字母题选项"去掉运算符后是否一样"的可辨识度统计 |
| `opt_len.py` | 选项字符串长度分布 |

注意：正式的题库体检脚本在工程里（`王者口算\assets\bank\_check_quality.py`），不要在验证目录里重复造。

## 截图目录

- `验证\截图\16x9\`：1600×900 设计稿下的逐屏截图
- `验证\截图\4x3\`：1024×768（4:3 投影）下的同一批截图，用来看缩放后的字号
- `验证\截图\早期\`：整理前零散截的图
