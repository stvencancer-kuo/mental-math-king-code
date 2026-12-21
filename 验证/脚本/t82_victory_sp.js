(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({ skins: { '1': ['wukong:tianming'] }, titles: {}, coin: { '1': { b: 5000 }, '2': { b: 5000 } }, sel: { '1': { 8:'wukong:tianming' } } }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value='1'; s1.dispatchEvent(new Event('input',{bubbles:true}));
  s2.value='2'; s2.dispatchEvent(new Event('input',{bubbles:true}));
  await wait(300);
  const G = window.__GAME;
  G.pick = [8, 0];
  G.hp = [120, 0];
  G.state = 'battle';
  let err = null;
  try { window.__END(); } catch(e) { err = e && e.message || String(e); }
  await wait(1600);
  const pim = document.getElementById('p5img');
  const over = document.getElementById('over');
  return JSON.stringify({ err, cls: pim.className, srcHead: (pim.src||'').slice(0,30), srcLen: (pim.src||'').length, natW: pim.naturalWidth, natH: pim.naturalHeight, overCls: over.className, nw: pim.naturalWidth, nh: pim.naturalHeight }, null, 1);
})()

