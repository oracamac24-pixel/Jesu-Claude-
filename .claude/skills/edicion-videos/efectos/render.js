// node render.js CARPETA H1,X1 [escala]   (escala 3 = 1080x1920; 1 = prueba rápida)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2]), cods = process.argv[3].split(','), esc = +(process.argv[4] || 3);
  const fps = +fs.readFileSync(`${dir}/fps.txt`, 'utf8'), n = Math.round(3.8 * fps);
  fs.mkdirSync(`${dir}/salida`, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: esc });
  p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => console.log(m.text()));
  await p.goto(`file://${dir}/escena.html?fps=${fps}`);
  for (const c of cods) {
    if (!await p.evaluate(c => KS.includes(c), c)) { console.log('No existe', c); process.exitCode = 1; continue; }
    await p.evaluate(c => init([c]), c);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', fps, '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', `${dir}/salida/${c}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = 0; f < n; f++) { await p.evaluate(f => go(f), f); if (!ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 95 }))) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); const cod = await new Promise(r => ff.on('close', r));
    console.log(c, cod ? 'falló' : 'listo'); if (cod) process.exitCode = 1;
  }
  await b.close();
})();
