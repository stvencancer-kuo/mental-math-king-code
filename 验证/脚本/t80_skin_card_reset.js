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
  const before = { card: card.innerText.replace(/\s+/g,' ').slice(0,90), hasReset: !!card.querySelector('.rcReset'), resetText: (card.querySelector('.rcReset')||{}).textContent||'' };
  card.querySelector('.rcReset').click();
  await wait(450);
  const c2 = document.querySelector('.reelCard.on');
  const after = { card: c2.innerText.replace(/\s+/g,' ').slice(0,90), hasReset: !!c2.querySelector('.rcReset') };
  const sel6 = (JSON.parse(localStorage.getItem('wzks_skins_v1')).sel['1']||{})[6] || null;
  // 再穿回青莲醉月（给已拥有皮肤，点卡片一下即换上），重开商店翻回该卡，截图停在「使用中 + 换回原皮」
  c2.click(); await wait(450);
  document.getElementById('shopClose').click(); await wait(300);
  document.getElementById('shopBtn1').click(); await wait(700);
  await goLibaiNeon(); await wait(400);
  const sel6Re = (JSON.parse(localStorage.getItem('wzks_skins_v1')).sel['1']||{})[6] || null;
  return JSON.stringify({ before, after, sel6AfterReset: sel6, sel6ReEquipped: sel6Re }, null, 1);
})()
