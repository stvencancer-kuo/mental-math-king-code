(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '101': ['lvbu:chitu', 'zhugeliang:qinglong'], '102': [] },
    titles: {}, coin: { '101': 300, '102': 0 },
    sel: { '101': { 4: 'lvbu:chitu', 2: 'zhugeliang:qinglong' } }   // 已删除的皮肤
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '101'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '102'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(300);
  const cards1 = document.querySelectorAll('#roster1 .rchar');
  cards1[0].click();   // 先点别人，触发重建
  await wait(300);
  cards1[4].click();   // 吕布
  await wait(600);
  const lv = document.querySelectorAll('#roster1 .rchar')[4];
  const zg = document.querySelectorAll('#roster1 .rchar')[2];
  return JSON.stringify({
    吕布class: lv.className, 吕布rar: lv.getAttribute('data-rar'),
    诸葛class: zg.className, 诸葛rar: zg.getAttribute('data-rar'),
    展示框: document.getElementById('pickBig1').className,
    框内文字: document.getElementById('bigSkin1').textContent
  }, null, 1);
})()