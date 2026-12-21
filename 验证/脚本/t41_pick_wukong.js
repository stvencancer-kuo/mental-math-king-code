(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  // 给 31 号授权黑悟空并穿上，看选人界面展示框与对局立绘
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '31': ['wukong:tianming'], '32': [] },
    titles: {}, coin: { '31': 300, '32': 300 },
    sel: { '31': { 8: 'wukong:tianming' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  const c1 = document.querySelectorAll('#roster1 .rchar'), c2 = document.querySelectorAll('#roster2 .rchar');
  c1[8].click();                 // 孙悟空
  c2[3].click();
  await wait(800);
  const b1 = document.getElementById('pickBig1');
  return JSON.stringify({
    展示框class: b1.className,
    皮肤: document.getElementById('bigSkin1').textContent,
    姓名: document.getElementById('sidName1').textContent
  }, null, 1);
})()