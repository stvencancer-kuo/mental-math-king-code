(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG, G = D.g();
  const out = { labels: [], sum: '' , counts: {} };

  document.querySelectorAll('#tdPanel .tdOpt span').forEach(s => out.labels.push(s.textContent.trim()));
  out.sum = document.querySelector('#tdSum').textContent;

  G.types = ['addsub', 'mul', 'unit', 'letter', 'factor'];
  D.rb();
  out.bankTypes = G.types;

  const seen = new Set();
  for (let i = 0; i < 9000; i++) {
    const q = D.make();
    out.counts[q.sub] = (out.counts[q.sub] || 0) + 1;
    seen.add(q.stem);
  }
  out.distinctStems = seen.size;
  out.polyInPage = document.body.innerText.indexOf('多边形的面积') >= 0;
  out.polyInBank = Object.keys(out.counts).indexOf('多边形的面积') >= 0;

  // 只留单位换算开一局，看排版
  document.querySelectorAll('#tdPanel input[type=checkbox]').forEach(b => { b.checked = (b.value === 'unit'); });
  D.rb();
  document.getElementById('startBtn').click();
  await sleep(1500);
  out.first = G.q ? (G.q.sub + ' | ' + G.q.stem + ' | ans=' + G.q.answerKey) : '(none)';
  return JSON.stringify(out, null, 1);
})()
