(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const b1 = document.getElementById('pickBig1'), b2 = document.getElementById('pickBig2');
  b1.classList.add('hasCard');
  b1.style.setProperty('--cardBg', 'url("assets/skin/libai_neon_card.webp")');
  document.getElementById('bigImg1').src = 'assets/skin/libai_neon.webp';
  document.getElementById('bigName1').textContent = '李白';
  document.getElementById('bigSkin1').textContent = '青莲醉客 · 史诗';
  b2.classList.add('hasCard');
  b2.style.setProperty('--cardBg', 'url("assets/skin/diaochan_ice_card.webp")');
  document.getElementById('bigImg2').src = 'assets/skin/diaochan_ice.webp';
  document.getElementById('bigName2').textContent = '貂蝉';
  document.getElementById('bigSkin2').textContent = '霜月飞凰 · 传说';
  await wait(600);
  return JSON.stringify({ cls: b1.className, 左: Math.round(b1.getBoundingClientRect().width) + 'x' + Math.round(b1.getBoundingClientRect().height) });
})()