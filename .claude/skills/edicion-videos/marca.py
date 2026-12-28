"""Viste las plantillas con la marca cargada en marca/ (letras, colores y sonidos).
  python3 marca.py            revisa qué falta
  python3 marca.py muestra    además arma marca/muestra.jpg con letras y colores"""
import glob, io, json, os, re, shutil, subprocess, sys, tarfile, urllib.request
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); M = f'{AQUI}/marca'
# letra libre de reemplazo para cada papel, mientras no esté la propia
LIBRES = {'principal': ('inter', '800-normal'), 'elegante': ('instrument-serif', '400-italic'), 'manuscrita': ('dancing-script', '700-normal'), 'nota': ('kalam', '700-normal')}
SONIDOS = {'pop': .18, 'click': .18, 'foto': .22, 'swoosh': .7, 'tipeo': 99}  # duración máxima que se usa, en segundos
marca = json.load(open(f'{M}/marca.json', encoding='utf8'))
def _rgb(h):
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', h or ''): sys.exit(f'Color mal escrito en marca.json: {h!r}. Tiene que ser como #1A2B3C')
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def _mez(a, b, k): return '#' + ''.join(f'{round(x):02x}' for x in _rgb(a) * (1 - k) + _rgb(b) * k)
_c = marca['colores']; ac, fu, os_ = _c['acento'], _c['fuerte'], _c['oscuro']; [_rgb(x) for x in (ac, fu, os_)]
COLORES = {'__ACENTO_CLARO__': _mez(ac, '#ffffff', .6), '__ACENTO_OSCURO__': _mez(ac, '#000000', .1), '__ACENTO_LINEA__': _mez(ac, '#000000', .25), '__ACENTO__': ac,
           '__FUERTE_CLARO__': _mez(fu, '#ffffff', .25), '__FUERTE_OSCURO__': _mez(fu, '#000000', .45), '__FUERTE__': fu, '__OSCURO__': os_}
def vestir(texto):
    for k, v in COLORES.items(): texto = texto.replace(k, v)
    return texto
def plantilla(origen, carpeta):
    """Copia un HTML a la carpeta de trabajo, ya con los colores de la marca."""
    with open(f'{carpeta}/{os.path.basename(origen)}', 'w', encoding='utf8') as f: f.write(vestir(open(origen, encoding='utf8').read()))
def _propia(rol): return next((f for f in sorted(glob.glob(f'{M}/letras/{rol}.*')) if f.lower().endswith(('.ttf', '.otf', '.woff', '.woff2'))), None)
def letras(destino):
    os.makedirs(destino, exist_ok=True)
    for rol, (paq, var) in LIBRES.items():
        d = f'{destino}/{rol}.ttf'; f = _propia(rol)  # el navegador reconoce el formato aunque la extensión sea otra
        if f: shutil.copy(f, d); continue
        print(f'AVISO: falta marca/letras/{rol}. Uso una letra libre de prueba ({paq}).'); lib = f'{destino}/.{paq}'
        if not os.path.exists(lib):
            with urllib.request.urlopen(f'https://registry.npmjs.org/@fontsource/{paq}/latest', timeout=30) as r: u = json.load(r)['dist']['tarball']
            with urllib.request.urlopen(u, timeout=60) as r: z = tarfile.open(fileobj=io.BytesIO(r.read()))
            open(lib, 'wb').write(z.extractfile(f'package/files/{paq}-latin-{var}.woff2').read())
        shutil.copy(lib, d)
def _archivo(rol): return next((f for f in sorted(glob.glob(f'{M}/sonidos/{rol}.*')) if f.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg', '.aif', '.aiff'))), None)
def sonido(rol, SR=48000):
    """Devuelve (audio, golpe): sin el silencio del comienzo, a volumen parejo, y en qué segundo está el golpe. None si falta."""
    f = _archivo(rol)
    if not f: print(f'AVISO: falta marca/sonidos/{rol}. Esos cambios quedan sin sonido.'); return None
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, 'f4').reshape(-1, 2).copy(); k = SR // 200
    if len(x) < k or np.abs(x).max() < 1e-4: print(f'AVISO: marca/sonidos/{rol} está mudo.'); return None
    x /= np.abs(x).max(); env = np.abs(x[:len(x) // k * k]).max(1).reshape(-1, k).max(1)
    i = max(0, int(np.argmax(env > .08)) - 1); fin = i + int(SONIDOS[rol] * 200); e = env[i:fin]
    # en un swoosh el golpe es el punto más fuerte; en el resto, el ataque
    g = int(np.argmax(np.convolve(e, np.ones(9) / 9, 'same'))) if rol == 'swoosh' else int(np.argmax(e > .5 * e.max()))
    y = x[i * k:fin * k].copy(); y /= np.abs(y).max(); n = min(240, len(y) // 4); y[:n] *= np.linspace(0, 1, n, dtype='f4')[:, None]; y[-n:] *= np.linspace(1, 0, n, dtype='f4')[:, None]
    return y * marca.get('volumen', {}).get(rol, 1), g * k / SR
def _lum(h): v = _rgb(h) / 255; v = np.where(v <= .03928, v / 12.92, ((v + .055) / 1.055) ** 2.4); return float(v @ [.2126, .7152, .0722])
def contraste(a, b): x, y = sorted((_lum(a), _lum(b))); return (y + .05) / (x + .05)
if __name__ == '__main__':
    for r in LIBRES: print(f'letra  {r:11}', os.path.basename(_propia(r) or '') or 'FALTA (se usa una libre)')
    for r in SONIDOS: print(f'sonido {r:11}', os.path.basename(_archivo(r) or '') or 'FALTA (queda mudo)')
    for a, b in (('acento', 'oscuro'), ('acento', 'fuerte')):
        q = contraste(_c[a], _c[b]); print(f'color  {a} sobre {b}: {q:.1f}', 'bien' if q >= 4.5 else 'POCO CONTRASTE, no se va a leer: elegir uno más claro o más oscuro')
    if sys.argv[1:] == ['muestra']:
        t = f'{M}/.prueba'; letras(t)
        css = ''.join(f'@font-face{{font-family:{r};src:url({r}.ttf)}}' for r in LIBRES)
        filas = ''.join(f'<p style="font:90px/1.25 {r}">Así se ve tu video 123</p><small>{r} &nbsp; signos: <span style="font:44px {r}">¿? ¡! á é í ó ú ñ &amp; +</span></small>' for r in LIBRES)
        cols = ''.join(f'<div style="background:{v};color:{"#fff" if _lum(v) < .3 else "#000"}">{n}<br>{v}</div>' for n, v in _c.items())
        open(f'{t}/m.html', 'w', encoding='utf8').write(f'<meta charset=utf8><style>{css}body{{margin:50px;width:1100px;font:26px sans-serif}}p{{margin:22px 0 0}}small{{color:#666;font-size:24px}}section{{display:flex;gap:16px;margin-top:40px}}section div{{flex:1;padding:40px 20px;border-radius:20px}}</style>{filas}<section>{cols}</section>')
        js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:1200,height:900}}}});await p.goto('file://{t}/m.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{M}/muestra.jpg',type:'jpeg',fullPage:true}});await b.close()}})()"
        npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
        subprocess.run(['node', '-e', js], check=True, env={**os.environ, 'NODE_PATH': os.environ.get('NODE_PATH', npm)}); shutil.rmtree(t); print(f'{M}/muestra.jpg')
