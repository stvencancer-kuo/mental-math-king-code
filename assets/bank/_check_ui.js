(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const panel = document.getElementById('tdPanel'), btn = document.getElementById('tdBtn');
  const sum = () => document.getElementById('tdSum').textContent;
  const open = () => panel.classList.contains('on');
  const out = {};
  btn.click(); await sleep(120); out.open1 = open();
  const unitLabel = Array.from(document.querySelectorAll('.tdOpt')).find(l => l.textContent.indexOf('单位换算') >= 0);
  unitLabel.click(); await sleep(120);
  out.afterLabel = [open(), sum(), document.querySelector('input[value="unit"]').checked];
  Array.from(panel.querySelectorAll('button')).find(b => b.dataset.none).click(); await sleep(120);
  out.afterKeepOne = [sum(), Array.from(document.querySelectorAll('#tdPanel input')).filter(b => b.checked).map(b => b.value)];
  Array.from(panel.querySelectorAll('button')).find(b => b.dataset.all).click(); await sleep(120);
  out.afterAll = [sum(), Array.from(document.querySelectorAll('#tdPanel input')).filter(b => b.checked).length];
  out.saved = localStorage.getItem('wzks_types_v2');
  document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await sleep(120);
  out.escapeClosed = !open();
  btn.click(); await sleep(100);
  document.body.click(); await sleep(100);
  out.outsideClosed = !open();
  return JSON.stringify(out);
})()
