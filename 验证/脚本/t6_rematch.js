(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = {};
  window.__ERR = [];
  window.onerror = m => window.__ERR.push(String(m));

  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));

  // 第一局：打到有题卡（不结束），然后强行 KO 回菜单
  document.querySelector('#startBtn').click();
  await sleep(1500);
  out.q1 = { hp: G.hp.slice(), opts: G.opts[0].map(o => o.key) };
  G.hp = [120, 0]; D.hp();
  await sleep(1600);                     // 等 endMatch + 结算幕
  out.afterKO = { state: G.state, overShown: !document.querySelector('#over').classList.contains('hidden') };

  // 回选人页，再开第二局：在「准备…」的 0.7 秒里按 1 键
  document.querySelector('#againBtn').click();
  await sleep(500);
  out.backToMenu = { state: G.state, panelBtns: document.querySelector('#panel1').children.length, qKept: G.q && G.q.stem };
  document.querySelector('#startBtn').click();
  await sleep(120);
  out.newMatch = { state: G.state, hp: G.hp.slice(), stat: [G.stat[0].r, G.stat[0].w], qIsOld: G.q && G.q.stem };
  document.dispatchEvent(new KeyboardEvent('keydown', { key: '1', bubbles: true }));
  await sleep(120);
  out.afterKey = { hp: G.hp.slice(), stat: [G.stat[0].r, G.stat[0].w], err: window.__ERR.slice() };
  await sleep(1400);
  out.afterNextQ = { hp: G.hp.slice(), qi: G.qIndex, stat: [G.stat[0].r, G.stat[0].w], state: G.state };
  return out;
})()
