import cv2,numpy as np,onnxruntime as ort
o=ort.SessionOptions();o.intra_op_num_threads=3;s=ort.InferenceSession('../mod/modnet.onnx',o);n=s.get_inputs()[0].name
for k in range(122,153):
    i=cv2.imread(f'fr3/{k:04d}.jpg');x=cv2.resize(i,(576,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype('f4')/127.5-1
    m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=cv2.resize(m,(1080,1920),interpolation=cv2.INTER_CUBIC);m=np.clip((m-.08)/.84,0,1)
    cv2.imwrite(f'cut/{k:04d}.png',np.dstack([i,(m*255).astype('u1')]),[cv2.IMWRITE_PNG_COMPRESSION,1])
