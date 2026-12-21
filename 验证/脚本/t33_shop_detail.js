(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.getElementById('shopBtn1').click();
  await wait(500);
  const thumb = document.querySelector('#reelStrip .stItem[data-i="14"]');
  if (thumb) thumb.click();
  await wait(600);
  const detail = document.querySelector('.reelCard.on .rcDetail');
  if (detail) detail.click();
  await wait(700);
  const art = document.querySelector('.skFrame .skArtWrap img, .skFrame img');
  const info = {
    详情打开: !document.getElementById('skinShow').classList.contains('hidden'),
    立绘: art && art.src.slice(0, 30),
    标题: document.querySelector('.skName, .skTitle') && document.querySelector('.skName, .skTitle').textContent
  };
  return JSON.stringify(info, null, 1);
})()