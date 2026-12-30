import json,cv2,numpy as np,subprocess as sp,onnxruntime as ort
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('F/plan.json'));C=[round(c*30) for c in P['cortes']]
def seg(z):
    i,((n,a,b),f)=z;sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-ss',f'{a:.3f}','-i',f'prox/{n}.mp4','-an','-vf','fps=30:start_time=0,scale=out_range=pc:out_color_matrix=bt601','-frames:v',str(f),'-q:v','2','-start_number',str(C[i]),'v2/fr/%04d.jpg'],check=True)
with ThreadPoolExecutor(4) as e:list(e.map(seg,enumerate(zip(P['tramos'],P['cuadros']))))
X=json.loads(open('cara.js').read()[11:]);open('v2/cara.js','w').write('const CARA='+json.dumps([[round(1080-x,1),y] for x,y in X]))
o=ort.SessionOptions();o.intra_op_num_threads=1;s=ort.InferenceSession('../mod/modnet.onnx',o);nn=s.get_inputs()[0].name
def f(n):
    l=cv2.imread(f'v2/fr/{n:04d}.jpg');x=cv2.resize(l,(576,1024),interpolation=3)[:,:,::-1].astype('f4')/127.5-1;m=s.run(None,{nn:x.transpose(2,0,1)[None]})[0][0,0];m=np.clip((cv2.resize(m,(1080,1920),interpolation=2)-.1)/.8,0,1)
    cv2.imwrite(f'v2/cut/{n:04d}.png',np.dstack([l,(m*255).astype('u1')]),[cv2.IMWRITE_PNG_COMPRESSION,1])
with ThreadPoolExecutor(4) as e:list(e.map(f,range(915,974)))
