// node capturas.js CARPETA: pasa a imagen el gancho (cuadro por cuadro), los fondos, los textos y los elementos.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const C = path.resolve(process.argv[2]), T = C + '/tmp', J = JSON.parse(fs.readFileSync(T + '/capas.json'));
  const css = fs.readFileSync(T + '/css.html', 'utf8'), b = await chromium.launch(), url = p => 'file://' + p;
  const cua = process.argv[3] ? process.argv[3].split(',').map(Number).filter(n => n < J.gancho.fin) : [...Array(J.gancho.fin).keys()];
  await Promise.all([0, 1, 2, 3].map(async n => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }), t = `${C}/_${n}.html`;
    for (let i = n; i < J.imagenes.length; i += 4) {
      for (let v = 0; ; v++) { fs.writeFileSync(t, css + J.imagenes[i][1]); try { await p.goto(url(t)); break; } catch (e) { if (v > 3) throw e; await p.waitForTimeout(300); } }
      await p.evaluate(async () => {
        await document.fonts.ready;  // achica lo que no entra a lo ancho
        for (const e of document.querySelectorAll('.w,.sc')) { e.style.right = 'auto'; let z = parseFloat(getComputedStyle(e).fontSize); const r = document.createRange(); r.selectNodeContents(e); while (z > 30 && r.getBoundingClientRect().width > 930) e.style.fontSize = (z -= 4) + 'px'; }
      }); await p.screenshot({ path: J.imagenes[i][0], omitBackground: true });
    }
    fs.rmSync(t, { force: true });
    if (!cua.length) return;
    await p.goto(url(C + '/gancho.html'));
    await p.evaluate(async G => {
      await Promise.all([...document.fonts].map(f => f.load()));
      window.K = await Promise.all(G.fotos.map(async s => { const i = new Image; i.src = `fotos/${s}.jpg`; await i.decode(); return i; }));
    }, J.gancho);
    for (let i = n; i < cua.length; i += 4) {
      const f = cua[i];
      await p.evaluate(([G, f]) => { draw(G, f); fg.style.display = 'none'; }, [J.gancho, f]);
      // las fotos de fondo se pintan un instante despues: sin esta espera quedan huecos blancos
      await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 60)))));
      if (i < 4) await p.waitForTimeout(500);
      await p.screenshot({ path: `${T}/g${f}b.jpg`, quality: 95, type: 'jpeg' });
      await p.evaluate(() => { fg.style.display = ''; bg.innerHTML = ''; document.body.style.background = 'transparent'; });
      await p.screenshot({ path: `${T}/g${f}f.png`, omitBackground: true });
    }
  }));
  await b.close();
})();
