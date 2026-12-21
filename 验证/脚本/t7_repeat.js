(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, out = {};
  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1600);
  out.before = { qi: G.qIndex, r: G.stat[0].r, w: G.stat[0].w, hp2: G.hp[1] };
  let fired = 0;
  const timer = setInterval(() => {
    fired++;
    document.dispatchEvent(new KeyboardEvent('keydown', { key: '1', repeat: true, bubbles: true }));
  }, 30);
  await sleep(6000);
  clearInterval(timer);
  out.firedKeydowns = fired;
  out.after = { qi: G.qIndex, r: G.stat[0].r, w: G.stat[0].w, hp1: G.hp[0], hp2: G.hp[1], state: G.state };
  out.autoAnswered = out.after.r + out.after.w - out.before.r - out.before.w;
  return out;
})()
