import subprocess as sp,sys,json,numpy as np,cv2,onnxruntime as ort
from concurrent.futures import ThreadPoolExecutor
from plan import *
def f(i):
    c,t,a,b,v,cx,cy,zz=S[i];n=q(b)-q(a)
    p=json.loads(sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:stream_side_data=rotation','-of','json',f'o/{c}.v'],capture_output=True,text=True).stdout)['streams'][0]
    w,h=p['width'],p['height']
    if any('rotation' in s for s in p.get('side_data_list',[])):w,h=h,w
    cw=min(w,h*9/16)/zz;ch=cw*16/9;x=max(0,min(w-cw,cx*w-cw/2));y=max(0,min(h-ch,cy*h-ch/2))
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-ss',str(t),'-t',str(n/30*v+.3),'-i',f'o/{c}.v','-map','0:v:0','-vf',f'setpts=(PTS-STARTPTS)/{v},fps=30,crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},scale=1080:1920:flags=lanczos:in_color_matrix=bt709,format=rgb48be','-compression_level','1','-frames:v',str(n),'-start_number','0',f'v2/s/{i:02d}_%03d.png'],check=True)
    return n
def mate(i):
    o=ort.SessionOptions();o.intra_op_num_threads=2;M=ort.InferenceSession('../mod2/rvm.onnx',o);n=q(S[i][3])-q(S[i][2]);r=[np.zeros((1,1,1,1),'f4')]*4
    for k in [0]*4+list(range(n)):
        im=cv2.imread(f'v2/s/{i:02d}_{k:03d}.png');assert im is not None,(i,k)
        s=cv2.resize(im,(540,960),interpolation=3)[...,::-1].astype('f4')/255
        d=dict(src=s.transpose(2,0,1)[None],downsample_ratio=np.array([.5],'f4'),**{f'r{j+1}i':r[j] for j in range(4)})
        _,p,*r=M.run(None,d);cv2.imwrite(f'v2/s/m{i:02d}_{k:03d}.png',(p[0,0]*255).astype('u1'))
L=[int(a) for a in sys.argv[1:]] or list(range(len(S)))
with ThreadPoolExecutor(3) as e:list(e.map(f,L))
with ThreadPoolExecutor(2) as e:list(e.map(mate,L))
