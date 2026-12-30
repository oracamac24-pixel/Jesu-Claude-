import cv2,subprocess as sp,numpy as np,sys
b=sp.run(['ffmpeg','-nostdin','-v','error','-i',sys.argv[1],'-vf','scale=576:1024,format=gray','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(b,'u1').reshape(-1,1024,576);r=[]
for p,q in zip(F,F[1:]):
    k=cv2.goodFeaturesToTrack(p,500,.01,8);n,s,_=cv2.calcOpticalFlowPyrLK(p,q,k,None);r.append(np.median((n-k)[s==1],0)*1.875)
r=np.array(r);print(len(F),'temblor',np.abs(np.diff(r,axis=0)).mean().round(2),r.round(1).tolist())
