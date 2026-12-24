// Compile actual emitted formulas using the pinned MathJax version used by the site.
// No noundefined package: unknown control sequences must fail the build.
const fs = require('node:fs');
const path = require('node:path');
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
const {STATE} = require('mathjax-full/js/core/MathItem.js');
require('mathjax-full/js/input/tex/AllPackages.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({
  packages: ['base', 'ams', 'newcommand', 'configmacros'],
  formatError(_jax, err) { throw err; },
});
const doc = mathjax.document('', {InputJax: tex, OutputJax: new SVG()});
const records = JSON.parse(fs.readFileSync(path.join(__dirname, '..', '.math-audit.json'), 'utf8'));
function hasError(node) {
  if (!node) return false;
  return node.kind === 'merror' || (node.childNodes || []).some(hasError);
}
const errors = [];
for (const r of records) {
  try {
    const tree = doc.convert(r.tex, {display: r.display, end: STATE.COMPILED});
    if (!tree || hasError(tree)) throw Error('MathJax produced an error node');
  } catch (e) {
    errors.push(r.source + ': ' + r.tex.slice(0, 160) + ' — ' + e.message);
  }
}
if (errors.length) {
  console.error(errors.slice(0, 60).join('\n'));
  process.exitCode = 1;
  console.error('MathJax rejected ' + errors.length + ' unique formulas.');
} else {
  console.log('MathJax compiled ' + records.length + ' unique emitted formulas without TeX errors.');
}
