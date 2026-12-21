(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG;
  const out = {};
  const btn = document.getElementById('tdBtn');
  btn.click();
  await sleep(150);
  const boxes = Array.from(document.querySelectorAll('#tdPanel input'));
  for (const b of boxes) if (b.value !== 'unit') { b.click(); await sleep(30); }
  out.summary = document.getElementById('tdSum').textContent;
  out.checked = boxes.filter(b => b.checked).map(b => b.value);
  btn.click();
  document.getElementById('startBtn').click();
  await sleep(1800);
  const subs = new Set(); const stems = [];
  for (let i = 0; i < 10; i++) {
    const g = D.g(); if (!g.q) break;
    subs.add(g.q.sub); stems.push(g.q.stem);
    const idx = g.opts[0].findIndex(o => o.key === g.q.answerKey);
    const btns = document.querySelectorAll('#panel1 .opt');
    if (idx >= 0) btns[idx].dispatchEvent(new PointerEvent('pointerdown', { cancelable: true, bubbles: true }));
    await sleep(900);
    if (g.state === 'over') break;
  }
  out.subs = [...subs];
  out.stems = stems.slice(0, 8);
  out.saved = localStorage.getItem('wzks_types_v2');
  return JSON.stringify(out);
})()
