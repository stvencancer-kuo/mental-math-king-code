// 极简 CDP 客户端：加载页面 + 执行脚本 + 截图 + 收集控制台异常
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const URL = process.argv[2];
const OUT = (process.argv[3] || '').replace(/^-$/, '');   // PowerShell 会丢掉空字符串参数，用 - 占位
const SCRIPT = process.argv[4];
const PORT = 9455 + Math.floor(Math.random() * 40);
const profile = path.join(process.env.TEMP, 'cdp_wz_' + Date.now());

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
  for (let i = 0; i < 60; i++) {
    try { tabs = await getJSON('/json/list'); if (tabs && tabs.length) break; } catch (e) { }
    await sleep(250);
  }
  const tab = tabs.find(t => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  let id = 0; const waiting = new Map();
  const logs = [];
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.method === 'Runtime.exceptionThrown') logs.push('EXC: ' + ((m.params.exceptionDetails.exception && m.params.exceptionDetails.exception.description) || m.params.exceptionDetails.text));
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') logs.push('ERR: ' + m.params.args.map(a => a.value !== undefined ? a.value : a.description).join(' '));
    if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); }
  };
  await new Promise(r => ws.onopen = r);
  const send = (method, params) => new Promise(r => {
    const i = ++id; waiting.set(i, r);
    ws.send(JSON.stringify({ id: i, method, params: params || {} }));
  });
  const ev = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
    if (r.result && r.result.exceptionDetails) return { EVAL_ERROR: r.result.exceptionDetails.text, detail: (r.result.exceptionDetails.exception || {}).description };
    return r.result && r.result.result ? r.result.result.value : r;
  };
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Page.navigate', { url: URL });
  await sleep(5000);

  if (SCRIPT) {
    const script = fs.readFileSync(SCRIPT, 'utf8');
    console.error('[dbg] script chars=' + script.length + ' head=' + JSON.stringify(script.slice(0, 40)));
    const res = await ev(script);
    console.log(typeof res === 'string' ? res : JSON.stringify(res, null, 1));
  }
  if (logs.length) console.log('--- console ---\n' + logs.slice(-40).join('\n'));
  else console.log('--- console: 无异常 ---');

  if (OUT) {
    const shot = await send('Page.captureScreenshot', { format: 'png' });
    if (shot.result && shot.result.data) fs.writeFileSync(OUT, Buffer.from(shot.result.data, 'base64'));
  }
  ws.close(); child.kill();
  setTimeout(() => process.exit(0), 300);
})().catch(e => { console.error('ERR', e); child.kill(); process.exit(1); });
