(() => {
  document.getElementById('tdBtn').click();
  const p = document.getElementById('tdPanel');
  const cs = getComputedStyle(p);
  const pt = document.elementFromPoint(760, 330);
  const pt2 = document.elementFromPoint(760, 240);
  const pick = document.querySelector('.pickWrap');
  const pc = pick ? getComputedStyle(pick) : {};
  return JSON.stringify({
    panelOpacity: cs.opacity, panelBg: cs.backgroundColor, panelZ: cs.zIndex, panelPos: cs.position,
    panelFilter: cs.filter, panelMix: cs.mixBlendMode, panelIsolation: cs.isolation,
    at330: pt.tagName + '.' + pt.className, at240: pt2.tagName + '.' + pt2.className,
    pickZ: pc.zIndex, pickPos: pc.position, pickTransform: pc.transform,
    htmlHasRule: Array.from(document.styleSheets).some(ss => { try { return Array.from(ss.cssRules).some(r => r.cssText.indexOf('typeRow') >= 0); } catch (e) { return false; } })
  });
})()
