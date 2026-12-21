(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  localStorage.setItem('wzks_skins_v1', JSON.stringify({ skins: { '1': ['libai:neon','wukong:tianming'] }, titles: {}, coin: { '1': 5000, '2': 5000 }, sel: { '1': { 6:'libai:neon' } } }));
  const s1 = document.getElementById('sid1'), s2 = document.getElementById('sid2');
  s1.value='1'; s1.dispatchEvent(new Event('input',{bubbles:true}));
  s2.value='2'; s2.dispatchEvent(new Event('input',{bubbles:true}));
  await wait(300);
  document.getElementById('shopBtn1').click();
  await wait(800);
  async function goLibaiNeon(){
    const items=[...document.querySelectorAll('#reelStrip .stItem')];
    for(let i=0;i<items.length;i++){
      const it=document.querySelector('#reelStrip .stItem[data-i="'+i+'"]'); if(!it) continue;
      it.click(); await wait(160);
      const c=document.querySelector('.reelCard.on');
      if(c && c.innerText.includes('青莲醉月')) return c;
    }
    return null;
  }
  let card = await goLibaiNeon();
  card.querySelector('.rcDetail').click(); await wait(600);
  const before = { name: document.getElementById('skName').textContent, state: document.getElementById('skState').textContent,
                   resetHidden: document.getElementById('skReset').classList.contains('hidden'), resetText: document.getElementById('skReset').textContent };
  document.getElementById('skReset').click();
  await wait(500);
  const after = { state: document.getElementById('skState').textContent, resetHidden: document.getElementById('skReset').classList.contains('hidden'),
                  sel6: (JSON.parse(localStorage.getItem('wzks_skins_v1')).sel['1']||{})[6] || null };
  // 关详情后点卡片换回青莲醉月，再开详情，截图停在详情页「换回李白原皮」按钮上
  document.getElementById('skClose').click(); await wait(350);
  document.querySelector('.reelCard.on').click(); await wait(500);
  document.querySelector('.reelCard.on .rcDetail').click(); await wait(600);
  return JSON.stringify({ before, after }, null, 1);
})()
