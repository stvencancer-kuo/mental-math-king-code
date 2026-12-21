(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const out = {};
  await wait(1000);
  // 1) 灌皮肤选择记录（skLoad 每次都读 localStorage，写完即生效）
  const payload = {
    skins: { '901': ['libai:neon', 'dayi:cyber'], '902': ['diaochan:ice', 'caiwenji:dream'] },
    titles: {},
    sel: { '901': { 0: 'libai:neon' }, '902': { 0: 'diaochan:ice' } },
    coin: { '901': 120, '902': 120 }
  };
  localStorage.setItem('wzks_skins_v1', JSON.stringify(payload));

  // 2) 填学号 + 直接落 G.sid（双保险）
  const sid1 = document.getElementById('sid1'), sid2 = document.getElementById('sid2');
  sid1.value = '901'; sid2.value = '902';
  sid1.dispatchEvent(new Event('input', { bubbles: true }));
  sid2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(150);
  const G = window.__GAME;
  if (G) { G.sid[0] = '901'; G.sid[1] = '902'; }

  // 3) 点两侧英雄，触发重绘
  const c1 = document.querySelectorAll('#roster1 .rchar'), c2 = document.querySelectorAll('#roster2 .rchar');
  if (c1[6]) c1[6].click();
  if (c2[1]) c2[1].click();
  await wait(700);

  const b1 = document.getElementById('pickBig1'), b2 = document.getElementById('pickBig2');
  out.左框 = { cls: b1.className, bg: (b1.style.backgroundImage || '').slice(0, 30), 尺寸: Math.round(b1.getBoundingClientRect().width) + 'x' + Math.round(b1.getBoundingClientRect().height) };
  out.右框 = { cls: b2.className, bg: (b2.style.backgroundImage || '').slice(0, 30) };
  out.卡面 = [...c1].slice(0, 2).map(c => Math.round(c.getBoundingClientRect().width) + 'x' + Math.round(c.getBoundingClientRect().height));
  out.列宽 = Math.round(document.querySelector('.p1col').getBoundingClientRect().width);
  out.行尾 = Math.round(document.getElementById('startBtn').getBoundingClientRect().bottom);
  out.左皮肤名 = (document.getElementById('bigSkin1') || {}).textContent;
  out.学号名 = (document.getElementById('sidName1') || {}).textContent;
  return JSON.stringify(out, null, 1);
})()