(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const out = {};
  out.title = document.title;
  out.ver = (document.querySelector('.ver') || {}).textContent;
  out.hasDrop = !!document.getElementById('typeDrop');
  out.sum = document.getElementById('tdSum').textContent;
  out.panelOpen0 = document.getElementById('tdPanel').classList.contains('on');
  document.getElementById('tdBtn').click();
  out.panelOpen1 = document.getElementById('tdPanel').classList.contains('on');
  out.boxes = Array.from(document.querySelectorAll('#tdPanel input')).map(b => b.value + ':' + b.checked);
  const r1 = document.getElementById('tdBtn').getBoundingClientRect();
  const r2 = document.getElementById('tdPanel').getBoundingClientRect();
  out.btn = [Math.round(r1.x), Math.round(r1.y), Math.round(r1.width), Math.round(r1.height)];
  out.panel = [Math.round(r2.x), Math.round(r2.y), Math.round(r2.width), Math.round(r2.height)];
  out.menu = getComputedStyle(document.getElementById('menu')).display;
  await sleep(600);
  out.panelOpacity = getComputedStyle(document.getElementById('tdPanel')).opacity;
  return JSON.stringify(out);
})()
