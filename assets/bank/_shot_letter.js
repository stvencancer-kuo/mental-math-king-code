(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG;
  const panel = document.getElementById('tdPanel');
  panel.querySelectorAll('input[type="checkbox"]').forEach(b => { b.checked = (b.value === 'letter'); });
  D.rb();
  document.getElementById('startBtn').click();
  await sleep(1700);
  const G = D.g();
  return JSON.stringify({ types: G.types, stem: G.q && G.q.stem, ans: G.q && G.q.answerKey });
})()
