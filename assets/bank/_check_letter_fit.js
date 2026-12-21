(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG, G = D.g();
  const panel = document.getElementById('tdPanel');
  panel.querySelectorAll('input[type="checkbox"]').forEach(b => { b.checked = (b.value === 'letter'); });
  D.rb();
  document.getElementById('startBtn').click();
  await sleep(1500);

  const opt = document.querySelector('#panel1 .opt');
  const cs = getComputedStyle(opt);
  const cv = document.createElement('canvas').getContext('2d');
  cv.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const boxW = opt.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);

  let widest = { txt: '', w: 0 };
  const seen = new Set();
  for (let i = 0; i < 6000; i++) {
    const q = D.make();
    if (q.sub !== '用字母表示') continue;
    [q.answerKey, ...q.opts.map(o => o.html)].forEach(t => {
      if (seen.has(t)) return;
      seen.add(t);
      const w = cv.measureText(t).width;
      if (w > widest.w) widest = { txt: t, w: Math.round(w) };
    });
  }
  const qm = document.getElementById('qmain1');
  return JSON.stringify({
    boxW: Math.round(boxW), widest,
    over: widest.w > boxW,
    qW: qm.clientWidth, qScroll: qm.scrollWidth,
    qFont: getComputedStyle(qm).fontSize
  });
})()
