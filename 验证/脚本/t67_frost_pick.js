(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '111': ['libai:frost'], '112': ['libai:neon'] },
    titles: {}, coin: { '111': 300, '112': 300 },
    sel: { '111': { 6: 'libai:frost' }, '112': { 6: 'libai:neon' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '111'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '112'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[6].click();
  document.querySelectorAll('#roster2 .rchar')[6].click();
  await wait(900);
  return JSON.stringify({ ok: 1, bg1: document.getElementById('bg1') ? document.getElementById('bg1').className : null });
})()