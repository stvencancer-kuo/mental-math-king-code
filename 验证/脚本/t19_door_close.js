const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const OUT = process.argv[3];
const PORT = 9356;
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
  const prof = path.join(require('os').tmpdir(), '_cdp_v6_' + Date.now());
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
  const t0 = Date.now();
  const marks = [
    [800,  'g1_入场.png'],
    [1900, 'g2_对峙.png'],
    [2500, 'g3_门合拢中.png'],
    [2900, 'g4_门闭合.png'],
    [3080, 'g5_爆光.png'],
    [3180, 'g5b_光柱.png'],
    [3380, 'g5c_光柱满.png'],
    [3450, 'g6_白屏.png'],
    [4600, 'g7_结束态.png']
  ];
  for (const [ms, name] of marks) {
    const wait = ms - (Date.now() - t0);
    if (wait > 0) await sleep(wait);
    await shot(name);
  }
  console.log('errors:', errs.length ? errs : 'none');
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });