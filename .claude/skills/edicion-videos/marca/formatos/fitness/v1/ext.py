import subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor
from plan import *
def f(z):
    i,(c,t,b,d,v,cx,cy,zz)=z;n=round(d*12)
    import json
    p=json.loads(sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:stream_side_data=rotation','-of','json',f'o/{c}.v'],capture_output=True,text=True).stdout)['streams'][0]
    w,h=p['width'],p['height']
    if any('rotation' in s for s in p.get('side_data_list',[])):w,h=h,w
    cw=min(w,h*9/16)/zz;ch=cw*16/9;x=max(0,min(w-cw,cx*w-cw/2));y=max(0,min(h-ch,cy*h-ch/2))
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-ss',str(t),'-t',str(n/30*v+.3),'-i',f'o/{c}.v','-map','0:v:0','-vf',f'setpts=(PTS-STARTPTS)/{v},fps=30,crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},scale=1080:1920:flags=lanczos','-frames:v',str(n),'-start_number','0',f'v1/s/{i:02d}_%03d.png'],check=True)
only=[int(a) for a in sys.argv[1:]] or range(len(S))
with ThreadPoolExecutor(3) as e:list(e.map(f,[(i,S[i]) for i in only]))
