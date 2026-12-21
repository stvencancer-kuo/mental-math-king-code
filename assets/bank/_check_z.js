(() => {
  const out = {};
  const d = document.getElementById('typeDrop'), b = document.getElementById('tdBtn');
  document.getElementById('tdBtn').click();
  const row = d.closest('.row');
  const speed = document.querySelector('#menu .seg[data-group="speed"]').closest('.row');
  out.dz = getComputedStyle(d).zIndex + ' pos=' + getComputedStyle(d).position;
  out.rowz = getComputedStyle(row).zIndex + ' pos=' + getComputedStyle(row).position;
  out.speedz = getComputedStyle(speed).zIndex + ' pos=' + getComputedStyle(speed).position;
  out.panelBg = getComputedStyle(document.getElementById('tdPanel')).backgroundColor;
  out.overlap = document.elementFromPoint(760, 245).className + ' / ' + document.elementFromPoint(760, 245).tagName;
  return JSON.stringify(out);
})()
