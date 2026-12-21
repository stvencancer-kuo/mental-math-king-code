(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '151': ['lvbu:chitu', 'zhugeliang:qinglong'], '152': [] },
    titles: {}, coin: { '151': 300, '152': 0 },
    sel: { '151': { 4: 'lvbu:chitu', 2: 'zhugeliang:qinglong' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '151'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '152'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(900);   // 不再点击，直接看初始渲染
  const cards1 = document.querySelectorAll('#roster1 .rchar');
  return JSON.stringify({
    吕布class: cards1[4].className, 吕布rar: cards1[4].getAttribute('data-rar'),
    诸葛class: cards1[2].className, 诸葛rar: cards1[2].getAttribute('data-rar'),
    展示框: document.getElementById('pickBig1').className,
    皮肤名: document.getElementById('bigSkin1').textContent
  }, null, 1);
})()