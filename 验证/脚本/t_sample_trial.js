(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = { steps: [] };
  try { __TRIAL.clear(); } catch(e){}
  ['wzks_students_v2','wzks_season_v1','wzks_skins_v1','wzks_matches_v1'].forEach(k=>localStorage.removeItem(k));

  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1300);

  let idx = G.opts[0].findIndex(o => o.key === G.q.answerKey);
  D.ans(0, idx);
  await sleep(1200);
  if (G.state === 'playing') {
    let wi = G.opts[1].findIndex(o => o.key !== G.q.answerKey);
    D.ans(1, wi);
    await sleep(1200);
  }

  out.trialCount = __TRIAL.count();
  out.trials = __TRIAL.read();
  out.mapSample = (function(){ var m=__SAMPLE.anonMap(); return {s31:m['31'], s32:m['32']}; })();
  out.files = __SAMPLE.files().map(f => ({name:f.name, len:f.data.length}));
  out.csvHead = __TRIAL.csv().split('\r\n').slice(0,2);
  return JSON.stringify(out, null, 2);
})()
