(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.getElementById('shopBtn1').click();
  await wait(600);
  const t = document.querySelector('#reelStrip .stItem[data-i="0"]');   // 紫焰九尾
  if (t) t.click();
  await wait(800);
  const card = document.querySelector('.reelCard.on');
  return JSON.stringify({
    缩略条命中: !!t,
    卡名: card && card.querySelector('.rcName') && card.querySelector('.rcName').textContent,
    稀有度: card && card.querySelector('.rcRar') && card.querySelector('.rcRar').textContent,
    价格: card && card.querySelector('.rcPrice') && card.querySelector('.rcPrice').textContent,
    按钮: card && card.querySelector('.rcBtn') && card.querySelector('.rcBtn').textContent,
    卡class: card && card.className
  }, null, 1);
})()