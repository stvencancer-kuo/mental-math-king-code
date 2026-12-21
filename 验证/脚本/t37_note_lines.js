(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(400);
  document.querySelector('.rbTabs [data-rb="coin"]').click();
  await wait(400);
  const pane = document.querySelector('.rbPane.on');
  const note = [...pane.querySelectorAll('.rbNote')].find(n => n.textContent.indexOf('稀有度') === 0);
  const r = document.createRange();
  r.selectNodeContents(note);
  const rects = [...r.getClientRects()].map(x => [Math.round(x.left), Math.round(x.top), Math.round(x.width), Math.round(x.height)]);
  const col = note.parentElement;
  const csCol = getComputedStyle(col);
  const book = document.querySelector('.rbBook');
  const csBook = getComputedStyle(book);
  return JSON.stringify({
    text: note.textContent,
    noteRect: (({left, top, width, height}) => ({l:Math.round(left),t:Math.round(top),w:Math.round(width),h:Math.round(height)}))(note.getBoundingClientRect()),
    lines: rects,
    colW: Math.round(col.getBoundingClientRect().width),
    colOverflow: csCol.overflow,
    bookRect: (({left,top,width,height}) => ({l:Math.round(left),t:Math.round(top),w:Math.round(width),h:Math.round(height)}))(book.getBoundingClientRect()),
    bookOverflow: csBook.overflow + '/' + csBook.overflowX + '/' + csBook.overflowY
  }, null, 1);
})()