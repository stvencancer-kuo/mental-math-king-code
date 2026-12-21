(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(400);
  document.querySelector('.rbTabs [data-rb="rank"]').click();
  await wait(400);
  return JSON.stringify({ ok: true });
})()