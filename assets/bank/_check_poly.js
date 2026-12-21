(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const KEY = (window.__WZ_KEY__ || 'poly');
  const btn = document.getElementById('tdBtn');
  btn.click(); await sleep(120);
  const boxes = Array.from(document.querySelectorAll('#tdPanel input'));
  for (const b of boxes) if (b.value !== KEY) { b.click(); await sleep(20); }
  btn.click(); await sleep(100);
  document.getElementById('startBtn').click();
  await sleep(2200);
  const out = {};
  out.sub = document.getElementById('qsub1').textContent;
  out.q = document.getElementById('qmain1').textContent;
  out.font = getComputedStyle(document.getElementById('qmain1')).fontSize;
  out.over = document.getElementById('qmain1').scrollWidth + '/' + document.getElementById('qmain1').clientWidth;
  out.opts = Array.from(document.querySelectorAll('#panel1 .opt')).map(b => b.textContent);
  await sleep(400);
  return JSON.stringify(out);
})()
