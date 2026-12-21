(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG;
  const panel = document.getElementById('tdPanel');
  panel.querySelectorAll('input[type="checkbox"]').forEach(b => { b.checked = (b.value === 'letter'); });
  D.rb();
  const T = ['a×b+c×d=（　）', 'm×m+n×n=（　）', '0.9×t−t×0.3=（　）', 'a−3×b=（　）',
             '8+m×n=（　）', 'k+1.2×k=（　）', '(2+4)×a=（　）', 'h×h+7=（　）'];
  document.getElementById('startBtn').click();
  await sleep(1400);
  let tries = 1;
  while (tries < 40 && !T.includes(D.g().q && D.g().q.stem)) {
    document.getElementById('backBtn').click();
    await sleep(700);
    document.getElementById('startBtn').click();
    await sleep(1300);
    tries++;
  }
  const q = D.g().q;
  return JSON.stringify({ tries, stem: q && q.stem, ans: q && q.answerKey });
})()
