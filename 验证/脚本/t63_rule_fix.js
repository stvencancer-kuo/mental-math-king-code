(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(800);
  const out = {};
  out.ver = (document.querySelector('#ver') || {}).textContent || '';

  // ---- 规则说明取样 ----
  document.getElementById('ruleBtn').click();
  await wait(400);
  const book = document.querySelector('.rbBook');
  out.quick = document.querySelector('.rbQuick').innerText.replace(/\s+/g, ' ').trim();
  const panes = {};
  for (const k of ['score', 'rank', 'coin', 'award']) {
    document.querySelector(`.rbTabs [data-rb="${k}"]`).click();
    await wait(150);
    panes[k] = { h: book.clientHeight, sh: book.scrollHeight, text: book.innerText.replace(/\s+/g, ' ').trim() };
  }
  out.rankText = panes.rank.text;
  out.scoreText = panes.score.text.slice(0, 500);
  out.awardText = panes.award.text;
  out.book = { score: [panes.score.h, panes.score.sh], rank: [panes.rank.h, panes.rank.sh], coin: [panes.coin.h, panes.coin.sh], award: [panes.award.h, panes.award.sh] };
  document.getElementById('rbClose').click();
  await wait(200);

  // ---- 每日上限：点按钮 -> 写档 ----
  out.capInit = __SEASON.cfg.dailyCap;
  const capBtn = document.getElementById('ssnCap');
  capBtn.click(); await wait(100);
  out.capAfter1 = __SEASON.cfg.dailyCap;
  out.storeAfter1 = (JSON.parse(localStorage.getItem('wzks_season_v1') || '{}') || {}).cap;
  capBtn.click(); await wait(100);
  out.capAfter2 = __SEASON.cfg.dailyCap;
  out.storeAfter2 = (JSON.parse(localStorage.getItem('wzks_season_v1') || '{}') || {}).cap;
  // 开一个新赛季，看 cap 是否保留
  const S = __SEASON.start('核对测试赛季');
  out.started = S ? S.name : null;
  out.capAfterStart = __SEASON.load().cap;
  out.cfgAfterStart = __SEASON.cfg.dailyCap;

  // ---- 死配置清理 & 币同额 ----
  out.shopCoinCfg = typeof __SHOP.cfg.coin;
  out.gain31 = __SHOP.gainOf({ correct: 16, result: 10, fullHp: 5, streak: 0 });
  out.gain13 = __SHOP.gainOf({ correct: 10, result: 3, fullHp: 0, streak: 0 });

  // ---- 赛季奖励称号 ----
  const fakeS = { name: '第 9 赛季', stu: {
    '1': { p: 300, g: 8, w: 6, c: 40, streak: 2, days: {}, rank: 3, last: 1 },
    '2': { p: 200, g: 8, w: 4, c: 30, streak: 0, days: {}, rank: 2, last: 1 },
    '3': { p: 100, g: 8, w: 2, c: 20, streak: 0, days: {}, rank: 1, last: 1 }
  } };
  const aw = __SEASON.awards(fakeS);
  out.awards = aw.map(a => ({ key: a.key, award: a.award, skin: a.skin, title: a.title, pick: a.pick }));

  return JSON.stringify(out, null, 1);
})()