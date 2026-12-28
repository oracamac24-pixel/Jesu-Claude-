"""Reseña de producto con reproductor. python3 resena.py plan.json CARPETA [cuadros n n n]
CARPETA: corte.mp4 (1080x1920, 30 fps), fotos/. Letras y sonidos salen de marca/"""
import json, os, shutil, subprocess, sys
import cv2, numpy as np
A, SR = os.path.dirname(os.path.abspath(__file__)), 48000
plan, C = json.load(open(sys.argv[1])), os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.dirname(os.path.dirname(A))); import marca
os.chdir(C); marca.plantilla(A + '/resena.html', C); marca.letras(C + '/fuentes')
ff = lambda *a: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *map(str, a)], check=True)
def audio(f):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, 'f4').reshape(-1, 2)

usadas = {x[3] for x in plan['reproductor']['pistas']} | {x[1] for g in plan['fotos'] for x in g['lista']}
faltan = [f for f in sorted(usadas) if not os.path.exists('fotos/' + f)]
if faltan: sys.exit('Faltan fotos: ' + ', '.join(faltan))
shutil.rmtree('tmp/o', ignore_errors=True)
os.makedirs('tmp/o'); os.makedirs('tmp/v', exist_ok=True)
if not os.listdir('tmp/v') or os.path.getmtime('corte.mp4') > os.path.getmtime('tmp/v'):
    shutil.rmtree('tmp/v'); os.makedirs('tmp/v')
    ff('-i', 'corte.mp4', '-start_number', 0, '-q:v', 2, 'tmp/v/%04d.jpg')
N = plan['cuadros'] = len(os.listdir('tmp/v'))
json.dump(plan, open('tmp/plan.json', 'w'))
env = dict(os.environ); env.setdefault('NODE_PATH', subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
prueba = sys.argv[4:] if len(sys.argv) > 3 and sys.argv[3] == 'cuadros' else None
subprocess.run(['node', A + '/capturas.js', C] + ([','.join(prueba)] if prueba else []), check=True, env=env)
if prueba:
    cv2.imwrite('cuadros.jpg', np.hstack([cv2.resize(cv2.imread(f'tmp/o/{int(f):04d}.jpg'), (360, 640), interpolation=3) for f in prueba])); sys.exit()

# Sonidos: salen solos del plan. Cada uno va en el cuadro en que el cambio ya se ve, no cuando se programa.
foto = lambda i: (105 + i * 295, 222, 385 + i * 295, 502)
R, ev = plan['reproductor'], []
for g in plan['fotos']: ev += [('pop', a, foto(i)) for i, (a, _) in enumerate(g['lista'])]
entradas = [a for a, _ in R['visible']]
ev += [('pop', a, (110, 222, 970, 452)) for a in entradas]
if R.get('corazon'): ev.append(('pop', R['corazon'][1], (862, 262, 930, 330)))
ev += [('click', p[0], (346, 240, 840, 340)) for p in R['pistas'] if min(abs(p[0] - a) for a in entradas) > .3]
ev += [('swoosh', a, (200, 290, 880, 400)) for a, _, _ in plan.get('titulos', [])[:1]]  # el swoosh, una sola vez
def se_ve(t, z):
    x0, y0, x1, y1 = z; f0 = max(0, int(np.ceil(t * 30 - 1e-6)) - 1)
    G = lambda f: cv2.imread(f'tmp/o/{min(f, N - 1):04d}.jpg')[y0:y1, x0:x1].astype('f')
    a = G(f0); fin = np.abs(G(f0 + 15) - a).mean() + 1e-6
    return (f0 + next((k for k in range(15) if np.abs(G(f0 + k) - a).mean() / fin >= .5), 2)) / 30
S = {k: marca.sonido(k) for k in ('pop', 'click', 'swoosh')}; VOL = {'pop': .6, 'click': .75, 'swoosh': .24}
voz = audio('corte.mp4'); n = int(N / 30 * SR); voz = np.pad(voz, ((0, max(0, n - len(voz))), (0, 0)))[:n]; fx = np.zeros_like(voz)
for k, t, z in sorted(ev, key=lambda e: e[1]):
    if not S[k]: continue
    x, g = S[k]
    tv = se_ve(t, z) + (2 / 30 if k == 'click' else 0)  # el nombre nuevo tarda 2 cuadros en leerse
    i = max(0, int((tv - g) * SR)); x = (x * VOL[k])[:n - i]; fx[i:i + len(x)] += x
    print(f'{k:7}{t:7.2f} -> {tv:.2f}')
(voz + fx).astype('f4').tofile('tmp/mezcla.raw')
bt = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
ff('-framerate', 30, '-start_number', 0, '-i', 'tmp/o/%04d.jpg', '-f', 'f32le', '-ar', SR, '-ac', 2, '-i', 'tmp/mezcla.raw', '-vf',
   'scale=1080:1920:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 18, *bt,
   '-af', 'alimiter=limit=0.84:level=0:latency=1', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'final.mp4')
ff('-i', 'final.mp4', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 24, '-c:a', 'copy', '-movflags', '+faststart', 'vista-previa.mp4')
