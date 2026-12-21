(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1800);
  const r1 = document.querySelectorAll('#roster1 .rchar');
  if (r1.length > 2) r1[2].click();
  await wait(600);
  const bb = document.getElementById('pickBig1');
  const tr = document.querySelector('#menu .typeRow');
  const rd = document.getElementById('ruleBtn');
  const info = {
    标题: (document.querySelector('#menu .title') || {}).textContent,
    版本号: (document.querySelector('#menu .ver') || {}).textContent,
    副标题: (document.querySelector('#menu .subtitle') || {}).textContent,
    规则按钮: rd ? rd.textContent : null,
    底部说明还在: !!document.querySelector('#menu .hint'),
    题型行子项: tr ? [...tr.children].map(x => x.className || x.tagName) : null,
    题型行高: tr ? Math.round(tr.getBoundingClientRect().height) : null,
    题型行底部: tr ? Math.round(tr.getBoundingClientRect().bottom) : null,
    大框class: bb.className,
    大框背景: (bb.style.backgroundImage || '').slice(0, 40),
    大框宽度: Math.round(bb.getBoundingClientRect().width),
    大框高度: Math.round(bb.getBoundingClientRect().height),
    卡面尺寸: [...document.querySelectorAll('#roster1 .rchar')].slice(0, 3).map(c => Math.round(c.getBoundingClientRect().width) + 'x' + Math.round(c.getBoundingClientRect().height)),
    菜单高度: Math.round(document.querySelector('#menu').getBoundingClientRect().height),
    视口: innerWidth + 'x' + innerHeight,
    文档高: document.documentElement.scrollHeight
  };
  return JSON.stringify(info, null, 1);
})()