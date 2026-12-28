"""Serie de combinaciones. Uso:
  python3 serie.py plan.json CARPETA                 video completo
  python3 serie.py plan.json CARPETA cuadros 20 190  hoja con esos cuadros, para revisar
CARPETA lleva: voz.mp4 (ya cortado, 1080x1920, 30 fps), palabras.json ([[desde, hasta, palabra]...]),
fotos/*.jpg. Letras, colores y sonidos salen de marca/."""
import json, os, subprocess, sys, unicodedata, urllib.request
import cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(os.path.dirname(A))); import marca as MA
P = json.load(open(sys.argv[1])); C = os.path.abspath(sys.argv[2]); TMP = C + '/tmp'
FPS = 30; F = lambda t: round(t * FPS); VOZ = C + '/voz.mp4'
_c = cv2.VideoCapture(VOZ); N = int(_c.get(7)); T = N / FPS
K = P['color']; G = P['gancho']; GF = F(G['fin']); BL = '#fff'

# ---------- 1. materiales ----------
def bajar():
    for d in ('fuentes', 'fotos', 'tmp'): os.makedirs(f'{C}/{d}', exist_ok=True)
    m = C + '/modnet.onnx'
    if not os.path.exists(m):
        with urllib.request.urlopen('https://huggingface.co/Xenova/modnet/resolve/main/onnx/model.onnx', timeout=60) as r: open(m, 'wb').write(r.read())
    MA.letras(C + '/fuentes'); MA.plantilla(A + '/gancho.html', C)
    falta = [x for x in ('palabras.json', 'voz.mp4') if not os.path.exists(f'{C}/{x}')]
    if falta: sys.exit('Faltan en la carpeta: ' + ', '.join(falta))
    # pedazos de collage para el muro del comienzo (sin las muestras de color): nombre: [foto, x, y, ancho, alto] sobre la foto entera llevada a 1080x1920
    for n, (f, x, y, w, h) in P.get('recortes', {}).items():
        im = cv2.imread(f'{C}/fotos/{f}.jpg'); sx, sy = im.shape[1] / 1080, im.shape[0] / 1920
        cv2.imwrite(f'{C}/fotos/{n}.jpg', im[int(y * sy):int((y + h) * sy), int(x * sx):int((x + w) * sx)], [1, 95])

# ---------- 2. palabras, escenas y elementos ----------
plano = lambda x: ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if unicodedata.category(c) != 'Mn')
foto = lambda n, x, y, w, h, pos='50% 40%': f'<div class=c style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(fotos/{n}.jpg);background-position:{pos}"></div>'
# luminosidad del color, para que la letra de encima se lea
_l = lambda h: sum(int(h[i:i + 2], 16) * k for i, k in ((1, .3), (3, .59), (5, .11)))
chip = lambda x, y, c, n, cl='': f'<div class="chip {cl}" style="left:{x}px;top:{y}px"><i style="background:{c}"></i>{n}</div>'
punto = lambda c: f'<u style="background:{c}"></u>'
marca = lambda c: f'<svg width=46 height=56 viewBox="0 0 46 56"><path d="M5 4h36v47L23 38 5 51z" fill="{c}" stroke="#2e2e2e" stroke-width=5 stroke-linejoin=round /></svg>'
def fila(l, y, h, anchos):
    n = len(l); w = anchos[n]; x0 = (1080 - n * w - (n - 1) * 22) / 2
    return [foto(p, x0 + i * (w + 22), y, w, h) for i, p in enumerate(l)]

def palabras(escenas):
    fix = {int(k): v for k, v in P.get('correcciones', {}).items()}
    man, cur_ = {plano(x) for x in P.get('manuscritas', [])}, {plano(x) for x in P.get('cursivas', [])}
    man.add(plano(K['nombre'])); gr = []; cur = None
    for i, (a, b, x) in enumerate(json.load(open(C + '/palabras.json'))):
        x = fix.get(i, x).strip('.,¿?¡!')
        if not x:
            if cur: cur[1] = b
            continue
        k = plano(x); esp = k in man or k in cur_; clave = esp or len(x) > 7
        # las palabras muy cortas se juntan con la vecina, si no hay pausa
        if cur and len(cur[2]) <= 2 and a - cur[1] < .12 and not esp: cur[1] = b; cur[2] += ' ' + x; cur[3] = clave
        elif cur and not cur[3] and not clave and a - cur[1] < .12 and len(cur[2]) + len(x) < 11 and cur[1] - cur[0] < .3: cur[1] = b; cur[2] += ' ' + x
        else: cur = [a, b, x, clave]; gr.append(cur)
    for g in gr:  # el texto cambia junto con la toma
        for q in sorted({e['t'] for e in escenas} | set(P.get('cortes', []))):
            if 0 < q - g[0] < .4 and g[1] > q and g[1] - q > q - g[0]: g[0] = q
    for g, n in zip(gr, gr[1:]): g[1] = n[0] if n[0] - g[1] < .35 else g[1] + .15
    gr[-1][1] = T
    return gr, man, cur_

def armar():
    esc = sorted([{'t': 0, 'modo': 'gancho'}] + P['escenas'], key=lambda e: e['t'])
    for e, s in zip(esc, esc[1:] + [{'t': T}]): e['fin'] = s['t']
    gr, man, cur_ = palabras(esc); EL = []; EV = []; MU = K['muestra']
    el = lambda h, a, b, an='pop': EL.append(dict(h=h, a=F(a), b=F(b), an=an))
    son = lambda n, a, v=1: EV.append((n, F(a) + 1, v))
    pill = lambda h, a, b: el(f'<div class=pw style="top:1225px"><div class=pill>{h}</div></div>', a, b)
    son('pop', G['combinar']); son('pop', G['colores'], 1.1)
    # pedido de guardado
    g = P['guardar']; pill(marca('none') + 'Guardar', g['boton'], g['guardado']); pill(marca(MA.COLORES['__ACENTO__']) + 'Guardado', g['guardado'], g['fin'])
    son('pop', g['boton'], .7); son('click', g['guardado'])
    letras = g['texto']; tec = [round((g['desde'] + i * .075) * FPS) / FPS for i in range(len(letras) + 1)]
    for e in P['elementos']:
        a, b, t = e['de'], e['a'], e['tipo']
        if t == 'etiqueta': el(f'<div class=tag>{e["texto"]}</div>', a, b, 'no')
        if t == 'pastilla': pill(e['texto'] + ''.join(map(punto, e.get('puntos', []))), a, b); son('pop', a)
        if t == 'combinacion':  # sin nombrar el color: lo revela el collage
            pill(f'<b>{e["numero"]}</b>{punto(MU)}{K["nombre"]} + ?', a, b); son('pop', a)
        if t == 'incognitas':  # una tarjeta con "?" por combinacion
            for i, x in enumerate(e['entradas']):
                el(chip(540 - (215 * len(e['entradas']) - 15) / 2 + 215 * i, 1230, MU, f'{P.get("rotulo", "Opción")} {i + 1}', 'q').replace('></i>', '>?</i>'), x, b); son('pop', x, .85)
        if t == 'fotos':
            n = len(e['fotos']); en = e.get('entradas') or [a + i * .13 for i in range(n)]
            for h, x in zip(fila(e['fotos'], 1235, 340, {1: 470, 2: 415, 3: 290}), en): el(h, x, b)
            for x in en if e.get('entradas') else en[:1]: son('foto', x)
        if t == 'muestras':
            m = e['colores']; x0 = 540 - (220 * len(m) - 20) / 2
            for i, (n, c) in enumerate(m):
                x = a + i * .15; el(chip(e.get('x', x0) + 220 * i, e.get('y', 1230), c, n), x, b); son('pop', x, .8)
        if t == 'puntos':
            for i, c in enumerate(e['colores']): el(f'<div class=bol style="left:{605 - 65 * len(e["colores"]) - 52 - 13 + 130 * i}px;top:1230px;background:{c}"></div>', a + i * .1, b); son('pop', a + i * .1, .5)
        if t == 'comentario':
            n = len(e['texto'])
            for i in range(n + 1): el(f'<div class=com><b></b>{e["texto"][:i]}<span>|</span></div>', a + i * .1, a + (i + 1) * .1 if i < n else b, 'no' if i else 'pop')
            son('pop', a, .8); son('click', a + n * .1 + .2)
    # escenas
    co = [e for e in esc if e['modo'] == 'collage']
    for e in esc:
        e['bg'] = e['top'] = ''
        if e['modo'] == 'foto': e['bg'] = foto(e['foto'], 0, 0, 1080, 1920, e.get('pos', '50% 50%')); son('foto', e['t'] - 1 / FPS)
        if e['modo'] == 'collage':
            if isinstance(e['foto'], list):  # cuatro fotos sueltas: se arma el collage
                pos = e.get('pos', ['50% 40%'] * 4)
                e['bg'] = ''.join(foto(f, 540 * (i % 2), 960 * (i // 2), 540, 960, pos[i]) for i, f in enumerate(e['foto'])) + chip(270, 790, MU, K['nombre'].capitalize(), 'k') + chip(550, 860, e['muestra'][1], e['muestra'][0], 'k')
                e['x'], e['y'] = [0, 540, 1080], [0, 960, 1920]
            else:
                e['bg'] = foto(e['foto'], 0, 0, 1080, 1920, '50% 50%'); c = P.get('collages', {}).get(e['foto'], {'x': [0, 540, 1080], 'y': [0, 960, 1920]}); e['x'], e['y'] = c['x'], c['y']
        if e['modo'] == 'color':  # revelacion del color del episodio
            e['bg'] = f'<div class=b style="background:{K["fondo"]}"></div>' + ''.join(fila(e['fotos'], 500, 350, {1: 400, 2: 415, 3: 290}))
            e['top'] = f'<div class=sc style="top:215px;font-size:{min(300, 2100 // len(K["nombre"]))}px">{K["nombre"]}</div>'; son('swoosh', e['t'] + 1 / FPS)
    # el swoosh cansa si se repite: solo en la revelacion y en el primer y el ultimo collage
    for e in {id(x): x for x in co[:1] + co[-1:]}.values(): son('swoosh', e['t'] + 2 / FPS, .9)
    def palabra(g, m, col):
        x = g[2]; k = plano(x).split()[-1]; y = {'foto': 330, 'collage': 250}.get(m, 350)
        cl, s = ('s', 170) if k in man else ('i', 150) if k in cur_ else ('n', 104)
        if m != 'camara': s = int(s * 1.12)
        if len(x) > 11: s = int(s * .86)
        return f'<div class="w {cl}" style="top:{y - 120}px;font-size:{s}px;color:{col}">{x}</div>'
    r = lambda t: round(t * FPS) / FPS
    br = sorted({0, T} | {r(e['t']) for e in esc} | {r(x) for q in gr for x in q[:2]} | set(tec) | {r(g['fin_texto'])}); est = []
    SO = {'collage': 'linear-gradient(#0000 40px,#0008 190px,#0008 310px,#0000 470px)', 'foto': 'linear-gradient(#0000 90px,#0007 270px,#0007 400px,#0000 600px)'}
    for a, b in zip(br, [x for x in br if x < T + 1e-6][1:]):
        if round((b - a) * FPS) < 1: continue
        m = (a + b) / 2; e = [q for q in esc if r(q['t']) <= m][-1]; mo = e['modo']; fg = e['top']
        if mo in SO: fg = f'<div class=b style="background:{SO[mo]}"></div>' + fg
        q = [q for q in gr if r(q[0]) <= m < r(q[1])]
        if mo == 'gancho': fg = ''
        elif m < g['fin_texto']: fg += f'<div class=sc style="top:230px;font-size:150px">{letras[:sum(m >= t for t in tec)]}</div>'
        elif q and mo != 'color': fg += palabra(q[-1], mo, e.get('letra', BL if mo != 'camara' else K['claro']))
        est.append(dict(sa=F(e['t']), sb=F(e['fin']), a=round(a * FPS), b=round(b * FPS), modo=mo, bg=e['bg'], fg=fg, x=e.get('x'), y=e.get('y')))
    css = '<meta charset=utf8><style>@font-face{font-family:B;src:url(fuentes/principal.ttf)}@font-face{font-family:C;src:url(fuentes/manuscrita.ttf)}@font-face{font-family:I;src:url(fuentes/elegante.ttf)}body{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative}body>*{position:absolute;box-sizing:border-box}.b{inset:0}.c{background-size:cover}.chip{background:#fff;width:200px;padding:9px 9px 14px;text-align:center;font:30px B;letter-spacing:.03em;color:#2e2e2e}.chip i{display:block;height:88px;margin-bottom:12px}.chip.q i{display:flex;align-items:center;justify-content:center;font:normal 78px B;color:MUEQ}.chip.k{width:260px;font-size:36px;padding:12px 12px 20px}.chip.k i{height:230px;margin-bottom:16px}.pw{left:0;width:1080px;display:flex;justify-content:center}.pill{background:#fff;height:124px;border-radius:60px;padding:0 46px;display:flex;align-items:center;gap:22px;font:54px B;letter-spacing:.02em;color:#2e2e2e;white-space:nowrap}.pill b{font-weight:400;color:MUEN;background:MUE;border-radius:40px;padding:10px 22px;margin-left:-24px}.pill u{width:46px;height:46px;border-radius:50%;box-sizing:border-box;border:2px solid #0002}.bol{width:104px;height:104px;border-radius:50%;border:7px solid #fff}.w{left:0;width:1080px;height:240px;display:flex;align-items:center;justify-content:center;white-space:nowrap}.n{font-family:B;letter-spacing:.02em}.s{font-family:C}.i{font-family:I;font-style:italic}.sc{left:0;width:1080px;text-align:center;color:#fff;font-family:C;line-height:1;white-space:pre}.tag{left:0;width:1080px;top:215px;text-align:center;font:46px B;letter-spacing:.05em;color:#fff}.com{left:290px;top:1200px;width:500px;height:120px;border-radius:60px;background:#fff;font:52px B;letter-spacing:.03em;display:flex;align-items:center;padding-left:26px;color:#2e2e2e}.com b{width:72px;height:72px;border-radius:50%;background:MUE;margin-right:24px}.com span{color:FON;margin-left:4px}</style>'
    open(TMP + '/css.html', 'w').write(css.replace('MUEQ', '#fff' if _l(MU) < 215 else '#2e2e2e').replace('MUEN', '#fff' if _l(MU) < 130 else '#2e2e2e').replace('MUE', MU).replace('FON', K['fondo']))
    im = {}
    def img(h): return im.setdefault(h, f'{TMP}/i{len(im)}.png') if h else None
    for e in est: e['bg'], e['fg'] = img(e['bg']), img(e['fg'])
    for e in EL: e['f'] = img(e.pop('h'))
    json.dump(dict(estados=est, elementos=EL, imagenes=[[f, h] for h, f in im.items()], sonidos=EV,
                   gancho=dict(lineas=G['lineas'], fotos=G['fotos'], color=G.get('color', K['muestra']), w1=F(G['combinar']), w2=F(G['colores']), fin=GF)), open(TMP + '/capas.json', 'w'))

# ---------- 3. composicion ----------
def composicion():
    import onnxruntime as ort
    J = json.load(open(TMP + '/capas.json')); E, EL = J['estados'], J['elementos']
    o = ort.SessionOptions(); o.intra_op_num_threads = 1; red = ort.InferenceSession(C + '/modnet.onnx', o, providers=['CPUExecutionProvider']); ent = red.get_inputs()[0].name
    cache, ec, pv, Q = {}, {}, [None, -9], P.get('quitar')
    def leer(f):
        if f not in cache:
            if len(cache) > 6: cache.clear()
            i = cv2.imread(f, -1); cache[f] = (i[:, :, :3].astype('f'), (i[:, :, 3:] / 255).astype('f'))
        return cache[f]
    def quita(m, n):
        """Saca del recorte un objeto oscuro de la pared pegado al pelo (a la derecha de la cara)."""
        if not Q or not F(Q['de']) <= n < F(Q['a']): return m
        X, Y = Q['x'], Q['y']; a = m[:, :, 0]; i = X - 177
        def borde(y): z = np.where(a[y, i:X + 163] < .5)[0]; return i + (z[0] if len(z) else 340)
        x0 = np.median([borde(y) for y in range(Y - 25, Y - 7, 3)]); xa = np.median([borde(y) for y in range(Y - 73, Y - 53, 3)]); y1 = Y + 387
        for y in range(Y + 67, Y + 387, 6):
            if min(borde(y), borde(y + 8), borde(y + 16)) > X + 7: y1 = y; break
        if x0 > X - 6: return m
        p = np.array([x0, xa, y1], 'f')
        if pv[1] == n - 1: p = .75 * pv[0] + .25 * p
        pv[0], pv[1] = p, n; x0, xa, y1 = p; h = y1 - Y + 14; s = np.clip((x0 - xa) / 48, .2, 1.2)
        ys = np.arange(Y - 14, int(y1)); t = (ys - Y + 14) / max(1, h); cx = min(x0 + s * h * .5, X + 4)
        c = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * (X + 5); xs = np.arange(i, X + 9)[None]
        m[Y - 14:int(y1), i:X + 9, 0] *= np.clip((c[:, None] - xs) / 6 + .5, 0, 1).astype('f')
        yt = np.arange(Y - 74, Y - 14); tt = (Y - 14 - yt) / 60; ct = x0 - (Y - 14 - yt) * s + 45 * tt
        m[Y - 74:Y - 14, i:X + 9, 0] *= np.clip((ct[:, None] - xs) / (6 + 40 * tt[:, None]) + .5, 0, 1).astype('f')
        return m
    def mate(fr, n):
        x = cv2.resize(fr, (512, 896), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype('f') / 127.5 - 1
        m = red.run(None, {ent: x.transpose(2, 0, 1)[None]})[0][0, 0]
        return quita(np.clip((cv2.resize(m, (1080, 1920)) - .12) / .8, 0, 1)[:, :, None].copy(), n)
    def elem(f):
        if f not in ec:
            i = cv2.imread(f, -1); ys, xs = np.where(i[:, :, 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            i = i[y0:y1, x0:x1].astype('f'); a = i[:, :, 3:] / 255; ec[f] = (np.dstack([i[:, :, :3] * a, a]), (x0 + x1) / 2, (y0 + y1) / 2)
        return ec[f]
    def zoom(im, z, cy=.5):
        h, w = im.shape[:2]; return cv2.warpAffine(im, np.array([[z, 0, w / 2 * (1 - z)], [0, z, h * cy * (1 - z)]], 'f'), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def back(t): t = min(1, max(0, t)) - 1; return 1 + 2.4 * t ** 3 + 1.4 * t ** 2
    def pegar(fr, e, n):
        im, cx, cy = elem(e['f']); k = n - e['a']; s = q = 1
        if e['an'] == 'pop': s = .55 + .45 * back((k + 1) / 7); q = min(1, (k + 1) / 3)
        h, w = im.shape[:2]; W = int(w * max(s, 1) * 1.1) + 4; H = int(h * max(s, 1) * 1.1) + 4; x0 = int(round(cx - W / 2)); y0 = int(round(cy - H / 2))
        p = cv2.warpAffine(im, np.array([[s, 0, cx - x0 - s * w / 2], [0, s, cy - y0 - s * h / 2]], 'f'), (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR) * q
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(1080, x0 + W), min(1920, y0 + H); p = p[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - p[:, :, 3:]) + p[:, :, :3]
    def gancho(fr, n):
        b = cv2.imread(f'{TMP}/g{n}b.jpg').astype('f'); t = cv2.imread(f'{TMP}/g{n}f.png', -1).astype('f'); m = mate(fr, n)[:, :, 0]; d = G.get('bajar', 440)
        s = cv2.dilate((cv2.GaussianBlur(m, (0, 0), 5) > .35).astype('f'), cv2.getStructuringElement(2, (19, 19)))  # borde blanco de sticker
        s = np.clip((cv2.GaussianBlur(s, (0, 0), 4) - .35) / .3, 0, 1)[:-d, :, None]; b[d:] = b[d:] * (1 - s) + 255 * s
        m = m[:-d, :, None]; b[d:] = b[d:] * (1 - m) + fr[:-d].astype('f') * m; a = t[:, :, 3:] / 255
        return np.clip(b * (1 - a) + t[:, :, :3] * a, 0, 255).astype('u1')
    def cuadro(fr, n):
        if n < GF: return gancho(fr, n)
        e = next(e for e in E if e['a'] <= n < e['b']); k = n - e['sa']; ori = fr
        if e['modo'] == 'foto': fr = zoom(leer(e['bg'])[0], 1.02 + .05 * k / max(1, e['sb'] - e['sa']) + .16 * (1 - min(1, k / 6)) ** 2, .4)
        elif e['modo'] == 'collage':  # el collage entra foto por foto y despues aparece la persona adelante
            CX, CY = e['x'], e['y']; nx, ny = len(CX) - 1, len(CY) - 1; im = zoom(leer(e['bg'])[0], 1.02 + .035 * k / max(1, e['sb'] - e['sa'])); st = 12.4 / (nx * ny)
            if k < 17:
                fr = fr.astype('f').copy()
                for i in range(nx * ny):
                    q = k - i * st
                    if q < 0: continue
                    x0, x1, y0, y1 = CX[i % nx], CX[i % nx + 1], CY[i // nx], CY[i // nx + 1]; s = .6 + .4 * back((q + 1) / 5) if q < 5 else 1
                    if s >= 1: fr[y0:y1, x0:x1] = im[y0:y1, x0:x1]
                    else:
                        w, h = int((x1 - x0) * s), int((y1 - y0) * s); X, Y = (x0 + x1 - w) // 2, (y0 + y1 - h) // 2
                        fr[Y:Y + h, X:X + w] = cv2.resize(im[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA)
            else: fr = im
            if k >= 9:
                t = 1 - (1 - min(1, (k - 8) / 9)) ** 3; up = int(210 * t); d = 400 + int(1300 * (1 - t))
                if up: fr = cv2.copyMakeBorder(fr[up:].astype('f'), 0, up, 0, 0, cv2.BORDER_REFLECT)
                fr = fr.astype('f').copy(); m = mate(ori, n); fr[d:] = fr[d:] * (1 - m[:-d]) + ori[:-d] * m[:-d]
        elif e['modo'] == 'color':
            m = mate(ori, n); fr = zoom(leer(e['bg'])[0], 1 + .12 * (1 - min(1, k / 6)) ** 2); fr[400:] = fr[400:] * (1 - m[:-400]) + ori[:-400] * m[:-400]
        else:
            prev = [q for q in E if q['b'] <= e['sa']]
            if k < 6 and prev and prev[-1]['modo'] != 'camara': fr = zoom(fr, 1 + .1 * (1 - k / 6) ** 2, .35)
        fr = fr.astype('f')
        for q in EL:
            if q['a'] <= n < q['b']: pegar(fr, q, n)
        if e['fg']: c, a = leer(e['fg']); fr = fr * (1 - a) + c * a
        return np.clip(fr, 0, 255).astype('u1')
    return cuadro

def tramo(a, b, sal):
    cu = composicion()
    r = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{a / FPS:.5f}', '-i', VOZ, '-frames:v', str(b - a), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    w = subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -threads 1 -crf 17 -pix_fmt yuv420p'.split() + [sal], stdin=subprocess.PIPE)
    for n in range(a, b): w.stdin.write(cu(np.frombuffer(r.stdout.read(1080 * 1920 * 3), 'u1').reshape(1920, 1080, 3), n).tobytes())
    w.stdin.close(); sys.exit(w.wait())

def render():
    # tramos cortados justo en cambios de toma, tantos a la vez como nucleos
    ini = sorted({F(e['t']) for e in P['escenas']} | {F(t) for t in P.get('cortes', [])} | {GF}); br = [0]
    for i, x in enumerate(ini):
        if x - br[-1] >= 45 and N - x >= 30: br.append(x)
    br.append(N); cola = [(a, b, f'{TMP}/p{a:05d}.mp4') for a, b in zip(br, br[1:])]; pl = [c[2] for c in cola]; act = []
    cola.sort(key=lambda c: c[1] - c[0])
    while cola or act:
        while cola and len(act) < (os.cpu_count() or 2): a, b, s = cola.pop(); act.append(subprocess.Popen([sys.executable, __file__, sys.argv[1], C, 'tramo', str(a), str(b), s]))
        p = act.pop(0)
        try: p.wait(.3)
        except subprocess.TimeoutExpired: act.append(p); continue
        if p.returncode: [q.kill() for q in act]; sys.exit('Fallo un tramo')
    open(TMP + '/lista.txt', 'w').writelines(f"file '{p}'\n" for p in pl)

# ---------- 4. sonidos y salida ----------
def salida():
    SR = 48000; J = json.load(open(TMP + '/capas.json')); mez = np.zeros((int(T * SR), 2), 'f'); S = {}
    def poner(x, i, v):
        x = x[max(0, -i):]; i = max(0, i); m = min(len(x), len(mez) - i)
        if m > 0: mez[i:i + m] += x[:m] * v
    for n, vol in {'pop': .24, 'click': .3, 'foto': .42, 'swoosh': .15, 'tipeo': .2}.items():
        z = MA.sonido(n)
        if z: S[n] = (*z, vol)
    for n, f, v in J['sonidos']:
        if n in S: x, g, vol = S[n]; poner(x, int((f / FPS - g) * SR), vol * v)
    if 'tipeo' in S:
        x, _, vol = S['tipeo']; g = P['guardar']; poner(x[:int(len(g['texto']) * .076 * SR)], int(g['desde'] * SR), vol)
        for e in P['elementos']:
            if e['tipo'] == 'comentario': poner(x[int(.2 * SR):int((.25 + .1 * len(e['texto'])) * SR)], int((e['de'] + .05) * SR), vol * .9)
    subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -c:a pcm_f32le'.split() + [TMP + '/efectos.wav'], input=mez.tobytes(), check=True)
    fil = '[1:a]aresample=48000,aformat=channel_layouts=stereo,apad[v];[v][2:a]amix=2:duration=longest:normalize=0,alimiter=limit=0.84:level=0,aresample=48000,asetpts=N/SR/TB,asplit[a][b];[0:v]split[x][y];[y]scale=720:-2[z]'
    com = f'-r 30 -c:v libx264 -preset veryfast -pix_fmt yuv420p -c:a aac -ar 48000 -t {T:.4f} -movflags +faststart'.split()
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', TMP + '/lista.txt', '-i', VOZ, '-i', TMP + '/efectos.wav', '-filter_complex', fil,
                    '-map', '[x]', '-map', '[a]', *com, '-crf', '18', '-maxrate', '13M', '-bufsize', '26M', '-b:a', '192k', C + '/final.mp4',
                    '-map', '[z]', '-map', '[b]', *com, '-crf', '23', '-b:a', '160k', C + '/vista-previa.mp4'], check=True)

if __name__ == '__main__':
    mod = sys.argv[3] if len(sys.argv) > 3 else ''
    if mod == 'tramo': tramo(int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    bajar(); armar(); cu = [int(x) for x in sys.argv[4:]] if mod == 'cuadros' else []
    npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
    subprocess.run(['node', A + '/capturas.js', C] + ([','.join(map(str, cu))] if cu else []), check=True, env={**os.environ, 'NODE_PATH': npm})
    if cu:
        f = composicion(); ims = []
        for n in cu: _c.set(1, n); ims.append(cv2.resize(f(_c.read()[1], n), (360, 640), interpolation=cv2.INTER_AREA))
        while len(ims) % 6: ims.append(np.full((640, 360, 3), 255, 'u1'))
        cv2.imwrite(C + '/cuadros.jpg', np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]), [1, 92]); print(C + '/cuadros.jpg')
    else: render(); salida(); print(C + '/final.mp4', C + '/vista-previa.mp4')
