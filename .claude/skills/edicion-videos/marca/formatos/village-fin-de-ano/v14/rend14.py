import subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor as T
from plan14 import *
def f(i):
    t,c,s,m,cx,cy,w=P[i];n=round((P[i+1][0] if i+1<len(P) else TOTAL)*30)-round(t*30)
    SW,SH=(576,1024) if c=='a6ce' else (1080,1920) if c in('copy','fach') else (2160,3840);a,b=round(SW*w/2)*2,round(SH*w/2)*2
    x,y=min(max(0,int(cx*SW-a/2)),SW-a)//2*2,min(max(0,int(cy*SH-b/2)),SH-b)//2*2
    cad="fps=30" if c in('copy','a6ce','fach') else "select='not(mod(n,3))',setpts=N/30/TB"   # cadencia pareja: 1 de cada 3 cuadros exactos
    vf=f"{cad},crop={a}:{b}:{x}:{y},"+('hflip,' if m else '')+('hqdn3d=2:2:3:3,'+COL.get(i,'')+'scale=1080:1920:flags=lanczos,unsharp=5:5:.6,' if c=='a6ce' else 'hqdn3d=1.2:1.2:2.5:2.5,scale=1080:1920:flags=lanczos,')+"eq=gamma=1.05:contrast=1.04,format=yuv420p"
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-i',f'../o/{c}.mov','-an','-vf',vf,'-r','30','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','13',f'seg/{i:02d}.mp4'],check=True)
    k=int(sp.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',f'seg/{i:02d}.mp4']).split()[0]);return i,c,n,k
with T(3) as p:
    for r in p.map(f,[int(a) for a in sys.argv[1:]] or range(len(P))):
        if r[2]!=r[3]:print('CORTO',r)
