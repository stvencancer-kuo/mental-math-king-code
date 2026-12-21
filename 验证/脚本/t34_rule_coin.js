(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  await wait(1200);
  document.getElementById('ruleBtn').click();
  await wait(500);
  const tab = document.querySelector('.rbTabs [data-rb="coin"]');
  if (tab) tab.click();
  await wait(500);
  const rows = [...document.querySelectorAll('.rbPane.on .rbTable tr')].map(tr => tr.textContent.replace(/\s+/g, ' ').trim());
  return JSON.stringify({ rows }, null, 1);
})()