"""Prepara una toma: persona recortada, fondo limpio, miniaturas y fuentes."""
import argparse, glob, os, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np, onnxruntime as ort

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import marca

p = argparse.ArgumentParser()
p.add_argument('video'); p.add_argument('carpeta')
p.add_argument('--desde', type=float, default=0); p.add_argument('--fps', type=int, default=30)
p.add_argument('--foto'); p.add_argument('--foto2'); p.add_argument('--logo')
p.add_argument('--texto', type=float, nargs=2, help='franja con texto quemado, de 0 a 1 del alto')
a = p.parse_args()
AQUI = os.path.dirname(os.path.abspath(__file__)); C = a.carpeta; DUR = 3.8
for d in ('persona', 'crudo', 'fotos', 'fuentes'): os.makedirs(f'{C}/{d}', exist_ok=True)
if not os.path.exists(f'{C}/escena.html'): marca.plantilla(f'{AQUI}/escena.html', C)

def bajar(url, destino):
    if not os.path.exists(destino):
        with urllib.request.urlopen(url, timeout=60) as r: datos = r.read()
        open(destino, 'wb').write(datos)
bajar('https://huggingface.co/Xenova/modnet/resolve/main/onnx/model.onnx', f'{C}/modnet.onnx')
marca.letras(f'{C}/fuentes')

for viejo in glob.glob(f'{C}/crudo/*') + glob.glob(f'{C}/persona/*'): os.remove(viejo)
n = round(DUR * a.fps)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.desde), '-i', a.video, '-frames:v', str(n), '-vf',
    f'fps={a.fps},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920', '-q:v', '2', f'{C}/crudo/%03d.jpg'], check=True)
op = ort.SessionOptions(); op.intra_op_num_threads = 1
red = ort.InferenceSession(f'{C}/modnet.onnx', op); ent = red.get_inputs()[0].name

def recorte(im, w=384, h=672):
    x = cv2.resize(im, (w, h))[:, :, ::-1].astype('f4') / 127.5 - 1
    m = red.run(None, {ent: x.transpose(2, 0, 1)[None]})[0][0, 0]
    return cv2.resize(m, im.shape[1::-1]).clip(0, 1)

def cuadro(f):
    im = cv2.imread(f); m = recorte(im)
    if a.texto: m[:int(a.texto[1] * 1920)] = 0
    cv2.imwrite(f.replace('crudo', 'persona').replace('.jpg', '.png'), np.dstack([im, (m * 255).astype('u1')]), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    return cv2.resize(im, (540, 960)), cv2.resize(m, (540, 960))
fs = sorted(glob.glob(f'{C}/crudo/*.jpg'))
if len(fs) < n: raise SystemExit(f'La toma da {len(fs)} cuadros y hacen falta {n}: elegir otro --desde')
with ThreadPoolExecutor(os.cpu_count()) as ex: R = list(ex.map(cuadro, fs))

# Fondo: promedio de lo que se ve cuando la persona (o el texto) no lo tapa; el resto se rellena.
suma = np.zeros((960, 540, 3)); peso = np.zeros((960, 540))
for im, m in R:
    malo = m > .04
    if a.texto:
        y0, y1 = (int(v * 960) for v in a.texto); t = np.zeros_like(malo, 'u1')
        t[y0:y1] = im[y0:y1, :, 1:].min(2) > 185; malo |= cv2.dilate(t, np.ones((13, 13))) > 0
    suma += im * (~malo)[..., None]; peso += ~malo
fondo = (suma / np.maximum(peso, 1)[..., None]).astype('u1')
fondo = cv2.inpaint(fondo, (peso < 3).astype('u1') * 255, 5, cv2.INPAINT_TELEA)
cv2.imwrite(f'{C}/fondo.jpg', cv2.resize(fondo, (1080, 1920), interpolation=cv2.INTER_CUBIC), [1, 93])

# Miniaturas para órbita, collage y grilla: 12 momentos del mismo video.
total = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.video]))
for i in range(12):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{total * (i + .3) / 12.5:.2f}', '-i', a.video, '-frames:v', '1', '-vf', 'scale=360:-2', '-q:v', '3', f'{C}/fotos/{i}.jpg'], check=True)
if a.foto2 or a.foto: cv2.imwrite(f'{C}/foto2.jpg', cv2.imread(a.foto2 or a.foto), [1, 93])
if a.logo: cv2.imwrite(f'{C}/logo.jpg', cv2.imread(a.logo), [1, 93])
if a.foto:
    im = cv2.imread(a.foto); m = recorte(im, 512, 512); h, w = im.shape[:2]
    cv2.imwrite(f'{C}/foto.png', im); cv2.imwrite(f'{C}/foto_yo.png', np.dstack([im, (m * 255).astype('u1')]))
    ch = (400, round(400 * h / w)); mm = cv2.dilate((cv2.resize(m, ch) > .05).astype('u1') * 255, np.ones((9, 9)))
    b = cv2.inpaint(cv2.resize(im, ch), mm, 7, cv2.INPAINT_TELEA)
    cv2.imwrite(f'{C}/foto_bg.jpg', cv2.GaussianBlur(cv2.resize(b, (w, h)), (0, 0), w / 200))
open(f'{C}/fps.txt', 'w').write(str(a.fps)); print(f'Listo: {n} cuadros a {a.fps} fps')
