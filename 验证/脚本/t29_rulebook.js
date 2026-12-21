(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(700);
  const rb = document.getElementById('ruleBook');
  const q = rb.querySelector('.rbQuick');
  return JSON.stringify({
    弹窗可见: !rb.classList.contains('hidden'),
    顶部条存在: !!q,
    顶部条高: q ? Math.round(q.getBoundingClientRect().height) : null,
    弹窗高: Math.round(rb.getBoundingClientRect().height),
    视口高: innerHeight,
    tab: [...rb.querySelectorAll('.rbTabs button')].map(b => b.textContent)
  }, null, 1);
})()