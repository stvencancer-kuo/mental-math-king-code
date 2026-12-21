(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1500);
  const out = {};
  out.rulebook = [...document.querySelectorAll('#ruleBook table tr')].slice(0, 7).map(tr => tr.innerText.replace(/\s+/g, ' '));
  out.oldNameInHTML = document.documentElement.outerHTML.indexOf('青莲醉客') >= 0;
  localStorage.setItem('wzks_skins_v1', JSON.stringify({ skins: {}, titles: {}, coin: { '1': 5000, '2': 5000 }, sel: {} }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '1'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '2'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(300);
  document.getElementById('shopBtn1').click();
  await wait(900);
  const items = [...document.querySelectorAll('#reelStrip .stItem')];
  out.shopCardCount = items.length;
  let foundText = null, foundCls = null;
  for (let i = 0; i < items.length; i++) {
    const it = document.querySelector('#reelStrip .stItem[data-i="' + i + '"]');
    if (!it) continue;
    it.click(); await wait(200);
    const c = document.querySelector('.reelCard.on');
    if (c && c.innerText.includes('青莲醉月')) { foundText = c.innerText.replace(/\s+/g, ' ').slice(0, 300); foundCls = c.className; break; }
  }
  out.shopCard = foundText;
  out.shopCardCls = foundCls;
  const det = document.querySelector('.reelCard.on .rcDetail');
  if (det) { det.click(); await wait(900); }
  out.skinShowOpen = !document.getElementById('skinShow').classList.contains('hidden');
  const art = document.getElementById('skArt');
  out.detail = {
    rar: document.getElementById('skRar').textContent,
    name: document.getElementById('skName').textContent,
    meta: document.getElementById('skMeta1').innerText,
    desc: document.getElementById('skDesc').textContent.slice(0, 60),
    list: document.getElementById('skList').innerText.replace(/\s+/g, ' | '),
    price: document.getElementById('skPrice').innerText,
    frameCls: document.getElementById('skFrame').className,
    artWH: art ? [art.naturalWidth, art.naturalHeight] : null,
    others: document.getElementById('skOthers').innerText.replace(/\s+/g, ' ')
  };
  return JSON.stringify(out, null, 1);
})()