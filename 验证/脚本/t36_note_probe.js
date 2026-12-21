(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(400);
  document.querySelector('.rbTabs [data-rb="coin"]').click();
  await wait(400);
  const pane = document.querySelector('.rbPane.on');
  const notes = [...pane.querySelectorAll('.rbNote')];
  const out = notes.map(n => {
    const cs = getComputedStyle(n);
    return {
      text: n.textContent.slice(0, 24),
      ws: cs.whiteSpace,
      wb: cs.wordBreak,
      over: cs.overflow + '/' + cs.overflowX,
      cw: Math.round(n.clientWidth),
      sw: Math.round(n.scrollWidth),
      h: Math.round(n.getBoundingClientRect().height)
    };
  });
  return JSON.stringify(out, null, 1);
})()