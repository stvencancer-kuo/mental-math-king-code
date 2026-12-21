# -*- coding: utf-8 -*-
"""把 7 类四选一题库与下拉勾选 UI 写进 _template.html"""
import io, os, re
ROOT = r'C:\Users\Vision\Doubao\chats\2026-12-01\new-chat-1'
p = os.path.join(ROOT, 'assets', '_template.html')
s = io.open(p, encoding='utf-8').read()

QDATA = io.open(os.path.join(ROOT, 'assets', 'bank', '_qdata.js'), encoding='utf-8').read()

NEW_BANK = '''/* =========================================================
   题库：五年级上册 780 题 → 269 题四选一（9~12 秒可算）
   ---------------------------------------------------------
   来源《五年级上册计算专项题库（780题）》：
   - 竖式计算全删；判断题、脱式两步题、竖式类填空全删
   - 口算过难（两位数乘两位小数、小数乘小数进位多）的剔除
   - 其余改成四选一，三个干扰项取自同一题型的典型错法（小数点错位/多加一次/漏平方等）
   - 每类题量：加减 75 / 乘法 20 / 单位换算 37 / 三角形 39 / 用字母 15 / 面积 64 / 因数 19
   ========================================================= */
''' + QDATA + '''

/* ---- 题型：勾几类就只在几类里随机，每类机会均等 ---- */
var TYPES = {
  addsub: { label:'小数加减法' },
  mul:    { label:'小数乘法' },
  unit:   { label:'单位换算' },
  tri:    { label:'三角形再认识' },
  letter: { label:'用字母表示' },
  poly:   { label:'多边形的面积' },
  factor: { label:'倍数与因数' }
};
var TYPE_ORDER = ['addsub','mul','unit','tri','letter','poly','factor'];

/* 把当前勾选的题型记进出题表（makeQuestion 直接读 BANKS.live） */
function buildBank(){
  var ts = (G.types || []).filter(function(k){ return QDATA[k] && QDATA[k].length; });
  if(!ts.length) ts = ['addsub'];
  BANKS.live = ts;
  return 'live';
}

/* 从勾选的题型里等概率挑一类，再在该类里随机取一题；最近 6 题不重复 */
function makeQuestion(){
  var ts = (BANKS.live && BANKS.live.length) ? BANKS.live : ['addsub'];
  if(!G.recent) G.recent = [];
  for(var i=0;i<80;i++){
    var k = ts[randInt(0, ts.length-1)] || ts[0];
    var arr = QDATA[k];
    if(!arr || !arr.length) continue;
    var it = arr[randInt(0, arr.length-1)];
    if(!it || !it.a || !it.w || it.w.length !== 3) continue;
    if(G.recent.indexOf(it.s) >= 0) continue;
    G.recent.push(it.s);
    if(G.recent.length > 6) G.recent.shift();
    var opts = [{ key:it.a, html:it.a }];
    for(var j=0;j<3;j++) opts.push({ key:'w' + j, html:it.w[j] });
    return { sub:TYPES[k].label, stem:it.s, answerKey:it.a, opts:shuffle(opts) };
  }
  return { sub:'小数加减法', stem:'0.5+0.5= ？', answerKey:'1',
           opts:shuffle([{key:'1',html:'1'},{key:'0.1',html:'0.1'},{key:'10',html:'10'},{key:'1.1',html:'1.1'}]) };
}

'''

i0 = s.index('/* ---- 题库调度')
i1 = s.index('/* =========================================================\n   3. 音效')
s = s[:i0] + NEW_BANK + s[i1:]

# ---------- UI ----------
UI_OLD_START = '      <div class="seg multi" id="typeSeg">'
j0 = s.index(UI_OLD_START)
j1 = s.index('    <div class="typeTip">', j0)
UI_NEW = '''      <div class="typeDrop" id="typeDrop">
        <button type="button" class="tdBtn" id="tdBtn" aria-haspopup="true" aria-expanded="false">
          <span class="tdSum" id="tdSum">已选 7 类</span><i class="tdCaret"></i>
        </button>
        <div class="tdPanel" id="tdPanel">
          <label class="tdOpt checked"><input type="checkbox" value="addsub" checked><span>小数加减法</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="mul" checked><span>小数乘法</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="unit" checked><span>单位换算（长度 · 质量 · 面积）</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="tri" checked><span>三角形再认识</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="letter" checked><span>用字母表示</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="poly" checked><span>多边形的面积</span></label>
          <label class="tdOpt checked"><input type="checkbox" value="factor" checked><span>倍数与因数</span></label>
          <div class="tdActs"><button type="button" data-all="1">全选</button><button type="button" data-none="1">只留一类</button></div>
        </div>
      </div>
    </div>
'''
s = s[:j0] + UI_NEW + s[j1:]

# typeTip 文案
s = s.replace('<div class="typeTip">可多选：勾几类，出题就在这几类里随机；至少留一类</div>',
              '<div class="typeTip">点开下拉勾选题型：勾几类，出题就在这几类里随机；至少留一类</div>')

# ---------- CSS ----------
CSS_ANCHOR = '.typeTip{margin:10px 0 0 124px;font-size:15px;color:#a8bcd8;letter-spacing:1px}'
CSS_NEW = CSS_ANCHOR + '''
/* ---- 题型下拉勾选（KOF：白框黑底红块斜切） ---- */
.typeDrop{position:relative;display:inline-block;z-index:80}
.tdBtn{display:flex;align-items:center;gap:18px;min-width:330px;
  font-family:inherit;font-size:21px;font-weight:900;font-style:italic;letter-spacing:2px;
  color:#fff;background:#131319;border:3px solid #fff;border-radius:0;
  padding:11px 18px;cursor:pointer;transform:skewX(-7deg);box-shadow:0 6px 0 #08080d}
.tdBtn:hover{background:#1b1b24}
.tdBtn.on{background:#e60012;box-shadow:0 6px 0 #08080d,0 0 26px rgba(230,0,18,.75)}
.tdBtn .tdSum{flex:1;text-align:left}
.tdBtn .tdSum em{font-style:normal;color:#ffd400;margin:0 2px}
.tdBtn.on .tdSum em{color:#fff}
.tdCaret{width:0;height:0;border-left:9px solid transparent;border-right:9px solid transparent;
  border-top:11px solid #fff;transition:transform .16s}
.tdBtn.on .tdCaret{transform:rotate(180deg)}
.tdPanel{display:none;position:absolute;left:0;top:calc(100% + 12px);width:380px;
  background:#0b0b10;border:3px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.62);
  padding:8px 0 0;text-align:left}
.tdPanel.on{display:block;animation:tdIn .14s ease-out}
@keyframes tdIn{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
.tdOpt{display:flex;align-items:center;gap:12px;padding:9px 16px;cursor:pointer;
  font-size:19px;font-weight:900;letter-spacing:1px;color:#c3d3ee;
  border-left:5px solid transparent;white-space:nowrap}
.tdOpt:hover{background:#17171f;color:#fff}
.tdOpt.checked{color:#fff;border-left-color:#e60012;background:#121218}
.tdOpt input{appearance:none;-webkit-appearance:none;width:20px;height:20px;margin:0;flex:0 0 auto;
  background:#131319;border:3px solid #fff;transform:skewX(-7deg);cursor:pointer;position:relative}
.tdOpt input:checked{background:#e60012}
.tdOpt input:checked::after{content:"";position:absolute;left:5px;top:1px;width:5px;height:11px;
  border-right:3px solid #fff;border-bottom:3px solid #fff;transform:rotate(42deg)}
.tdActs{display:flex;gap:10px;padding:10px 14px;margin-top:6px;border-top:2px solid #23232d;
  background:#08080d}
.tdActs button{flex:1;font-family:inherit;font-size:16px;font-weight:900;font-style:italic;
  letter-spacing:2px;color:#fff;background:#131319;border:2px solid #fff;padding:7px 0;cursor:pointer}
.tdActs button:hover{background:#e60012}'''
assert CSS_ANCHOR in s
s = s.replace(CSS_ANCHOR, CSS_NEW, 1)

# ---------- JS 题型勾选 ----------
k0 = s.index('/* ---------- 题型多选 ---------- */')
k1 = s.index('/* ---------- 选角色 ---------- */')
JS_NEW = '''/* ---------- 题型下拉勾选 ---------- */
var typeSeg = document.getElementById('typeDrop');
var tdBtn = document.getElementById('tdBtn');
var tdPanel = document.getElementById('tdPanel');
var tdSum = document.getElementById('tdSum');

function typeBoxes(){ return tdPanel.querySelectorAll('input[type="checkbox"]'); }
function readTypes(){
  var arr = [], bs = typeBoxes();
  for(var i=0;i<bs.length;i++) if(bs[i].checked) arr.push(bs[i].value);
  return arr;
}
function paintTypeUI(){
  var bs = typeBoxes(), names = [];
  for(var i=0;i<bs.length;i++){
    bs[i].parentNode.classList.toggle('checked', bs[i].checked);
    if(bs[i].checked && TYPES[bs[i].value]) names.push(TYPES[bs[i].value].label);
  }
  if(!names.length){ tdSum.textContent = '未选题型'; tdBtn.title = ''; return; }
  tdSum.innerHTML = '已选 <em>' + names.length + '</em> 类 · ' + names[names.length-1] + (names.length > 1 ? ' 等' : '');
  tdBtn.title = names.join('、');
}
function refreshBank(){
  var ts = readTypes();
  if(!ts.length){                       /* 兜底：至少留一类 */
    var first = typeBoxes()[0];
    if(first){ first.checked = true; ts = [first.value]; }
  }
  G.types = ts;
  paintTypeUI();
  try{ localStorage.setItem('wzks_types_v2', ts.join(',')); }catch(e){}
  return buildBank();
}
function openTypeDrop(open){
  var on = (open === undefined) ? !tdPanel.classList.contains('on') : !!open;
  tdPanel.classList.toggle('on', on);
  tdBtn.classList.toggle('on', on);
  tdBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
}
tdBtn.addEventListener('click', function(ev){ ev.stopPropagation(); openTypeDrop(); });
tdPanel.addEventListener('click', function(ev){
  ev.stopPropagation();
  var b = ev.target.closest('button');
  if(b){
    var bs = typeBoxes(), i;
    if(b.getAttribute('data-all')){
      for(i=0;i<bs.length;i++) bs[i].checked = true;
    }else if(b.getAttribute('data-none')){
      for(i=0;i<bs.length;i++) bs[i].checked = (i === 0);
      if(bs[0]) toast('至少留一类，已保留「' + bs[0].parentNode.textContent.trim() + '」', 1600);
    }else{
      return;
    }
    G.bank = refreshBank();
    G.recent = [];
    return;
  }
  if(tdPanel.classList.contains('on')) openTypeDrop(false);
});
tdPanel.addEventListener('change', function(ev){
  var t = ev.target;
  if(!t || t.type !== 'checkbox') return;
  if(!t.checked && readTypes().length === 0){      /* 最后一个不许取消 */
    t.checked = true;
    toast('至少留一个题型', 900);
    return;
  }
  G.bank = refreshBank();
  G.recent = [];
});
document.addEventListener('click', function(){ if(tdPanel.classList.contains('on')) openTypeDrop(false); });
document.addEventListener('keydown', function(ev){ if(ev.key === 'Escape') openTypeDrop(false); });
/* 恢复上次勾选的题型 */
(function(){
  var saved = null;
  try{ saved = localStorage.getItem('wzks_types_v2'); }catch(e){}
  if(saved){
    var arr = saved.split(','), bs = typeBoxes();
    for(var i=0;i<bs.length;i++) bs[i].checked = arr.indexOf(bs[i].value) >= 0;
    if(!readTypes().length && bs[0]) bs[0].checked = true;
  }
  G.bank = refreshBank();
})();

'''
s = s[:k0] + JS_NEW + s[k1:]

# ---------- 默认题型 ----------
s = s.replace("bank:'live', types:['mul','addsub'],", "bank:'live', types:['addsub','mul','unit','tri','letter','poly','factor'],")

io.open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.encode('utf-8')))
