// 多步截图：依次执行步骤并对每一步截屏，用来肉眼审界面精细度
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const URL = process.argv[2];
const OUTDIR = process.argv[3];
const PORT = 9510 + Math.floor(Math.random() * 40);
const profile = path.join(process.env.TEMP, 'cdp_sh_' + Date.now());

const child = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT,
  '--user-data-dir=' + profile, '--window-size=' + (process.env.WINSIZE || '1600,900'), '--hide-scrollbars',
  '--autoplay-policy=no-user-gesture-required', '--no-first-run', '--no-default-browser-check',
  '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
const getJSON = p => new Promise((res, rej) => {
  http.get({ host: '127.0.0.1', port: PORT, path: p }, r => {
    let d = ''; r.on('data', c => d += c); r.on('end', () => { try { res(JSON.parse(d)); } catch (e) { rej(e); } });
  }).on('error', rej);
});

(async () => {
  let tabs;
  for (let i = 0; i < 80; i++) {
    try { tabs = await getJSON('/json/list'); if (tabs && tabs.length) break; } catch (e) { }
    await sleep(250);
  }
  const tab = tabs.find(t => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  let id = 0; const waiting = new Map(); const logs = [];
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.method === 'Runtime.exceptionThrown') logs.push('EXC: ' + ((m.params.exceptionDetails.exception && m.params.exceptionDetails.exception.description) || m.params.exceptionDetails.text));
    if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); }
  };
  await new Promise(r => ws.onopen = r);
  const send = (method, params) => new Promise(r => {
    const i = ++id; waiting.set(i, r); ws.send(JSON.stringify({ id: i, method, params: params || {} }));
  });
  const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.result.value;
  const shot = async name => {
    const r = await send('Page.captureScreenshot', { format: 'png' });
    if (r.result && r.result.data) { fs.writeFileSync(path.join(OUTDIR, name + '.png'), Buffer.from(r.result.data, 'base64')); console.log('shot', name); }
  };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Page.navigate', { url: URL });
  await sleep(5000);
  await ev(`localStorage.clear(); location.reload();`); await sleep(5500);

  await shot('01_pick');                                   // 选人页
  await ev(`document.getElementById('ruleBtn').click()`); await sleep(700); await shot('02_rule');
  await ev(`document.getElementById('rbClose').click()`); await sleep(300);
  await ev(`document.querySelector('#sid1').value='31';document.querySelector('#sid1').dispatchEvent(new Event('input'));document.querySelector('#sid2').value='32';document.querySelector('#sid2').dispatchEvent(new Event('input'));`); await sleep(400);
  await shot('03_pick_filled');
  await ev(`document.querySelector('#shopBtn1').click()`); await sleep(1100); await shot('04_shop');
  await ev(`document.querySelector('#shopClose').click()`); await sleep(300);
  await ev(`document.querySelector('#startBtn').click()`); await sleep(1600); await shot('05_play');
  await ev(`__DBG.ans(0, __GAME.opts[0].findIndex(o=>o.key!==__GAME.q.answerKey))`); await sleep(500); await shot('06_wrong');
  await ev(`__DBG.ans(1, __GAME.opts[1].findIndex(o=>o.key!==__GAME.q.answerKey))`); await sleep(1800); await shot('07_next');
  // 打几下必杀
  for (let i = 0; i < 4; i++) { await ev(`(function(){var G=__GAME;var k=G.opts[0].findIndex(o=>o.key===G.q.answerKey);if(k>=0)__DBG.ans(0,k);})()`); await sleep(2400); }
  await shot('08_after_ult');
  await ev(`(function(){var G=__GAME;G.hp=[120,10];__DBG.hp();})()`); await sleep(200); await shot('09_laststand');
  await ev(`(function(){var G=__GAME;var k=G.opts[0].findIndex(o=>o.key===G.q.answerKey);if(k>=0)__DBG.ans(0,k);})()`); await sleep(3200); await shot('10_over');
  console.log('logs:', logs.length ? logs.join('\n') : 'none');
  ws.close(); child.kill(); setTimeout(() => process.exit(0), 300);
})().catch(e => { console.error('ERR', e); child.kill(); process.exit(1); });
