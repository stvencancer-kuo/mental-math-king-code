(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG;
  const out = { subs: {}, errors: [] };
  document.getElementById('startBtn').click();
  await sleep(1800);
  const seen = [];
  for (let i = 0; i < 40; i++) {
    const g = D.g();
    if (!g || !g.q) { out.errors.push('no q at ' + i); break; }
    const q = g.q;
    out.subs[q.sub] = (out.subs[q.sub] || 0) + 1;
    const btns = Array.from(document.querySelectorAll('#panel1 .opt'));
    if (btns.length !== 4) out.errors.push('opts=' + btns.length + ' @' + i);
    const idx = g.opts[0].findIndex(o => o.key === q.answerKey);
    if (idx < 0) out.errors.push('no answer key @' + i + ' ' + q.stem);
    const htmls = g.opts[0].map(o => o.html);
    if (new Set(htmls).size !== 4) out.errors.push('dup opts @' + i + ' ' + q.stem);
    seen.push(q.stem + ' ⇒ ' + q.answerKey);
    const before = g.qIndex;
    if (idx >= 0) btns[idx].dispatchEvent(new PointerEvent('pointerdown', { cancelable: true, bubbles: true }));
    await sleep(950);
    if (g.state !== 'playing' && g.state !== 'over') out.errors.push('state=' + g.state);
    if (g.qIndex === before && g.state === 'playing') out.errors.push('not advanced @' + i);
    if (g.state === 'over') { out.ended = i; break; }
  }
  out.samples = seen.slice(0, 12);
  out.hp = D.g().hp;
  out.stat = D.g().stat;
  return JSON.stringify(out);
})()
