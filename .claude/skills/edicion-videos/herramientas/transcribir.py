"""python3 transcribir.py VIDEO CARPETA [idioma]  -> CARPETA/palabras.json ([[desde, hasta, palabra]...]) y texto con pausas.
Necesita faster-whisper. Los nombres y las marcas suelen salir mal: revisarlos uno por uno."""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
v, C = sys.argv[1:3]; idioma = sys.argv[3] if len(sys.argv) > 3 else 'es'; os.makedirs(C, exist_ok=True)
x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', v, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').copy()
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(x, language=idioma, word_timestamps=True)
W = [[round(float(w.start), 2), round(float(w.end), 2), w.word.strip()] for s in seg for w in s.words]
json.dump(W, open(f'{C}/palabras.json', 'w'), ensure_ascii=False)
linea = ''; fin = None
for a, b, p in W:
    if fin is None or a - fin > .35:
        if linea: print(linea, f'  (pausa {a - fin:.2f} s)')
        linea = f'[{a:.2f}]'
    linea += ' ' + p; fin = b
print(linea)
