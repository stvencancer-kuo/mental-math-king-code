(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '31': ['wukong:tianming'], '32': [] },
    titles: {}, coin: { '31': 300, '32': 300 },
    sel: { '31': { 8: 'wukong:tianming' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[8].click();
  document.querySelectorAll('#roster2 .rchar')[3].click();
  await wait(500);
  const start = document.getElementById('startBtn') || [...document.querySelectorAll('button')].find(b => b.textContent.includes('开始对战'));
  start.click();
  await wait(2500);
  const imgs = [...document.querySelectorAll('.fighter img, .fbox img')].map(i => i.src.slice(0, 26));
  return JSON.stringify({ 页面: document.querySelector('.qcard') ? '对局中' : '未进入', 立绘: imgs }, null, 1);
})()