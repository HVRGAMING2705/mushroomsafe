const fs = require('fs');
const M = JSON.parse(fs.readFileSync('model.json', 'utf8'));
const samples = JSON.parse(fs.readFileSync('parity_samples.json', 'utf8'));
function predict(v) {
  const z = v.map((x, i) => (x - M.means[i]) / M.stds[i]);
  const logits = M.coef.map((row, c) => M.intercept[c] + row.reduce((s, w, i) => s + w * z[i], 0));
  const mx = Math.max(...logits);
  const e = logits.map(l => Math.exp(l - mx));
  const t = e.reduce((a, b) => a + b, 0);
  return e.map(x => x / t);
}
let maxDiff = 0;
for (const s of samples) {
  const p = predict(s.inputs);
  p.forEach((x, i) => { maxDiff = Math.max(maxDiff, Math.abs(x - s.probs[i])); });
  console.log(s.inputs.join(','), '->', p.map(x => x.toFixed(4)).join(', '));
}
console.log('max diff:', maxDiff);
console.log(maxDiff < 1e-9 ? 'PARITY PASS' : 'PARITY FAIL');
