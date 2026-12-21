(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = {};
  const S = () => JSON.parse(localStorage.getItem('wzks_season_v1') || '{"cur":null}');
  const STU = () => JSON.parse(localStorage.getItem('wzks_students_v2') || '{}');
  const setSid = (a, b) => {
    document.querySelector('#sid1').value = a;
    document.querySelector('#sid2').value = b;
    document.querySelector('#sid1').dispatchEvent(new Event('input'));
    document.querySelector('#sid2').dispatchEvent(new Event('input'));
  };
  const clearAll = () => ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k));

  /* ---------- A. 两侧填同一个学号：不该开局 ---------- */
  clearAll();
  if (G.state !== 'menu') { document.querySelector('#againBtn').click(); await sleep(400); }
  setSid('31', '31');
  document.querySelector('#startBtn').click();
  await sleep(300);
  out.dupSid = { state: G.state, toast: document.querySelector('#toast').textContent, seasonHasData: !!(S().cur) };

  /* ---------- B. 单边局 = 练习局：记台账、不计赛季分 ---------- */
  setSid('31', '');
  document.querySelector('#startBtn').click();
  await sleep(1500);
  out.practiceStart = { state: G.state, q: !!G.q };
  // 答对一题，然后直接结束这一局
  const k = G.opts[0].findIndex(o => o.key === G.q.answerKey);
  if (k >= 0) D.ans(0, k);
  await sleep(900);
  G.hp = [120, 0]; D.hp();
  window.__END();
  await sleep(600);
  const ses = S();
  out.practice = {
    seasonStu: ses.cur ? ses.cur.stu : null,
    ledgerGames: STU()['31'] ? STU()['31'].games : null,
    seasonLine: document.querySelector('#seasonLine').textContent.replace(/\s+/g, ' ').trim(),
    subNote: document.querySelector('#overSub').textContent.replace(/\s+/g, ' ').trim(),
    coins: (JSON.parse(localStorage.getItem('wzks_skins_v1') || '{"coin":{}}').coin || {})['31'] || null
  };

  /* ---------- C. 正常双人局：该记分 ---------- */
  document.querySelector('#againBtn').click();
  await sleep(500);
  setSid('31', '32');
  document.querySelector('#startBtn').click();
  await sleep(1500);
  const k2 = G.opts[0].findIndex(o => o.key === G.q.answerKey);
  if (k2 >= 0) D.ans(0, k2);
  await sleep(900);
  G.hp = [120, 0]; D.hp();
  window.__END();
  await sleep(600);
  const ses2 = S();
  out.normal = {
    p31: ses2.cur && ses2.cur.stu['31'] ? ses2.cur.stu['31'].p : null,
    p32: ses2.cur && ses2.cur.stu['32'] ? ses2.cur.stu['32'].p : null,
    coin31: (JSON.parse(localStorage.getItem('wzks_skins_v1') || '{"coin":{}}').coin || {})['31'] || null
  };

  /* ---------- D. 存储写不进去：必须弹横幅 ----------
     浏览器配额很难精准卡到"差几百字节"，所以直接把 setItem 换成抛异常的桩，
     走的就是 lsSet → storeFail 这条真实路径。 */
  document.querySelector('#againBtn').click();
  await sleep(400);
  G.sid = ['31', '32'];
  const realSet = localStorage.setItem.bind(localStorage);
  let threw = false;
  localStorage.setItem = function(){ threw = true; throw new DOMException('quota', 'QuotaExceededError'); };
  const commitRet = D.commit(0, true);
  localStorage.setItem = realSet;
  await sleep(200);
  const bars = Array.from(document.querySelectorAll('body > div'))
    .filter(d => d.textContent.includes('本机存储已满'));
  out.quota = {
    threw: threw,
    commitRet: commitRet,
    bannerShown: bars.length > 0,
    bannerText: bars.length ? bars[0].textContent.replace(/\s+/g, ' ').slice(0, 50) : '',
    bannerRect: bars.length ? (function(){ var r = bars[0].getBoundingClientRect(); return [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; })() : null
  };
  return out;
})()
