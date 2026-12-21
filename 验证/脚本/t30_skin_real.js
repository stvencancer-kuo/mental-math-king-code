(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  // 真实链路：用班里存在的学号 31 / 32，并给他们授权两套皮肤
  localStorage.setItem('wzks_skins_v1', JSON.stringify({
    skins: { '31': ['libai:neon', 'dayi:cyber'], '32': ['diaochan:ice'] },
    titles: {}, coin: { '31': 120, '32': 120 },
    sel: { '31': { 6: 'libai:neon' }, '32': { 1: 'diaochan:ice' } }
  }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value = '31'; s1.dispatchEvent(new Event('input', { bubbles: true }));
  s2.value = '32'; s2.dispatchEvent(new Event('input', { bubbles: true }));
  await wait(250);
  const c1 = document.querySelectorAll('#roster1 .rchar'), c2 = document.querySelectorAll('#roster2 .rchar');
  c1[6].click(); c2[1].click();
  await wait(700);
  const b1 = document.getElementById('pickBig1'), b2 = document.getElementById('pickBig2');
  const bgv = el => getComputedStyle(el, '::before').backgroundImage.slice(0, 26);
  return JSON.stringify({
    左: { cls: b1.className, 变量: (b1.style.getPropertyValue('--cardBg') || '').slice(0, 24), 伪元素背景: bgv(b1), 皮肤: document.getElementById('bigSkin1').textContent, 姓名: document.getElementById('sidName1').textContent },
    右: { cls: b2.className, 变量: (b2.style.getPropertyValue('--cardBg') || '').slice(0, 24), 伪元素背景: bgv(b2), 皮肤: document.getElementById('bigSkin2').textContent, 姓名: document.getElementById('sidName2').textContent }
  }, null, 1);
})()