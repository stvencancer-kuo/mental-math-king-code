// 按"单帧独立导航"精确取帧：每次重新加载页面，只拍一个时刻，避免连续截图互相拖延
// 用法: node t22_multi.js <html绝对路径> <输出目录> 3120:b1_竖光.png 3300:b2_峰值.png 3520:b3_白闪.png
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const FILE = process.argv[2];
const OUT = process.argv[3];
const FRAMES = process.argv.slice(4).map(s => { const i = s.lastIndexOf(':'); return [Number(s.slice(0, i)), s.slice(i + 1)]; });
const PORT = 9360;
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
  const prof = path.join(require('os').tmpdir(), '_cdp_m_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  const url = 'file:///' + FILE.replace(/\\/g, '/');
  for (let i = 0; i < FRAMES.length; i++) {
    const [ms, name] = FRAMES[i];
    await send('Page.navigate', { url: url + '?f=' + i });
    await sleep(ms);
    const probe = await send('Runtime.evaluate', { expression: 'Math.round(performance.now())', returnByValue: true });
    const r = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(OUT, name), Buffer.from(r.result.data, 'base64'));
    console.log('  shot', name, 'page≈' + probe.result.result.value + 'ms');
  }
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });