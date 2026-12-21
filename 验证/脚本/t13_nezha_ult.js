const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const HTML = process.argv[2];
const OUT = process.argv[3];
const PORT = 9341;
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
  const prof = path.join(require('os').tmpdir(), '_cdp_nz_' + Date.now());
  const ch = spawn(CHROME, ['--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',
    `--remote-debugging-port=${PORT}`,`--user-data-dir=${prof}`,'--window-size=1600,900','about:blank'], { stdio: 'ignore' });
  const ws = new WebSocket(await getWs());
  let id = 0; const pend = new Map();
  const errs = [];
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errs.push(JSON.stringify(m.params.exceptionDetails.exception && m.params.exceptionDetails.exception.description || m.params.exceptionDetails.text).slice(0, 200));
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errs.push('console: ' + JSON.stringify(m.params.args.map(a => a.value)).slice(0, 200));
  };
  await new Promise(r => ws.onopen = r);
  const send = (m, p = {}) => new Promise(res => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
  const ev = async x => { const r = await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); if (r.result && r.result.exceptionDetails) errs.push('EVAL ' + JSON.stringify(r.result.exceptionDetails).slice(0, 200)); return r.result && r.result.result ? r.result.result.value : undefined; };
  const shot = async n => { const r = await send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, n), Buffer.from(r.result.data, 'base64')); console.log('  shot', n); };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: 'file:///' + HTML.replace(/\\/g, '/') });
  await sleep(6000);

  // 清掉上一轮残留，保证是干净的首屏
  await ev("['wzks_students_v2','wzks_season_v1','wzks_skins_v1','wzks_matches_v1'].forEach(k=>localStorage.removeItem(k))");
  await send('Page.reload'); await sleep(6000);

  console.log('fill:', await ev("(()=>{const a=document.getElementById('sid1'),b=document.getElementById('sid2');a.value='31';b.value='32';[a,b].forEach(e=>{e.dispatchEvent(new Event('input'));e.dispatchEvent(new Event('change'));});return a.value+'/'+b.value;})()"));
  console.log('pick:', await ev("(()=>{const a=[...document.querySelectorAll('.rchar')];a[15].click();return a[15].className;})()"));
  await sleep(400);
  console.log('start:', await ev("(()=>{document.getElementById('startBtn').click();return 'ok';})()"));
  await sleep(2400);
  console.log('state:', await ev("JSON.stringify({st:__GAME.state,pick:__GAME.pick,q:!!__GAME.q})"));

  // 普攻一次做对照
  await ev("__ATK(0, 18, false)");
  await sleep(560); await shot('08_普攻火尖枪.png');
  await sleep(1600);

  // 必杀
  console.log('ult:', await ev("(()=>{__ATK(0, 42, true);return 'fired';})()"));
  await sleep(300); await shot('09_必杀_蓄力施法.png');
  await sleep(360); await shot('10_必杀_三头.png');
  await sleep(130); await shot('11_必杀_六臂1.png');
  await sleep(130); await shot('12_必杀_六臂2.png');
  await sleep(140); await shot('13_必杀_混天绫.png');
  await sleep(150); await shot('14_必杀_收尾.png');
  await sleep(900);
  console.log('after ult:', await ev("JSON.stringify({st:__GAME.state,hp:__GAME.hp,items:(__FX.items()||[]).length})"));
  console.log('errors:', errs.length ? errs : 'none');
  ws.close(); ch.kill(); process.exit(0);
})().catch(e => { console.log('ERR', e.message); process.exit(1); });