(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const G = __GAME, out = {};
  ['wzks_students_v2', 'wzks_season_v1', 'wzks_skins_v1', 'wzks_matches_v1'].forEach(k => localStorage.removeItem(k));
  document.querySelector('#sid1').value = '31';
  document.querySelector('#sid2').value = '32';
  document.querySelector('#sid1').dispatchEvent(new Event('input'));
  document.querySelector('#sid2').dispatchEvent(new Event('input'));
  document.querySelector('#startBtn').click();
  await sleep(1600);
  const b = document.querySelector('#panel1').children[0];
  const measure = (txt) => {
    b.innerHTML = txt + '<i class="key">1</i>';
    return { txt: txt, clientW: b.clientWidth, scrollW: b.scrollWidth, overflow: b.scrollWidth > b.clientWidth + 1 };
  };
  out.short = measure('9.75');
  out.len7 = measure('0.00302');
  out.len9 = measure('550000000');
  out.fontSize = getComputedStyle(b).fontSize;
  return out;
})()
