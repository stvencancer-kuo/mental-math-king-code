(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '71': [], '72': ['wukong:tianming'] },
    titles: {}, coin: { '71': 0, '72': 300 },
    sel: { '72': { 8: 'wukong:tianming' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '71'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '72'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[8].click();   // 悟空 原皮
  document.querySelectorAll('#roster2 .rchar')[8].click();   // 悟空 黑悟空
  await wait(900);
  return JSON.stringify({ 左: document.getElementById('pickBig1').className,
    右: document.getElementById('pickBig2').className }, null, 1);
})()