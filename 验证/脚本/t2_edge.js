(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = {};
  const ci = p => G.opts[p].findIndex(o => o.key === G.q.answerKey);
  const wi = p => G.opts[p].findIndex(o => o.key !== G.q.answerKey);
  const wait = async (pred, ms) => { const t0 = performance.now(); while (performance.now() - t0 < (ms || 4000)) { if (pred()) return true; await sleep(30); } return false; };
  const reset = () => { ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k)); };
  const S = () => JSON.parse(localStorage.getItem('wzks_students_v2') || '{}');
  const M = () => JSON.parse(localStorage.getItem('wzks_matches_v1') || '[]');
  async function newMatch() {
    document.querySelector('#sid1').value = '31';
    document.querySelector('#sid2').value = '32';
    document.querySelector('#sid1').dispatchEvent(new Event('input'));
    document.querySelector('#sid2').dispatchEvent(new Event('input'));
    if (G.state !== 'menu') { document.querySelector('#againBtn').click(); await sleep(300); }
    document.querySelector('#startBtn').click();
    await wait(() => G.state === 'playing' && G.qIndex >= 1, 3000);
    await sleep(150);
  }

  /* ---- 1. 双方都答错：各 -8，不重复扣 ---- */
  reset();
  await newMatch();
  G.hp = [120, 120]; D.hp();
  D.ans(0, wi(0));
  D.ans(1, wi(1));
  await sleep(120);
  out.bothWrong_immediate = { hp: G.hp.slice(), w: [G.stat[0].w, G.stat[1].w] };
  await sleep(600);
  out.bothWrong_after = { hp: G.hp.slice(), state: G.state };
  await wait(() => G.qIndex >= 2, 3000);
  out.bothWrong_nextQ = { hp: G.hp.slice(), qi: G.qIndex, w: [G.stat[0].w, G.stat[1].w] };

  /* ---- 2. 超时：只罚没作答方；已答错方不再扣 ---- */
  G.hp = [120, 120]; D.hp();
  D.ans(0, wi(0));              // 蓝方答错 -8
  await sleep(250);
  G.deadline = performance.now() + 120;   // 逼出超时
  await sleep(900);
  out.timeout = { hp: G.hp.slice(), w: [G.stat[0].w, G.stat[1].w], state: G.state };

  /* ---- 3. 背水减伤：hp2=30 时蓝方命中应以 0.6 计 ---- */
  await wait(() => G.qIndex >= 3, 3000);
  G.hp = [120, 30]; D.hp();
  D.ans(0, ci(0));
  await wait(() => G.hp[1] < 30, 3000);
  out.lastStand = { hp2: G.hp[1], taken: 30 - G.hp[1] };

  /* ---- 4. 背水吃必杀：封顶 18 ---- */
  await wait(() => G.state === 'playing' || G.state === 'over', 3000);
  // wait for next question
  await wait(() => G.qIndex >= 4 && G.state === 'playing', 4000);
  G.hp = [120, 36]; G.combo = [3, 0]; G.ult = [true, false]; D.refresh(); D.hp();
  const hp2before = G.hp[1];
  D.ans(0, ci(0));
  await wait(() => G.hp[1] !== hp2before || G.state === 'over', 4000);
  out.lsUltCap = { taken: hp2before - G.hp[1], hp2: G.hp[1], state: G.state };

  /* ---- 5. 双杀：双方同时归零，只结算一次 ---- */
  reset();
  await newMatch();
  G.hp = [8, 8]; D.hp();
  D.ans(0, wi(0));
  D.ans(1, wi(1));
  await sleep(1500);
  out.doubleKO = {
    state: G.state, overTitle: document.querySelector('#overTitle').textContent,
    matches: M().length,
    stu: Object.keys(S()).map(k => [k, S()[k].games, S()[k].wins]),
    seasonAdds: (JSON.parse(localStorage.getItem('wzks_season_v1') || '{"cur":null}').cur || {}).stu
  };
  return out;
})()
