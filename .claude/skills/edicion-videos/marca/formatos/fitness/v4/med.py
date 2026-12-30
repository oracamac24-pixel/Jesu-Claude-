import cv2,numpy as np,json,sys,onnxruntime as ort
o=ort.SessionOptions();o.intra_op_num_threads=1;M=ort.InferenceSession('../mod2/rvm.onnx',o);z=[np.zeros((1,1,1,1),'f4')]*4
for c in sys.argv[1:]:
    T=json.load(open(f'v4/k/{c}.json'));R=[]
    for i,t in enumerate(T):
        im=cv2.imread(f'v4/k/{c}_{i+1:03d}.jpg')
        if im is None:continue
        h,w=im.shape[:2];s=cv2.resize(im,(w//4,h//4),interpolation=3)[...,::-1].astype('f4')/255
        p=M.run(None,dict(src=s.transpose(2,0,1)[None],downsample_ratio=np.array([.8],'f4'),**{f'r{j+1}i':z[j] for j in range(4)}))[1][0,0]
        g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(0,0),1).astype('f4');L=np.abs(cv2.Laplacian(g,cv2.CV_32F));B=cv2.resize(L[:h//32*32,:w//32*32],(w//32,h//32),interpolation=3)
        m=cv2.resize(p,(w//32,h//32),interpolation=3)>.8;a=float(m.mean());sj=float(np.percentile(B[m],85)) if m.sum()>25 else -1
        R.append((round(t,2),round(sj,2),round(float(np.percentile(B,90)),2),round(a,2)))
    json.dump(R,open(f'v4/k/{c}_n.json','w'))
