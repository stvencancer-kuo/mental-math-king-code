(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  const jobs = [
    // [左英雄idx, 左皮肤, 右英雄idx, 右皮肤]
    [6, 'libai:neon', 6, 'libai:frost'],
    [0, 'dayi:ember', 1, 'diaochan:ice'],
  ];
  const [j] = jobs;
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '111': [j[1]], '112': [j[3]] },
    titles: {}, coin: { '111': 300, '112': 300 },
    sel: { '111': { [j[0]]: j[1] }, '112': { [j[2]]: j[3] } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '111'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '112'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[j[0]].click();
  document.querySelectorAll('#roster2 .rchar')[j[2]].click();
  await wait(800);
  return JSON.stringify({ ok: 1 });
})()