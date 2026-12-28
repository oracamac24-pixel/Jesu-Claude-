"""python3 controlar.py final.mp4 [segundo segundo ...]  -> datos técnicos y hoja de cuadros control.jpg al lado del video"""
import json, os, re, subprocess, sys
f = sys.argv[1]; J = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f]))
v = next(s for s in J['streams'] if s['codec_type'] == 'video'); a = next((s for s in J['streams'] if s['codec_type'] == 'audio'), None); D = float(J['format']['duration'])
def ok(n, b, x): print('bien   ' if b else 'REVISAR', n, x)
ok('tamaño', (v['width'], v['height']) == (1080, 1920), f"{v['width']}x{v['height']}"); ok('formato', v['codec_name'] == 'h264' and v['pix_fmt'] in ('yuv420p', 'yuvj420p'), f"{v['codec_name']} {v['pix_fmt']}")
ok('cuadros por segundo', v['r_frame_rate'] == '30/1', v['r_frame_rate']); ok('arranca en cero', float(v.get('start_time', 0)) < .04, v.get('start_time'))
if a:
    ok('imagen y sonido terminan juntos', abs(float(v['duration']) - float(a['duration'])) < .1, f"{v['duration']} / {a['duration']}")
    t = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', t)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+|-inf)', t)[-1]); ok('volumen', -18 <= I <= -13, f'{I} LUFS'); ok('pico', P <= -.1, f'{P} dBFS')
else: ok('sonido', False, 'no tiene')
S = [float(x) for x in sys.argv[2:]] or [min(D - .1, D * i / 11.2) for i in range(12)]; S = S[:24]; d = os.path.join(os.path.dirname(os.path.abspath(f)), 'control.jpg'); n = len(S); col = min(6, n)
ent = [y for s in S for y in ('-ss', f'{s:.3f}', '-i', f)]; fil = ';'.join(f'[{i}:v]trim=end_frame=1,setpts=PTS-STARTPTS,scale=300:-2[x{i}]' for i in range(n))
fil += ';' + (''.join(f'[x{i}]' for i in range(n)) + f'concat=n={n}:v=1[c];[c]' if n > 1 else '[x0]') + f'tile={col}x{-(-n // col)}'
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ent, '-filter_complex', fil, '-frames:v', '1', '-update', '1', '-q:v', '3', d], check=True); print('Mirar los cuadros:', d)
