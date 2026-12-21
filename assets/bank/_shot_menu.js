(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(900);
  const btn = document.querySelector('#typeDrop .tdBtn');
  if (btn) btn.click();
  await sleep(700);
  const D = window.__DBG, G = D.g();
  return JSON.stringify({ types: G.types, sum: document.querySelector('#typeDrop .tdSum').textContent });
})()
