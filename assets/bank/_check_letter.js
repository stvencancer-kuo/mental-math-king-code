(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG, G = D.g();
  const out = { counts: {} };

  G.types = ['addsub', 'mul', 'unit', 'letter', 'poly', 'factor'];
  D.rb();
  const want = ['a×b=（　）', 'a×a×1.2=（　）', '0.9×t−t×0.3=（　）', 'a×b+c×d=（　）',
                'n×n+n×n=（　）', 'k+1.2×k=（　）', '(2+4)×a=（　）', 'b×1.9−b=（　）'];
  const hit = {};
  for (let i = 0; i < 12000; i++) {
    const q = D.make();
    if (want.includes(q.stem) && !hit[q.stem]) hit[q.stem] = q.answerKey + ' | ' + q.opts.map(o => o.html).join(' / ');
  }
  out.missing = want.filter(s => !hit[s]);
  out.samples = want.filter(s => hit[s]).map(s => s + ' => ' + hit[s]);

  // 只留「用字母表示」开一局，看渲染
  G.types = ['letter'];
  D.rb();
  document.getElementById('startBtn').click();
  await sleep(1600);
  out.first = G.q ? (G.q.sub + ' | ' + G.q.stem + ' | ans=' + G.q.answerKey) : '(none)';
  return JSON.stringify(out, null, 1);
})()
