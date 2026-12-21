// 以 #splash 进入 closing（T_CLOSE=2150）为基准校准，再按相对时刻精确取帧
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const OUT = process.argv[3];
const PORT = 9366;
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function getWs() {
  for (let i = 0; i < 90; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${PORT}/json/list`);
      const l = await r.json(); const p = l.find(t => t.type === 'page');
      if (p) return p.webSocketDebuggerUrl;
    } catch (e) {}
    await sleep(300);
  }
  throw new Error('no devtools');
}
(async () => {
  const prof = path.join(require('os').tmpdir(), '_cdp_sp2_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio','--autoplay-policy=no-user-gesture-required',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map(); const errs = [];
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') {
      const d = m.params.exceptionDetails;
      errs.push((d.text || '') + ' ' + ((d.exception && d.exception.description) || '').slice(0, 160));
    }
  };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  const evalv = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true }); return r.result.result.value; };
  const shot = async n => {
    const r = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(OUT, n), Buffer.from(r.result.data, 'base64'));
  };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });

  const tNav = Date.now();
  await send('Page.navigate', { url: 'file:///' + FILE.replace(/\\/g, '/') });

  // 等开场层出现
  for (let i = 0; i < 600; i++) {
    if (await evalv('!!document.getElementById("splash")')) break;
    await sleep(30);
  }
  const tShow = Date.now();
  // 等进入 closing（时间轴 2150ms）
  let tClose = 0;
  for (let i = 0; i < 900; i++) {
    const cls = await evalv('(function(){var s=document.getElementById("splash");return s? s.className : "__gone__";})()');
    if (cls.indexOf('closing') >= 0) { tClose = Date.now(); break; }
    if (cls === '__gone__') { tClose = Date.now(); break; }
    await sleep(30);
  }
  console.log('页面加载→开场出现', tShow - tNav, 'ms；开场出现→closing', tClose - tShow, 'ms（脚本内应为 2150）');

  const plan = [[850,'t1_迸光.png'],[1300,'t2_白屏.png'],[2500,'t3_白幕退.png'],[3200,'t4_开始界面.png']];
  for (const [off, name] of plan) {
    const wait = (tClose + off) - Date.now();
    if (wait > 0) await sleep(wait);
    await shot(name);
    console.log('  shot', name, 'at closing+' + (Date.now() - tClose) + 'ms');
  }
  await sleep(400);
  const st = await evalv('JSON.stringify({splash:!!document.getElementById("splash"),menu:getComputedStyle(document.getElementById("menu")).display,startBtn:!!document.getElementById("startBtn")})');
  console.log('最终状态', st);
  console.log('JS 异常:', errs.length ? errs.slice(0,4) : 'none');
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });