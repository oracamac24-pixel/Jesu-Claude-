"""python3 preparar.py plan.json CARPETA  -> recortes, fondo limpio, audio cortado y data.js. Ver plan-ejemplo.json."""
import cv2, glob, json, os, re, subprocess, sys, urllib.request, wave
import numpy as np, onnxruntime as ort
from concurrent.futures import ThreadPoolExecutor
P = json.load(open(sys.argv[1])); C = sys.argv[2]; AQ = os.path.dirname(os.path.abspath(__file__)); V = P['video']; SR = 48000
for d in ('j', 'p', 'fuentes'): os.makedirs(f'{C}/{d}', exist_ok=True)
for f in glob.glob(f'{C}/[jp]/*'): os.remove(f)
sys.path.insert(0, os.path.dirname(os.path.dirname(AQ))); import marca
marca.plantilla(f'{AQ}/escena.html', C); marca.letras(f'{C}/fuentes')
def bajar(u, f):
    if not os.path.exists(f):
        with urllib.request.urlopen(u, timeout=60) as r: x = r.read()
        open(f, 'wb').write(x)
bajar('https://huggingface.co/Xenova/modnet/resolve/main/onnx/model.onnx', f'{C}/modnet.onnx')
for k in ('logo', 'foto'):
    if P.get(k): cv2.imwrite(f'{C}/{k}.' + ('jpg' if k == 'logo' else 'png'), cv2.imread(P[k]))

pcm = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', V, '-ac', '2', '-ar', str(SR), '-f', 's16le', '-']), dtype='i2').reshape(-1, 2).astype('f4')
def silencios(a, b):
    t = subprocess.run(['ffmpeg', '-ss', str(a), '-t', str(b - a), '-i', V, '-af', f"silencedetect=n={P.get('umbral', '-30dB')}:d=0.19", '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [[a + float(x) + .05, a + float(y) - .05] for x, y in re.findall(r'silence_start: (-?[\d.]+).*?silence_end: ([\d.]+)', t, re.S) if float(x) > .05 and float(y) < b - a - .05]
seg, sal, n = [], [], 0
for i, s in enumerate(P['escenas']):
    a, b = s['desde'], s['hasta']; k = {'A1': 'E', 'A2': 'D', 'A3': 'C', 'A4': 'A', 'A5': 'B'}[s['tipo']]
    if k != 'A': b = a + round((b - a) * 30) / 30
    cu = s.get('cortes') or (silencios(a, b) if k == 'A' else []); partes, p = [], a
    for q in cu + [[b, b]]: partes.append([p, q[0]]); p = q[1]
    t0 = n / SR
    for u, v in partes:
        z = pcm[round(u * SR):round(v * SR)].copy(); r = np.linspace(0, 1, 480)[:, None]; z[:480] *= r; z[-480:] *= r[::-1]; sal.append(z); n += len(z)
    m = dict(k=k, id=f'{k}{i}_', s=a, e=b, t0=t0, t1=n / SR, parts=partes, cuts=cu, n=round((b - a) * 30), cartel=s.get('cartel', ''), muestra=bool(s.get('muestra')))
    if k == 'A': w = [float(np.abs(x).mean()) for x in np.array_split(pcm[round(a * SR):round(b * SR)], 96)]; m['wave'] = [x / (max(w) or 1) for x in w]
    if k == 'B': m['fondos'] = s.get('fondos') or [round((b - a) * x, 2) for x in (.1, .28, .47, .69)]; m['grande'] = s.get('grande')
    m['cambio'] = s.get('cambio', (a + b) / 2); m['llega'] = s['llega'] - a if 'llega' in s else None
    seg.append(m)
z = np.concatenate(sal).clip(-32767, 32767).astype('i2'); w = wave.open(f'{C}/a.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(z.tobytes()); w.close()

mapa = None
if P.get('mapa'):
    M = P['mapa']; open(f'{C}/package.json', 'w').write('{}'); subprocess.run(['npm', 'i', '--silent', '--no-save', 'world-atlas@2', 'topojson-client@3', 'd3-geo@3'], check=True, cwd=C)
    subprocess.run(['node', f'{AQ}/mapa.mjs', C, *map(str, M['origen'][1:] + M['destino'][1:])], check=True)
    mapa = json.load(open(f'{C}/map.json')) | dict(n1=M['origen'][0], n2=M['destino'][0], pie=M.get('pie', ''))

tomas = [(m['id'], m['s'], m['n'], m['k'] != 'A') for m in seg if m['k'] != 'E']
if any(m['k'] == 'C' for m in seg): tomas.append(('L', P['escucha'], 5, True))
esc = 'fps=30,scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos'
def sacar(t): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t[1]), '-i', V, '-frames:v', str(t[2]), '-vf', esc, '-q:v', '2', f'{C}/j/{t[0]}%03d.jpg'], check=True)
with ThreadPoolExecutor(4) as x: list(x.map(sacar, tomas))
o = ort.SessionOptions(); o.intra_op_num_threads = 1; red = ort.InferenceSession(f'{C}/modnet.onnx', o); ent = red.get_inputs()[0].name
y0, y1 = P.get('texto') or (0, 0)
def cuadro(f):
    im = cv2.imread(f); h, w = im.shape[:2]; g = im.max(2); ys = np.where(g[:, w // 2] > 40)[0]; xs = np.where(g[h // 3] > 40)[0]
    if len(xs) and len(ys) and xs[0] > w * .01 and ys[0] > h * .01: im = cv2.resize(im[ys[0] + 4:ys[-1] - 3, xs[0] + 4:xs[-1] - 3], (w, h), interpolation=cv2.INTER_CUBIC)  # marco negro
    x = cv2.resize(im, (384, 672))[:, :, ::-1].astype('f4') / 127.5 - 1
    m = cv2.resize(red.run(None, {ent: x.transpose(2, 0, 1)[None]})[0][0, 0], (w, h)).clip(0, 1); m = np.clip((m - .12) / .8, 0, 1)
    if y1: m[:int((y1 - (.03 if "/L" in f else 0)) * h)] = 0
    cv2.imwrite(f.replace('/j/', '/p/').replace('.jpg', '.png'), np.dstack([im, (m * 255).astype('u1')]), [cv2.IMWRITE_PNG_COMPRESSION, 2])
    malo = m > .04
    if y1:
        t = np.zeros((h, w), 'u1'); t[int(y0 * h):int(y1 * h)] = im[int(y0 * h):int(y1 * h), :, 1:].min(2) > 185; malo |= cv2.dilate(t, np.ones((21, 21))) > 0
    return cv2.resize(im, (540, 960)), cv2.resize(malo.astype('u1'), (540, 960)) > 0
fs = [f for t in tomas if t[3] for f in sorted(glob.glob(f'{C}/j/{t[0]}*.jpg'))]
with ThreadPoolExecutor(os.cpu_count()) as x: R = list(x.map(cuadro, fs))
if R:  # fondo sin la persona, sacado de la toma indicada (o de la primera): la cámara tiene que estar quieta ahí
    base = P.get('fondo_de'); ids = [i for i, f in enumerate(fs) if base is None or f'/{seg[base]["id"]}' in f] or range(len(fs))
    su = np.zeros((960, 540, 3)); pe = np.zeros((960, 540))
    for i in ids: im, mm = R[i]; su += im * (~mm)[..., None]; pe += ~mm
    F = (su / np.maximum(pe, 1)[..., None]).astype('f4'); no = pe < 3
    for y in range(960):
        xs = np.where(no[y])[0]
        if not len(xs): continue
        l, r = max(xs[0] - 6, 0), min(xs[-1] + 6, 539)
        if xs[-1] - xs[0] > 500: F[y] = F[y - 1]; continue
        izq = F[y, max(l - 8, 0):l + 1].mean(0) if l > 0 else F[y, r:r + 8].mean(0); der = F[y, r:r + 8].mean(0) if r < 532 else izq
        F[y, l:r + 1] = izq + (der - izq) * np.linspace(0, 1, r - l + 1)[:, None]
    F = cv2.GaussianBlur(cv2.resize(F, (1080, 1920), interpolation=cv2.INTER_CUBIC), (0, 0), 5); cv2.imwrite(f'{C}/fondo.jpg', F.clip(0, 255).astype('u1'), [1, 94])
X = dict(seg=seg, subs=P['subtitulos'], dur=n / SR, logo=bool(P.get('logo')), foto=bool(P.get('foto')))
if mapa: X['map'] = mapa
open(f'{C}/data.js', 'w').write('const X=' + json.dumps(X, ensure_ascii=False)); print('Listo', [(m['k'], round(m['t0'], 2), round(m['t1'], 2)) for m in seg])
