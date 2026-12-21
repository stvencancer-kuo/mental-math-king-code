(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '141': ['wukong:mecha'], '142': ['houyi:mecha'] },
    titles: {}, coin: { '141': 300, '142': 300 },
    sel: { '141': { 8: 'wukong:mecha' }, '142': { 12: 'houyi:mecha' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '141'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '142'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[8].click();
  document.querySelectorAll('#roster2 .rchar')[12].click();
  await wait(800);
  return JSON.stringify({ ok: 1 });
})()