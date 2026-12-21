(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = { steps: [] };
  const snap = () => ({ hp: G.hp.slice(), combo: G.combo.slice(), ult: G.ult.slice(), r: [G.stat[0].r, G.stat[1].r], w: [G.stat[0].w, G.stat[1].w], qi: G.qIndex, st: G.state });
  const ci = p => G.opts[p].findIndex(o => o.key === G.q.answerKey);
  const wi = p => G.opts[p].findIndex(o => o.key !== G.q.answerKey);

  // 清一下上一次的存档
  ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k));

  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  out.sidName1 = document.querySelector('#sidName1').textContent;
  document.querySelector('#startBtn').click();
  await sleep(1300);
  out.afterStart = snap();

  // 蓝方连答对 6 题，记录每次对方的掉血
  for (let n = 1; n <= 6; n++) {
    const before = G.hp[1];
    const idx = ci(0);
    D.ans(0, idx);
    await sleep(140);
    out.steps.push({ n: n, dmg: before - G.hp[1], ultWasReady: G.ult[0], comboAfter: G.combo[0], hp2: G.hp[1] });
    await sleep(1000);
  }
  out.midGame = snap();

  // 继续打完
  let guard = 0;
  while (G.state === 'playing' && guard++ < 30) {
    const k = ci(0);
    if (k >= 0) D.ans(0, k);
    await sleep(1100);
  }
  await sleep(1400);
  out.afterEnd = snap();
  out.overVisible = !document.querySelector('#over').classList.contains('hidden');
  out.overTitle = document.querySelector('#overTitle').textContent;
  out.stu31 = JSON.parse(localStorage.getItem('wzks_students_v2') || '{}')['31'] || null;
  out.season = JSON.parse(localStorage.getItem('wzks_season_v1') || 'null');
  out.matchLog = (JSON.parse(localStorage.getItem('wzks_matches_v1') || '[]')).length;
  out.seasonLine = document.querySelector('#seasonLine').textContent.replace(/\s+/g, ' ').trim();
  return out;
})()
