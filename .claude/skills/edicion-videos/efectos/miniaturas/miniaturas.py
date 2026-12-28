"""python3 miniaturas.py plan.json CARPETA -> CARPETA/miniatura-1.jpg, 2 y 3 (1920x1080). Ver plan-ejemplo.json."""
import cv2, json, os, subprocess, sys, urllib.request
import numpy as np, onnxruntime as ort
P = json.load(open(sys.argv[1])); C = sys.argv[2]; AQ = os.path.dirname(os.path.abspath(__file__)); os.makedirs(C, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.dirname(AQ))); import marca
marca.plantilla(f'{AQ}/plantilla.html', C); marca.letras(C)
def bajar(u, f):
    if not os.path.exists(f):
        with urllib.request.urlopen(u, timeout=60) as r: x = r.read()
        open(f, 'wb').write(x)
bajar('https://huggingface.co/Xenova/modnet/resolve/main/onnx/model.onnx', f'{C}/modnet.onnx')
red = ort.InferenceSession(f'{C}/modnet.onnx'); ent = red.get_inputs()[0].name
def leer(o):
    if isinstance(o, str): im = cv2.imread(o)
    else:
        f = f'{C}/cuadro.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(o[1]), '-i', o[0], '-frames:v', '1', f], check=True); im = cv2.imread(f)
    if im is None: sys.exit(f'No se pudo leer {o}')
    return im
def recorte(im):
    h, w = im.shape[:2]; k = 512 / min(h, w); t = (max(32, round(w * k / 32) * 32), max(32, round(h * k / 32) * 32))
    x = cv2.resize(im, t, interpolation=cv2.INTER_AREA)[:, :, ::-1].astype('f4') / 127.5 - 1
    m = cv2.resize(red.run(None, {ent: x.transpose(2, 0, 1)[None]})[0][0, 0], (w, h)); return np.clip((m - .12) / .8, 0, 1)
def yo(im, corte):
    h, w = im.shape[:2]; m = recorte(im); m[:int(corte * h)] = 0
    ys, xs = np.where(m > .5); top = ys.min(); fila = np.where(m[min(top + int(w * .3), h - 1)] > .5)[0]
    # encuadre fijo: cabeza al 26% del alto y ancho según el ancho del pelo a la altura de los ojos
    a = (fila[-1] - fila[0]) / .5; cx = (fila[0] + fila[-1]) / 2; esc = 1080 / a
    T = np.array([[esc, 0, 540 - cx * esc], [0, esc, 1920 * .268 - top * esc]], 'f4')
    q = np.dstack([im, (m * 255).astype('u1')]); return cv2.warpAffine(q, T, (1080, 1920), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0))
for n, d in P.items():
    cv2.imwrite(f'{C}/yo{n}.png', yo(leer(d['yo']), d.get('texto_quemado', 0)))
    if d.get('personaje'): im = leer(d['personaje']); cv2.imwrite(f'{C}/personaje{n}.png', np.dstack([im, (recorte(im) * 255).astype('u1')]))
    for k in ('cartel', 'logo'):
        if d.get(k): cv2.imwrite(f'{C}/{k}{n}.jpg', leer(d[k]))
open(f'{C}/plan.js', 'w').write('const P=' + json.dumps(P, ensure_ascii=False))
subprocess.run(['node', f'{AQ}/render.js', C], check=True)
