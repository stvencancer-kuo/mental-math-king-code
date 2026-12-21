const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const a = html.indexOf('/* =========================================================');
const ai = html.indexOf('题库：五年级上册');
const start = html.lastIndexOf('/* ====', ai);
const b = html.indexOf('3. 音效', ai);
const end = html.lastIndexOf('/* ====', b);
const code = html.slice(start, end);
const vm = require('vm');
const ctx = { G: { types: ['addsub','mul','unit','tri','letter','poly','factor'] }, BANKS: {},
  randInt: (x, y) => Math.floor(Math.random() * (y - x + 1)) + x,
  shuffle: arr => arr.slice().sort(() => Math.random() - 0.5),
  console };
vm.createContext(ctx);
new vm.Script(code + '\n;this.__api={makeQuestion,buildBank,TYPES,QDATA,TYPE_ORDER};').runInContext(ctx);
const api = ctx.__api;
api.buildBank();
const counts = {}, seen = new Set();
let bad = 0, n = 20000;
for (let i = 0; i < n; i++) {
  const q = api.makeQuestion();
  if (!q || q.opts.length !== 4) { bad++; continue; }
  const keys = q.opts.map(o => o.key);
  if (keys.indexOf(q.answerKey) < 0) bad++;
  if (new Set(q.opts.map(o => o.html)).size !== 4) bad++;
  counts[q.sub] = (counts[q.sub] || 0) + 1;
  if (i < 12) seen.add(q.sub + ' | ' + q.stem + ' | ' + q.answerKey + ' | ' + q.opts.map(o => o.html).join(' / '));
}
console.log('bad', bad);
console.log(counts);
console.log([...seen].join('\n'));
// 单类出题
for (const k of api.TYPE_ORDER) {
  ctx.G.types = [k]; api.buildBank();
  const subs = new Set();
  for (let i = 0; i < 300; i++) subs.add(api.makeQuestion().sub);
  console.log(k, [...subs].join(','), 'items=', api.QDATA[k].length);
}
