const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const PORT = 9358;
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
  const prof = path.join(require('os').tmpdir(), '_cdp_pr_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: 'file:///' + FILE.replace(/\\/g, '/') });
  const t0 = Date.now();
  const expr = `(function(){var f=document.querySelector('.flash'),s=document.getElementById('stage');
    return JSON.stringify({t:Math.round(performance.now()),cls:s.className,fo:getComputedStyle(f).opacity,
      sw:getComputedStyle(document.querySelector('.seam')).width,
      so:getComputedStyle(document.querySelector('.seam')).opacity});})()`;
  const rows = [];
  for (let i = 0; i < 70; i++) {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true });
    const v = r.result && r.result.result && r.result.result.value;
    if (v) rows.push({ wall: Date.now() - t0, ...JSON.parse(v) });
    await sleep(60);
  }
  rows.filter((r, i) => i % 2 === 0 || r.cls.indexOf('burst') >= 0).forEach(r =>
    console.log(`wall=${String(r.wall).padStart(5)} page=${String(r.t).padStart(5)} cls="${r.cls}" flash=${r.fo} seam=${r.sw}/${r.so}`));
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });