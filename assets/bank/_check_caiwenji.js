(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(600);
  const SK = window.__SEASON.skins;
  const idx = SK.findIndex(k => k.id === 'caiwenji:dream');
  const sk = SK[idx];
  const ok = typeof sk.img === 'string' && sk.img.indexOf('data:image/webp;base64,') === 0;
  window.__SHOP.render();
  await sleep(300);
  const card = document.querySelector('#reelStage [data-skin="caiwenji:dream"]');
  const det = card && card.querySelector('.rcDetail');
  if (det) det.click();
  await sleep(900);
  const art = document.getElementById('skArt');
  document.querySelectorAll('.overlay').forEach(n => { if (!n.classList.contains('hidden')) n.setAttribute('data-vis', '1'); });
  return JSON.stringify({
    idx: idx, total: SK.length, name: sk.name, imgB64Len: ok ? sk.img.length : 0,
    detClicked: !!det, artLoadedW: art ? art.naturalWidth : 0,
    meta: document.getElementById('skMeta1').textContent,
    rar: document.getElementById('skRar').textContent,
    desc: document.getElementById('skDesc').textContent.slice(0, 26),
    showHidden: document.getElementById('skinShow').classList.contains('hidden'),
    visibleOverlays: Array.from(document.querySelectorAll('.overlay')).filter(n => !n.classList.contains('hidden')).map(n => n.id).join(',')
  });
})()
