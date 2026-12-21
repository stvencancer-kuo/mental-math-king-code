(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  const shop1 = document.getElementById('shopBtn1');
  shop1.click();
  await wait(500);
  // 跳到黑悟空（SKINS 索引 14）
  const thumb = document.querySelector('#reelStrip .stItem[data-i="14"]');
  if (thumb) thumb.click();
  await wait(700);
  const card = document.querySelector('.reelCard.on');
  const info = {
    商店打开: !document.getElementById('skinShop').classList.contains('hidden'),
    卡片名: card && card.querySelector('.rcName') && card.querySelector('.rcName').textContent,
    英雄: card && card.querySelector('.rcHero') && card.querySelector('.rcHero').textContent,
    稀有度: card && card.querySelector('.rcRar') && card.querySelector('.rcRar').textContent,
    价格: card && card.querySelector('.rcPrice') && card.querySelector('.rcPrice').textContent,
    按钮: card && card.querySelector('.rcBtn') && card.querySelector('.rcBtn').textContent,
    卡面图: card && card.querySelector('.rcArt img') && card.querySelector('.rcArt img').src.slice(0, 30),
    缩略图: thumb && thumb.querySelector('img') && thumb.querySelector('img').src.slice(0, 30)
  };
  return JSON.stringify(info, null, 1);
})()