"""python3 cortar.py tramos.json CARPETA  -> CARPETA/corte.mp4 (1080x1920, 30 fps)
tramos.json: {"video": "crudo.mp4", "espejo": false, "tramos": [[12.40, 15.10], [18.02, 21.5], ["otro.mp4", 3.0, 6.2]]}
Los tramos van en el orden final. Avisa si un corte puede comerse una palabra o si queda aire."""
import json, os, subprocess, sys
import numpy as np
T = json.load(open(sys.argv[1])); C = sys.argv[2]; os.makedirs(C, exist_ok=True); SR = 48000; FPS = 30
L = [t if isinstance(t[0], str) else [T['video'], *t] for t in T['tramos']]; vids = list(dict.fromkeys(t[0] for t in L))
def audio(f): return np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-af', 'aresample=async=1:first_pts=0', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2)
A = {v: audio(v) for v in vids}; sal, fil, cortes, n = [], [], [0], 0; r = np.linspace(0, 1, 480)[:, None]
hf = ',hflip' if T.get('espejo') else ''
for i, (v, a, b) in enumerate(L):
    f0, k = round(a * FPS), round((b - a) * FPS); x = A[v][f0 * 1600:(f0 + k) * 1600].copy()
    if len(x) < k * 1600: x = np.pad(x, ((0, k * 1600 - len(x)), (0, 0)))
    m = np.abs(x).mean(1); e = m[:len(m) // 480 * 480].reshape(-1, 480).mean(1); voz = np.percentile(e, 80) * .25; on = np.where(e > voz)[0]
    if len(on):
        if on[0] == 0: print(f'REVISAR tramo {i + 1}: empieza con voz, puede faltar el comienzo de una palabra ({a:.2f})')
        if on[-1] == len(e) - 1: print(f'REVISAR tramo {i + 1}: termina con voz, puede comerse el final de una palabra ({b:.2f})')
        if on[0] > 25: print(f'AIRE tramo {i + 1}: {on[0] / 100:.2f} s antes de hablar')
        if len(e) - on[-1] > 35: print(f'AIRE tramo {i + 1}: {(len(e) - on[-1]) / 100:.2f} s después de hablar')
    x[:480] *= r; x[-480:] *= r[::-1]; sal.append(x); n += k; cortes.append(round(n / FPS, 4))
    fil.append(f'[{vids.index(v)}:v]fps={FPS}:start_time=0,trim=start_frame={f0}:end_frame={f0 + k},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1{hf}[v{i}]')
np.concatenate(sal).astype('f4').tofile(f'{C}/voz.raw')
fil.append(''.join(f'[v{i}]' for i in range(len(L))) + f'concat=n={len(L)}:v=1:a=0[v]')
ent = [y for v in vids for y in ('-i', v)]
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ent, '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{C}/voz.raw', '-filter_complex', ';'.join(fil), '-map', '[v]', '-map', f'{len(vids)}:a', '-r', str(FPS),
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', str(SR), '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', f'{C}/corte.mp4'], check=True)
os.remove(f'{C}/voz.raw'); print(f'{C}/corte.mp4', f'{n / FPS:.2f} s'); print('"cortes":', cortes)
