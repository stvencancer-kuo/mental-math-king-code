(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(500);
  const out = {};
  out.ver = (document.querySelector('#ver') || {}).textContent || '';
  out.capAfterReload = __SEASON.cfg.dailyCap;
  out.storeCap = (JSON.parse(localStorage.getItem('wzks_season_v1') || '{}') || {}).cap;
  out.seasonCur = (__SEASON.load().cur || {}).name || null;
  // 切回默认 3 局，避免污染后续人工查看
  return JSON.stringify(out, null, 1);
})()