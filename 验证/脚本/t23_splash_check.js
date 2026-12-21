// 开场界面接入验证：等 #splash 出现后按相对时间取帧，并检查收场后是否露出开始界面
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const OUT = process.argv[3];
const PORT = 9362;
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function getWs() {
  for (let i = 0; i < 80; i++) {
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
  const prof = path.join(require('os').tmpdir(), '_cdp_sp_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio','--autoplay-policy=no-user-gesture-required',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map(); const errs = []; const logs = [];
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') {
      const d = m.params.exceptionDetails;
      errs.push((d.text || '') + ' @' + (d.lineNumber||'?') + ' ' + ((d.exception && d.exception.description) || '').slice(0,200));
    }
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') {
      logs.push(m.params.args.map(a => a.value || a.description || '').join(' ').slice(0, 200));
    }
  };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  const evalv = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true });
    return r.result && r.result.result ? r.result.result.value : undefined;
  };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });

  const t_nav = Date.now();
  await send('Page.navigate', { url: 'file:///' + FILE.replace(/\\/g, '/') });

  // 等开场层出现
  let appeared = false;
  for (let i = 0; i < 400; i++) {
    if (await evalv('!!document.getElementById("splash")')) { appeared = true; break; }
    await sleep(50);
  }
  const t0 = Date.now();
  console.log('splash 出现耗时', t0 - t_nav, 'ms, appeared =', appeared);

  const frames = [[700,'s1_对峙.png'],[1900,'s2_合拢前.png'],[2700,'s3_门合拢.png'],[3150,'s4_迸光.png'],[3600,'s5_白屏.png'],[5200,'s6_收场.png']];
  for (const [ms, name] of frames) {
    const wait = ms - (Date.now() - t0);
    if (wait > 0) await sleep(wait);
    const r = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(OUT, name), Buffer.from(r.result.data, 'base64'));
    console.log('  shot', name, 'at', Date.now() - t0, 'ms');
  }

  await sleep(600);
  const state = await evalv('JSON.stringify({splash:!!document.getElementById("splash"),menu:!!document.querySelector("#menu")&&getComputedStyle(document.querySelector("#menu")).display,startBtn:!!document.getElementById("startBtn"),audio:["snVoice","snDoor","snBurst"].filter(function(i){return !!document.getElementById(i);}).length})');
  console.log('收场状态', state);
  console.log('JS 异常:', errs.length ? errs.slice(0,5) : 'none');
  console.log('console.error:', logs.length ? logs.slice(0,5) : 'none');
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });