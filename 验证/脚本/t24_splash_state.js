const { spawn } = require('child_process');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const PORT = 9364;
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
  const prof = path.join(require('os').tmpdir(), '_cdp_pr2_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--mute-audio',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  const evalv = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true }); return r.result.result.value; };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: 'file:///' + FILE.replace(/\\/g, '/') });
  for (let i = 0; i < 400; i++) { if (await evalv('!!document.getElementById("splash")')) break; await sleep(50); }
  const t0 = Date.now();
  for (let k = 0; k < 16; k++) {
    const info = await evalv(`(function(){var s=document.getElementById('splash');
      return JSON.stringify({t:${'0'}, exist:!!s, cls:s? s.className:'-', op:s? getComputedStyle(s).opacity:'-',
        z:s? getComputedStyle(s).zIndex:'-', pe:s? getComputedStyle(s).pointerEvents:'-', menu: getComputedStyle(document.getElementById('menu')).display});})()`);
    console.log(String(Date.now() - t0).padStart(5), info);
    await sleep(500);
  }
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });