(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  // 模拟老存档：吕布穿着已删除的赤日神驹
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '31': ['lvbu:chitu', 'zhugeliang:qinglong'], '32': [] },
    titles: {}, coin: { '31': 500, '32': 500 },
    sel: { '31': { 4: 'lvbu:chitu', 2: 'zhugeliang:qinglong' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  document.querySelectorAll('#roster1 .rchar')[4].click();   // 吕布
  await wait(500);
  const b1 = document.getElementById('pickBig1');
  const img1 = b1.querySelector('img');
  // 再看皮肤发放下拉里还有没有已删的两款
  const sel = document.getElementById('sovSkin');
  const opts = sel ? [...sel.options].map(o => o.textContent) : [];
  return JSON.stringify({
    展示框: b1.className,
    皮肤标签: document.getElementById('bigSkin1').textContent,
    用的是默认立绘: img1 ? img1.src.slice(0, 26) : '(none)',
    发放下拉含赤日神驹: opts.some(t => t.includes('赤日神驹')),
    发放下拉含青冥卧龙: opts.some(t => t.includes('青冥卧龙')),
    发放下拉条数: opts.length
  }, null, 1);
})()