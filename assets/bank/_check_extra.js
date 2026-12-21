(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const D = window.__DBG, G = D.g();
  const out = { types: [], counts: {}, samples: [], missing: [], draws: 0 };

  const panel = document.getElementById('typeDrop');
  if (panel) panel.querySelectorAll('.tdOpt').forEach(o => out.types.push(o.textContent.trim()));
  out.typesSum = (panel ? panel.querySelector('.tdSum') : {}).textContent || '';

  // 全选 6 类后建库
  G.types = ['addsub', 'mul', 'unit', 'letter', 'poly', 'factor'];
  D.rb();

  // 抽样 8000 次，统计各类命中数 + 抓新题
  const want = ['7.3×0.3= ？', '0.06×0.09= ？', '21.7×0.01= ？', '1.25×0.8= ？', '43+0.52= ？', '0.98−0.02= ？'];
  const hit = {};
  const seenStem = new Set();
  for (let i = 0; i < 8000; i++) {
    const q = D.make();
    out.draws++;
    out.counts[q.sub] = (out.counts[q.sub] || 0) + 1;
    if (want.includes(q.stem) && !hit[q.stem]) {
      hit[q.stem] = q.answerKey + ' | ' + q.opts.map(o => o.html).join('/');
    }
    seenStem.add(q.stem);
  }
  want.forEach(s => { if (hit[s]) out.samples.push(s + ' => ' + hit[s]); else out.missing.push(s); });
  out.distinctStems = seenStem.size;

  document.getElementById('startBtn').click();
  await sleep(1600);
  out.first = G.q ? (G.q.sub + ' | ' + G.q.stem) : '(no question)';
  return JSON.stringify(out, null, 1);
})()
