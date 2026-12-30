// node teaser.js : aperçu story (~12 s) → rendu/LHadja-02-Teaser-Story.mp4. Avant : assembler l'épisode et rendre preview 82.5 (DSF=1).
const { chromium } = require('playwright'), fs = require('fs'), { execFileSync } = require('child_process'), D = __dirname + '/', T = D + 'build/teaser/';
const b = (f, m) => `data:${m};base64,` + fs.readFileSync(D + f).toString('base64'), ff = a => execFileSync('ffmpeg', ['-v', 'error', '-y', ...a]);
const V = D + 'build/LHadja-02-Ticket-48.mp4', SEG = [[0, 2.6], [23.3, 25.0], [33.0, 34.7], [50.3, 51.4], [57.7, 58.9], [64.95, 66.2]], FIN = 2.8;
const css = `<style>@font-face{font-family:B;src:url(${b('police/bangers.woff2', 'font/woff2')})}@font-face{font-family:M;src:url(${b('police/Montserrat-800-normal.ttf', 'font/ttf')})}*{margin:0}body{width:1080px;height:1920px;overflow:hidden;position:relative}
.t{position:absolute;left:0;width:1080px;text-align:center;font-family:B;paint-order:stroke fill;-webkit-text-stroke:34px #0b0614;filter:drop-shadow(8px 14px 0 #0b0614)}.k{position:absolute;left:50%;transform:translateX(-50%) rotate(-2deg);background:#0f9a58;color:#fff6e2;font:46px M;padding:16px 38px;border:7px solid #0b0614;white-space:nowrap}</style>`;
(async () => { fs.mkdirSync(T, { recursive: true }); const n = await chromium.launch(), p = await n.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(css + `<body style="background:#0a0620"><img id=i src="${b('build/preview/t082.50.png', 'image/png')}" style="position:absolute;top:-150px;left:0;width:1080px;filter:saturate(1.15) contrast(1.1) brightness(1.3)"><div style="position:absolute;inset:0;background:linear-gradient(transparent 48%,rgba(8,4,26,.55) 60%,rgba(8,4,26,.85) 82%,#0a0620 91%)"></div>
<div class=k style="top:1075px">L’HADJA ★ ÉP. 02</div><div id=a class=t style="top:1165px;font-size:300px;color:#ff2b36;transform-origin:50% 50%">DEMAIN</div><div id=c class=t style="top:1500px;font-size:112px;color:#fff6e2;-webkit-text-stroke-width:24px">VIDÉO DE MALADE</div><div id=f style="position:absolute;inset:0;background:#fff"></div>`);
  await p.evaluate(() => document.fonts.ready); const N = Math.round(FIN * 30);
  for (let i = 0; i < N; i++) { await p.evaluate(u => { const o = x => 1 - (1 - Math.min(1, Math.max(0, x))) ** 4, q = id => document.getElementById(id), s = 14 * Math.exp(-u * 9) * Math.sin(u * 90);
    q('i').style.transform = `scale(${1.02 + .035 * u + .18 * Math.exp(-u * 9)}) translate(${s}px,${-s}px)`; q('a').style.transform = `rotate(-3deg) scale(${1 + 1.4 * (1 - o(u / .22))})`; const w = o((u - .45) / .2); q('c').style.opacity = u < .45 ? 0 : 1; q('c').style.transform = `rotate(-3deg) scale(${1 + 1.2 * (1 - w)})`; q('f').style.opacity = .9 * Math.exp(-u * 16); }, i / 30); await p.screenshot({ path: `${T}f${String(i).padStart(3, '0')}.jpg`, type: 'jpeg', quality: 95 }); }
  await n.close(); const d = SEG.reduce((a, [x, y]) => a + y - x, 0), py = `
import numpy as np, wave
R=44100; n=int(${FIN}*R); t=np.arange(n)/R; r=np.random.default_rng(3); o=np.zeros(n)
def k(a,f,g,e):
    i=int(a*R); u=t[:n-i]; o[i:]+=g*np.sin(2*np.pi*np.cumsum(f*(.45+.55*np.exp(-u*9)))/R)*np.exp(-u*e)+g*.5*r.normal(0,.3,n-i)*np.exp(-u*22)
k(0,70,1.0,2.6); k(.45,95,.7,6)
for f in (73.4,110,146.8,155.6): o+=.07*np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*1.5)
o=np.tanh(o*1.2)*.62*np.minimum(1,(${FIN}-t)/.4)
w=wave.open('${T}fin.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())`; execFileSync('python3', ['-c', py]);
  const inp = SEG.flatMap(([x, y]) => ['-ss', String(x), '-t', String(y - x), '-i', V]), m = SEG.length;
  const fl = SEG.map(([x, y], i) => `[${i}:v]fps=30,setsar=1,format=yuv420p[v${i}];[${i}:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st=${(y - x - .03).toFixed(3)}:d=0.03[a${i}]`).join(';') + `;[${m}:v]setsar=1,format=yuv420p[v${m}];[${m + 1}:a]aformat=channel_layouts=stereo[a${m}];` + [...Array(m + 1).keys()].map(i => `[v${i}][a${i}]`).join('') + `concat=n=${m + 1}:v=1:a=1[v][a]`;
  ff([...inp, '-framerate', '30', '-i', T + 'f%03d.jpg', '-i', T + 'fin.wav', '-filter_complex', fl, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-maxrate', '14M', '-bufsize', '20M', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', D + 'rendu/LHadja-02-Teaser-Story.mp4']); console.log('teaser', (d + FIN).toFixed(2), 's'); })();
