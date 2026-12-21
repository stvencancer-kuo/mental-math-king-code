(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '91': ['wukong:tianming'], '92': ['dayi:cyber'] },
    titles: {}, coin: { '91': 300, '92': 300 },
    sel: { '91': { 8: 'wukong:tianming' }, '92': { 0: 'dayi:cyber' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '91'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '92'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[8].click();   // 悟空
  document.querySelectorAll('#roster2 .rchar')[0].click();   // 妲己
  await wait(900);
  return JSON.stringify({ 左: document.getElementById('pickBig1').className,
    右: document.getElementById('pickBig2').className }, null, 1);
})()