(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '41': ['caiwenji:dream'], '42': ['wukong:tianming'] },
    titles: {}, coin: { '41': 300, '42': 300 },
    sel: { '41': { 9: 'caiwenji:dream' }, '42': { 8: 'wukong:tianming' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '41'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '42'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[9].click();   // 蔡文姬
  document.querySelectorAll('#roster2 .rchar')[8].click();   // 孙悟空
  await wait(900);
  const b1 = document.getElementById('pickBig1');
  const b2 = document.getElementById('pickBig2');
  const i1 = b1.querySelector('img');
  const r1 = i1.getBoundingClientRect(), rr = b1.getBoundingClientRect();
  return JSON.stringify({
    左框: b1.className, 右框: b2.className,
    图transform: getComputedStyle(i1).transform,
    框尺寸: [Math.round(rr.width), Math.round(rr.height)],
    图渲染尺寸: [Math.round(r1.width), Math.round(r1.height)]
  }, null, 1);
})()