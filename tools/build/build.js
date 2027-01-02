// Builds the copy of the game that is served: same game, but the code is rewritten so old tablets understand it.
const babel = require('@babel/core'), fs = require('fs'), path = require('path');
const [,, SRC, OUT, THREE_MIN] = process.argv;
const es5 = code => babel.transformSync(code, { presets: [['@babel/preset-env', { targets: { ios: '9', android: '5', safari: '9' }, modules: false }]], compact: true, comments: false, babelrc: false, configFile: false, sourceType: 'script' }).code;
let html = fs.readFileSync(path.join(SRC, 'index.html'), 'utf8');
const a = html.indexOf('<script>', html.indexOf('three.min.js')), b = html.lastIndexOf('</script>');
const game = html.slice(a + 8, b);
const extra = `
(function(){ // small fills for old browsers
  if (window.NodeList && !NodeList.prototype.forEach) NodeList.prototype.forEach = Array.prototype.forEach;
  if (window.Symbol && Symbol.iterator && window.NodeList && !NodeList.prototype[Symbol.iterator]) NodeList.prototype[Symbol.iterator] = Array.prototype[Symbol.iterator];
  var P = [Element.prototype, Document.prototype, DocumentFragment.prototype];
  function nodes(a){ var f = document.createDocumentFragment(); for (var i = 0; i < a.length; i++) f.appendChild(a[i] instanceof Node ? a[i] : document.createTextNode(String(a[i]))); return f; }
  P.forEach(function(p){ if (!p.append) p.append = function(){ this.appendChild(nodes(arguments)); }; if (!p.prepend) p.prepend = function(){ this.insertBefore(nodes(arguments), this.firstChild); }; });
  if (!window.performance) window.performance = {}; if (!performance.now) performance.now = function(){ return Date.now(); };
})();`;
fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, 'lib.js'), fs.readFileSync(require.resolve('core-js-bundle/minified.js'), 'utf8') + '\n' + fs.readFileSync(require.resolve('regenerator-runtime/runtime.js'), 'utf8') + '\n' + extra + '\n' + es5(fs.readFileSync(THREE_MIN, 'utf8')));
fs.writeFileSync(path.join(OUT, 'game.js'), es5(game));
html = html.slice(0, html.indexOf('<script src="https://cdn.jsdelivr.net')) + '<script src="lib.js"></script>\n<script src="game.js"></script>\n' + html.slice(b + 9);
fs.writeFileSync(path.join(OUT, 'index.html'), html);
console.log('built', fs.statSync(path.join(OUT, 'lib.js')).size, fs.statSync(path.join(OUT, 'game.js')).size);
