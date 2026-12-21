(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(800);
  document.getElementById('ruleBtn').click();
  await wait(300);
  document.querySelector('.rbTabs [data-rb="rank"]').click();
  await wait(200);
  const book = document.querySelector('.rbBook');
  const pane = document.querySelector('.rbPane[data-pane="rank"]');
  const out = { book: [book.clientHeight, book.scrollHeight], pane: pane.getBoundingClientRect().height };
  out.cols = [...pane.querySelectorAll('.rbCols > div')].map(d => Math.round(d.getBoundingClientRect().height));
  out.table = Math.round(pane.querySelector('table').getBoundingClientRect().height);
  out.rows = [...pane.querySelectorAll('table tr')].map(tr => Math.round(tr.getBoundingClientRect().height) + ':' + tr.innerText.replace(/\s+/g, ' ').slice(0, 30));
  out.notes = [...pane.querySelectorAll('.rbNote')].map(n => Math.round(n.getBoundingClientRect().height) + ':' + n.innerText.length);
  out.cs = getComputedStyle(book).maxHeight;
  return JSON.stringify(out, null, 1);
})()