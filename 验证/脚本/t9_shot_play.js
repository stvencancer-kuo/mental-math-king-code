(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME;
  ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k));
  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1800);
  return { stem: G.q.stem, opts: G.opts[0].map(o => o.html), qi: G.qIndex };
})()
