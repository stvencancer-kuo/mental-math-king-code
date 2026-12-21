(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(700);
  const btn = document.querySelector('#typeDrop .tdBtn');
  if (btn) btn.click();
  await sleep(600);
  const out = [];
  document.querySelectorAll('#tdPanel .tdOpt').forEach(l => {
    const s = l.querySelector('span');
    out.push({ txt: s.textContent, spanW: Math.round(s.scrollWidth), boxW: Math.round(l.clientWidth), panelW: Math.round(document.getElementById('tdPanel').clientWidth) });
  });
  return JSON.stringify(out, null, 1);
})()
