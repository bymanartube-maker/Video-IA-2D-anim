// node miniature.js : miniature 1080x1920 (image de la scène à 67,6 s + titre). Rendre avant : DSF=2 node engine3d/render3d.js <dossier> preview 67.6
const { chromium } = require('playwright'), fs = require('fs'), D = __dirname + '/', b = (f, m) => `data:${m};base64,` + fs.readFileSync(D + f).toString('base64');
const html = `<style>@font-face{font-family:M;src:url(${b('police/Montserrat-800-italic.ttf', 'font/ttf')})}*{margin:0}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#000}
img{position:absolute;width:1300px;left:-112px;top:-60px;filter:saturate(1.12) contrast(1.06)}.o{position:absolute;inset:0;background:linear-gradient(transparent 52%,rgba(12,4,30,.78) 74%,rgba(12,4,30,.92))}
.t{position:absolute;left:0;width:1080px;text-align:center;font-family:M;text-transform:uppercase;line-height:1;-webkit-text-stroke:26px #14061f;paint-order:stroke fill;stroke-linejoin:round;transform:rotate(-4deg)}</style>
<img src="${b('build/preview/t067.60.png', 'image/png')}"><div class=o></div>
<div class=t style="top:1130px;font-size:230px;color:#ffd52e">Papi</div><div class=t style="top:1345px;font-size:110px;color:#fff">vs <span style="color:#ff2f3f;font-size:150px">100</span> jnouns</div>`;
(async () => { const n = await chromium.launch(), p = await n.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); await p.screenshot({ path: D + 'miniature.png' }); await n.close(); })();
