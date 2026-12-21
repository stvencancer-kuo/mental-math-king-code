(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, out = { errs: [] };
  window.__ERR = [];
  window.onerror = function (m, s, l, c, e) { window.__ERR.push(String(m)); };
  window.addEventListener('unhandledrejection', e => window.__ERR.push('REJ:' + e.reason));

  // 直接点开局，然后在 0.7 秒"准备"窗口里按答题键
  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(80);
  out.stateInWindow = G.state;
  out.qInWindow = G.q;
  out.panelChildren = [document.querySelector('#panel1').children.length, document.querySelector('#panel2').children.length];
  document.dispatchEvent(new KeyboardEvent('keydown', { key: '1', bubbles: true }));
  await sleep(60);
  out.errAfterKey1 = window.__ERR.slice();
  out.hpAfter = G.hp.slice();
  out.statAfter = [G.stat[0].r, G.stat[0].w];
  out.stateAfter = G.state;

  await sleep(1200);
  out.qAfter = !!G.q;
  out.errFinal = window.__ERR.slice();
  return out;
})()
