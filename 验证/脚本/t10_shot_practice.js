(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME;
  ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k));
  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1600);
  const k = G.opts[0].findIndex(o => o.key === G.q.answerKey);
  if (k >= 0) __DBG.ans(0, k);
  await sleep(900);
  G.hp = [120, 0]; __DBG.hp();
  window.__END();
  await sleep(3200);
  return { over: document.querySelector('#overTitle').textContent, line: document.querySelector('#seasonLine').textContent.replace(/\s+/g, ' ').trim() };
})()

