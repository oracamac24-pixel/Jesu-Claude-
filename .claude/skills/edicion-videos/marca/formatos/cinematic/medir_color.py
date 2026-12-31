import cv2,sys,numpy as np
for f in sys.argv[1:]:
    c=cv2.VideoCapture(f);L=[];i=0
    while 1:
        ok,x=c.read()
        if not ok:break
        if i%10==0:L.append(cv2.resize(x,(180,int(180*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA))
        i+=1
    print(f,i)
    for k,x in enumerate(L+[np.concatenate(L)]):
        l=cv2.cvtColor((x/255).astype('f4'),cv2.COLOR_BGR2LAB);Y=l[...,0];C=np.hypot(l[...,1],l[...,2])
        s=Y<np.percentile(Y,25);h=Y>np.percentile(Y,80);m=~s&~h
        q=lambda z:'%5.1f/%5.1f'%(l[...,1][z].mean(),l[...,2][z].mean())
        print('TOTAL' if k==len(L) else k*10,'L p1/50/99 %.0f/%.0f/%.0f'%tuple(np.percentile(Y,[1,50,99])),'croma %.1f p95 %.1f'%(C.mean(),np.percentile(C,95)),'a/b sombra',q(s),'medio',q(m),'luz',q(h))
