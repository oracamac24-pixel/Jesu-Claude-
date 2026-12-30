import cv2,numpy as np,onnxruntime as ort,sys
from multiprocessing import Pool
R=[(0,59),(342,364),(985,1012),(1452,1500),(1942,2031)]
def go(r):
    o=ort.SessionOptions();o.intra_op_num_threads=1;s=ort.InferenceSession('../mod2/rvm.onnx',o)
    rec=[np.zeros((1,1,1,1),'f4')]*4;a0,b0=r;pre=[a0]*4
    for j,n in enumerate(pre+list(range(a0,b0))):
        im=cv2.resize(cv2.imread(f'fr/{n:04d}.jpg'),(1080,1920),interpolation=cv2.INTER_AREA);x=(im[:,:,::-1].astype('f4')/255).transpose(2,0,1)[None]
        out=s.run(None,{'src':x,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':np.array([.3],'f4')});rec=out[2:6]
        if j<4:continue
        a=np.clip((out[1][0,0]-.04)/.92,0,1);cv2.imwrite(f'cut/{n:04d}.png',np.dstack([im,(a*255).round().astype('u1')]),[16,1])
if __name__=='__main__':
    with Pool(4) as p:p.map(go,R,1)
