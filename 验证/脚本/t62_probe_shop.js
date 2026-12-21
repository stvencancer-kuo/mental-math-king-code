(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1500);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({ skins: {}, titles: {}, coin: { '1': 5000, '2': 5000 }, sel: {} }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '1'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '2'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(300);
  document.getElementById('shopBtn1').click();
  await wait(900);
  const items = [...document.querySelectorAll('#reelStrip .stItem')];
  const seen = [];
  for (let i = 0; i < items.length; i++) {
    items[i].click(); await wait(200);
    const c = document.querySelector('.reelCard.on');
    const n = c ? (c.querySelector('.rcName') || {}).textContent || '' : '(no on)';
    seen.push(i + ':' + n + '|' + (items[i].getAttribute('data-i') || '') + '|' + items[i].className);
  }
  return JSON.stringify({ n: items.length, seen, stripHTML: document.getElementById('reelStrip').innerHTML.slice(0, 400) }, null, 1);
})()