(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(800);
  document.getElementById('ruleBtn').click();
  await wait(300);
  document.querySelector('.rbTabs [data-rb="rank"]').click();
  await wait(300);
  const book = document.querySelector('.rbBook');
  const br = book.getBoundingClientRect();
  const cs = getComputedStyle(book);
  const out = { bookRect: [Math.round(br.top), Math.round(br.height)], client: book.clientHeight, scroll: book.scrollHeight,
    pad: [cs.paddingTop, cs.paddingBottom], vh: window.innerHeight };
  const kids = [...book.children].map(n => ({ cls: n.className, rect: [Math.round(n.getBoundingClientRect().top - br.top), Math.round(n.getBoundingClientRect().height)], disp: getComputedStyle(n).display }));
  out.kids = kids;
  let maxB = 0, who = '';
  book.querySelectorAll('*').forEach(n => {
    const r = n.getBoundingClientRect();
    if (r.height > 0) { const b = r.bottom - br.top; if (b > maxB) { maxB = b; who = n.className || n.tagName; } }
  });
  out.maxBottom = Math.round(maxB); out.who = who;
  return JSON.stringify(out, null, 1);
})()