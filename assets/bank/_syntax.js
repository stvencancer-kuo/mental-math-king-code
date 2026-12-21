const fs = require('fs'), path = require('path');
const f = process.argv[2];
const s = fs.readFileSync(f, 'utf8');
const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi;
let m, i = 0, bad = 0;
const vm = require('vm');
while ((m = re.exec(s))) {
  i++;
  const code = m[1];
  const file = path.join(path.dirname(f), `_chk_${i}.js`);
  fs.writeFileSync(file, code);
  try { new vm.Script(code, { filename: file }); }
  catch (e) { bad++; console.log(`block ${i} ERROR: ${e.message}`); }
}
console.log(`scripts=${i} errors=${bad}`);
