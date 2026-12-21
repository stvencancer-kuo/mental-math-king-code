(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '131': ['caiwenji:dream'], '132': ['season1:libai'] },
    titles: {}, coin: { '131': 300, '132': 300 },
    sel: { '131': { 9: 'caiwenji:dream' }, '132': { 6: 'season1:libai' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '131'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '132'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[9].click();
  document.querySelectorAll('#roster2 .rchar')[6].click();
  await wait(800);
  return JSON.stringify({ ok: 1 });
})()