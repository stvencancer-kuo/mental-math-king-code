(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '31': ['caiwenji:dream'], '32': [] },
    titles: {}, coin: { '31': 300, '32': 300 },
    sel: { '31': { 9: 'caiwenji:dream' } }   // 蔡文姬
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[9].click();
  document.querySelectorAll('#roster2 .rchar')[3].click();
  await wait(800);
  const b1 = document.getElementById('pickBig1');
  const before = getComputedStyle(b1, '::before').filter;
  const f1 = document.getElementById('f1');
  const pickSrc = b1.querySelector('img').src.length;
  return JSON.stringify({
    背景滤镜: before,
    展示框class: b1.className,
    选人立绘长度: pickSrc
  }, null, 1);
})()