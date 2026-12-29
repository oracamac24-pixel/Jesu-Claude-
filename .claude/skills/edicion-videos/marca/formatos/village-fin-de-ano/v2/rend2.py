import subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor as T
from plan2 import *
F=30
def f(i):
    a,c,s,v,m=P[i];n=round((t(P[i+1][0]) if i+1<len(P) else TOTAL)*F)-round(t(a)*F)
    vf=('hflip,' if m else '')+f"setpts=(PTS-STARTPTS)/{v},fps={F},scale=1080:1920:flags=lanczos,eq=gamma=1.05:contrast=1.04:saturation=1.0,format=yuv420p"
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-i',f'../o/{c}.mov','-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','14',f'seg/{i:02d}.mp4'],check=True)
    k=int(sp.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',f'seg/{i:02d}.mp4']).split()[0]);return i,n,k
with T(3) as p:
    for r in p.map(f,[int(x) for x in sys.argv[1:]] or range(len(P))):
        if r[1]!=r[2]:print('CORTO',r)
print('ok',TOTAL)
