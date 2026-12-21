(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG;
  document.getElementById('startBtn').click();
  await sleep(1800);
  const rows = [];
  for (let i = 0; i < 21; i++) {
    const g = D.g(); if (!g.q) break;
    const qm = document.getElementById('qmain1');
    rows.push([g.q.sub, Math.round(parseFloat(getComputedStyle(qm).fontSize)), qm.textContent.length, qm.textContent].join(' | '));
    const idx = g.opts[0].findIndex(o => o.key === g.q.answerKey);
    const btns = document.querySelectorAll('#panel1 .opt');
    if (idx >= 0) btns[idx].dispatchEvent(new PointerEvent('pointerdown', { cancelable: true, bubbles: true }));
    await sleep(880);
    if (g.state === 'over') { rows.push('over@' + i); break; }
  }
  return JSON.stringify(rows, null, 0);
})()
