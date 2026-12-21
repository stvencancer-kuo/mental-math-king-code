(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '121': ['dayi:ember'], '122': ['diaochan:ice'] },
    titles: {}, coin: { '121': 300, '122': 300 },
    sel: { '121': { 0: 'dayi:ember' }, '122': { 1: 'diaochan:ice' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '121'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '122'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[0].click();
  document.querySelectorAll('#roster2 .rchar')[1].click();
  await wait(800);
  return JSON.stringify({ ok: 1 });
})()