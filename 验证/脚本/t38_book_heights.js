(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(400);
  const book = document.querySelector('.rbBook');
  const res = {};
  res.view = [window.innerWidth, window.innerHeight];
  const panes = {};
  for (const k of ['score', 'rank', 'coin', 'award']) {
    document.querySelector(`.rbTabs [data-rb="${k}"]`).click();
    await wait(120);
    panes[k] = [book.clientHeight, book.scrollHeight];
  }
  const ov = document.getElementById('ruleBook');
  const kids = [...ov.children].map(n => ({ cls: n.className || n.id, h: Math.round(n.getBoundingClientRect().height), mt: getComputedStyle(n).marginTop }));
  res.panes = panes;
  res.overlay = [Math.round(ov.getBoundingClientRect().height), getComputedStyle(ov).padding];
  res.kids = kids;
  res.bookMax = getComputedStyle(book).maxHeight;
  return JSON.stringify(res, null, 1);
})()