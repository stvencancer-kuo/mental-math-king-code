(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const out = {};
  document.getElementById('startBtn').click();
  await sleep(7000);
  const qm1 = document.getElementById('qmain1'), qm2 = document.getElementById('qmain2');
  out.sub = document.getElementById('qsub1').textContent;
  out.q1 = qm1.textContent;
  out.q2 = qm2.textContent;
  out.same = qm1.textContent === qm2.textContent;
  out.opts1 = Array.from(document.querySelectorAll('#panel1 .opt')).map(b => b.textContent.replace(/[1-4]$/, ''));
  out.opts2 = Array.from(document.querySelectorAll('#panel2 .opt')).map(b => b.textContent.replace(/[7890]$/, ''));
  out.cardH = document.getElementById('qcard1').getBoundingClientRect().height;
  out.mainFont = getComputedStyle(qm1).fontSize;
  out.mainOverflow = qm1.scrollWidth + '/' + qm1.clientWidth;
  out.round = document.getElementById('roundLabel').textContent;
  out.state = (window.WZ && WZ.state) || (window.__WZ__ && 1) || 'n/a';
  return JSON.stringify(out);
})()

