// node capturas.js CARPETA [cuadros separados por coma]: pasa a imagen cada cuadro en CARPETA/tmp/o
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const C = path.resolve(process.argv[2]), P = JSON.parse(fs.readFileSync(C + '/tmp/plan.json'));
  const L = process.argv[3] ? process.argv[3].split(',').map(Number) : [...Array(P.cuadros).keys()];
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); let n = 0;
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.goto('file://' + C + '/resena.html');
    await p.evaluate(async x => { P = x; await Promise.all([...document.fonts].map(f => f.load())); }, P);
    while (n < L.length) {
      const f = L[n++]; await p.evaluate(f => go(f), f);
      await p.screenshot({ path: `${C}/tmp/o/${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
  }));
  await b.close();
})();
