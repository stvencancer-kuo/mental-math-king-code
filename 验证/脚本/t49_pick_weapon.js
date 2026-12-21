(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '61': ['libai:neon'], '62': ['hanxin:white'] },
    titles: {}, coin: { '61': 300, '62': 300 },
    sel: { '61': { 6: 'libai:neon' }, '62': { 7: 'hanxin:white' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '61'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '62'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[6].click();   // 李白
  document.querySelectorAll('#roster2 .rchar')[7].click();   // 韩信
  await wait(900);
  return JSON.stringify({ ok: 1 }, null, 1);
})()