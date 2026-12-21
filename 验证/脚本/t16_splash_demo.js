const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const OUT = process.argv[3];
const PORT = 9350;
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function getWs() {
  for (let i = 0; i < 60; i++) {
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
  const prof = path.join(require('os').tmpdir(), '_cdp_splash_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map(); const errs = [];
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errs.push(String(m.params.exceptionDetails.text).slice(0,160));
  };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  const shot = async n => { const r = await send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, n), Buffer.from(r.result.data, 'base64')); console.log('  shot', n); };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: 'file:///' + FILE.replace(/\\/g, '/') });

  // 图片就绪后计时开始，这里按“约 1.2s 后开表”估计：先等 1.4s 再逐帧
  await sleep(1500); await shot('s1_开场.png');
  await sleep(600);  await shot('s2_标题落定.png');
  await sleep(1200); await shot('s3_中段.png');
  await sleep(1600); await shot('s4_收尾.png');
  await sleep(900);  await shot('s5_结束态.png');
  console.log('errors:', errs.length ? errs : 'none');
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });