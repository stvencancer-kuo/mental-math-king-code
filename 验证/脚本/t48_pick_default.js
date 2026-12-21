(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '51': [], '52': [] }, titles: {}, coin: { '51': 0, '52': 0 }, sel: {}
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '51'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '52'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[0].click();   // 妲己 默认
  document.querySelectorAll('#roster2 .rchar')[5].click();   // 花木兰 默认
  await wait(900);
  return JSON.stringify({ 左: document.getElementById('pickBig1').className,
    右: document.getElementById('pickBig2').className }, null, 1);
})()