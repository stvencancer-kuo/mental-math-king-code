(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(500);
  const tab = document.querySelector('.rbTabs [data-rb="coin"]');
  if (tab) tab.click();
  await wait(500);
  const pane = document.querySelector('.rbPane.on');
  const heads = [...pane.querySelectorAll('.rbH')].map(n => n.textContent.trim());
  const cards = [...pane.querySelectorAll('.rbCard')].map(n => n.textContent.replace(/\s+/g, ' ').trim());
  const grid = pane.querySelector('.rbGrid');
  const cs = grid ? getComputedStyle(grid).gridTemplateColumns : '';
  const cardBox = [...pane.querySelectorAll('.rbCard')].map(n => {
    const r = n.getBoundingClientRect();
    return Math.round(r.width) + 'x' + Math.round(r.height);
  });
  return JSON.stringify({ heads, cards, cols: cs, sizes: cardBox, 旧版遗留: /兑换码/.test(pane.textContent) }, null, 1);
})()