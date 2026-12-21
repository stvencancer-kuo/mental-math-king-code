(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '81': ['daqiao:canghai'], '82': ['yao:dunhuang'] },
    titles: {}, coin: { '81': 300, '82': 300 },
    sel: { '81': { 11: 'daqiao:canghai' }, '82': { 10: 'yao:dunhuang' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '81'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '82'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[11].click();   // 大乔
  document.querySelectorAll('#roster2 .rchar')[10].click();   // 瑶
  await wait(900);
  return JSON.stringify({ 左: document.getElementById('pickBig1').className,
    右: document.getElementById('pickBig2').className }, null, 1);
})()