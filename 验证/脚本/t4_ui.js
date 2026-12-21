(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, D = __DBG, out = {};
  const px = (el, p) => el ? getComputedStyle(el)[p] : null;
  const r = el => { if (!el) return null; const b = el.getBoundingClientRect(); return [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; };

  out.viewport = [innerWidth, innerHeight];
  out.stageScale = getComputedStyle(document.querySelector('#stage')).transform;

  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1800);

  out.qmain1 = { fs: px(document.querySelector('#qmain1'), 'fontSize'), rect: r(document.querySelector('#qmain1')) };
  out.qsub1 = { fs: px(document.querySelector('#qsub1'), 'fontSize'), text: document.querySelector('#qsub1').textContent };
  out.opt = { fs: px(document.querySelector('.opt'), 'fontSize'), rect: r(document.querySelector('.opt')) };
  out.roundLabel = { fs: px(document.querySelector('#roundLabel'), 'fontSize') };
  out.timerbar = { h: px(document.querySelector('.timerbar'), 'height') };
  out.hpbar_hasText = document.querySelector('#hp1').parentNode.innerText.trim();
  out.menuBtn = { fs: px(document.querySelector('#menuBtn'), 'fontSize'), rect: r(document.querySelector('#menuBtn')) };
  out.sidInput = { fs: px(document.querySelector('#sid1'), 'fontSize') };

  // 两侧选项顺序是否独立
  let same = 0, n = 0; const deltas = [];
  for (let i = 0; i < 40; i++) {
    const a = G.opts[0].map(o => o.key).join('|'), b = G.opts[1].map(o => o.key).join('|');
    if (a === b) same++;
    n++;
    // 下一题
    D.next();
    await sleep(60);
  }
  out.optsOrder = { n: n, same: same, pct: Math.round(same / n * 100) };

  // 字号在 1366x768 / 1024x768 下的等效像素
  out.note = '等效像素 = 设计值 × stageScale，由外部换算';
  return out;
})()
