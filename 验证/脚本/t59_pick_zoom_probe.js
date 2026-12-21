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
  document.querySelectorAll('#roster1 .rchar')[11].click();
  document.querySelectorAll('#roster2 .rchar')[10].click();
  await wait(900);
  const b1 = document.getElementById('pickBig1'), b2 = document.getElementById('pickBig2');
  const i1 = b1.querySelector('img'), i2 = b2.querySelector('img');
  return JSON.stringify({
    大乔_pz: b1.style.getPropertyValue('--pz'), 大乔_po: b1.style.getPropertyValue('--po'),
    大乔_transform: getComputedStyle(i1).transform, 大乔_origin: getComputedStyle(i1).transformOrigin,
    瑶_pz: b2.style.getPropertyValue('--pz'), 瑶_po: b2.style.getPropertyValue('--po'),
    瑶_transform: getComputedStyle(i2).transform
  }, null, 1);
})()