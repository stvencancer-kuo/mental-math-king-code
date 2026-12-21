(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({ skins: {}, titles: {}, coin: { '1': 5000, '2': 5000 }, sel: {} }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '1'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '2'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.getElementById('shopBtn1').click();
  await wait(900);
  const items = [...document.querySelectorAll('#reelStrip .stItem')];
  let found = null;
  for (let i = 0; i < items.length; i++) {
    const it = document.querySelector('#reelStrip .stItem[data-i="' + i + '"]');
    if (!it) continue;
    it.click(); await wait(220);
    const c = document.querySelector('.reelCard.on');
    if (c && c.innerText.includes('墨霜剑歌')) { found = c.innerText.replace(/\s+/g, ' ').slice(0, 160); break; }
  }
  await wait(500);
  return JSON.stringify({ found }, null, 1);
})()