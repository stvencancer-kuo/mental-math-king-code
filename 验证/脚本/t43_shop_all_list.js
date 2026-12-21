(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.getElementById('shopBtn1').click();
  await wait(700);
  const names = [...document.querySelectorAll('#reelStrip .stItem')].map(e => e.dataset.i);
  // 逐款读名字与稀有度（点一遍）
  const list = [];
  const total = document.querySelector('#reelStrip .stItem');
  const n = document.querySelectorAll('#reelStrip .stItem').length;
  for (let i = 0; i < n; i++) {
    const th = document.querySelector('#reelStrip .stItem[data-i="' + i + '"]');
    if (!th) continue;
    th.click();
    await wait(90);
    const c = document.querySelector('.reelCard.on');
    list.push({
      i,
      名: c.querySelector('.rcName').textContent,
      稀有度: c.querySelector('.rcRar') ? c.querySelector('.rcRar').textContent : '',
      价: c.querySelector('.rcPrice').textContent
    });
  }
  return JSON.stringify({ 总数: n, 列表: list }, null, 1);
})()