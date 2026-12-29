import subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor as T
from plan import P,TOTAL
F=30
def f(i):
    t,c,a,v,_=P[i]; n=round((P[i+1][0] if i+1<len(P) else TOTAL)*F)-round(t*F)
    x='hflip,' if c=='copy' and a>9 else ''
    vf=f"{x}setpts=(PTS-STARTPTS)/{v},fps={F},scale=1080:1920:flags=lanczos,eq=contrast=1.03:saturation=0.95,format=yuv420p"
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-i',f'o/{c}.mov','-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','14','-video_track_timescale','30000',f'seg/{i:02d}.mp4'],check=True)
    k=int(sp.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',f'seg/{i:02d}.mp4']).split()[0]); return i,n,k
L=[int(x) for x in sys.argv[1:]] or range(len(P))
with T(3) as p:
    for r in p.map(f,L):
        if r[1]!=r[2]:print('CORTO',r)
print('ok')
