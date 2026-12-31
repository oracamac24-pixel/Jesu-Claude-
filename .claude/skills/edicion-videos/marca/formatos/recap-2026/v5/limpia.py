# borra palabras pegadas: jorge = rellena con el mismo fondo de un cuadro limpio vecino (homografia); chico = inpaint de trazos finos
import cv2,numpy as np,subprocess as sp,sys
W,H=1080,1920
def lee(f,t,d,fps):
    r=sp.run(f'ffmpeg -nostdin -v error -ss {t} -i {f} -t {d} -an -vf fps={fps},scale={W}:{H},format=bgr24 -f rawvideo -'.split(),capture_output=True).stdout
    return np.frombuffer(r,'u1').reshape(-1,H,W,3)
def graba(F,o,fps):
    p=sp.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 10 -preset veryfast {o}'.split(),stdin=sp.PIPE)
    for f in F:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
def jorge(f,t,d,o):
    F=lee(f,t,d,24);y0,y1=1290,1490;M=[]
    for x in F:
        z=x[y0:y1].min(2);m=(z>232).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'u1'))
        n,l,s,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
        for i in range(1,n):
            if 28<s[i,3]<95 and s[i,2]<110 and s[i,4]>350 and 250<s[i,0]<830 and 35<s[i,1]<150:k[l==i]=1
        M.append(cv2.dilate(k,np.ones((25,25),'u1')))
    c=[i for i,m in enumerate(M) if m.sum()==0];print(o,len(F),'limpios',[round(t+i/24,2) for i in c])
    G=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F];S=cv2.SIFT_create(4000);R=[]
    def kp(i,mask):return S.detectAndCompute(G[i],mask)
    zona=np.zeros((H,W),'u1');zona[1000:1800]=255
    for i,x in enumerate(F):
        if not M[i].sum():R.append(x);continue
        r=min(c,key=lambda j:abs(j-i));ma=zona.copy();ma[y0:y1][M[i]>0]=0
        k1,d1=kp(r,zona);k2,d2=kp(i,ma);mm=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.75*b.distance]
        A,inl=cv2.findHomography(np.float32([k1[a.queryIdx].pt for a in mm]),np.float32([k2[a.trainIdx].pt for a in mm]),cv2.RANSAC,3)
        w=cv2.warpPerspective(F[r],A,(W,H),flags=cv2.INTER_CUBIC);al=np.zeros((H,W),'f4');al[y0:y1]=M[i];al=cv2.GaussianBlur(al,(0,0),3)[...,None]
        ring=np.zeros((H,W),bool);ring[y0:y1]=(cv2.dilate(M[i],np.ones((21,21),'u1'))>0)&(M[i]==0);w=np.clip(w.astype('f4')+(x[ring].astype('f4').mean(0)-w[ring].astype('f4').mean(0)),0,255)
        R.append((x*(1-al)+w*al+.5).astype('u1'))
    graba(R,o,24)
def chico(f,t,o,hw):   # tapa la palabra copiando la misma tela de al lado (un solo corrimiento por toma, para que no titile)
    F=lee(f,t,float(sys.argv[4]) if len(sys.argv)>4 else .46,24);R=[];k=np.zeros((H,W),'u1');cv2.rectangle(k,(540-hw,922),(540+hw,990),255,-1)
    ring=(cv2.dilate(k,np.ones((21,21),'u1'))>0)&(k==0);yy,xx=np.nonzero(ring);yy,xx=yy[::4],xx[::4];Q=[cv2.GaussianBlur(F[q],(0,0),1.5).astype('f4') for q in(1,len(F)//2,len(F)-2)];best=(1e9,0,0)
    for dy in list(range(-190,-88,4))+list(range(88,190,4)):
        for dx in range(-140,141,4):
            e=sum(np.abs(q[yy+dy,np.clip(xx+dx,0,W-1)]-q[yy,xx]).mean() for q in Q)
            if e<best[0]:best=(e,dy,dx)
    e,dy,dx=best;print(o,round(e/3,1),dy,dx)
    for x in F:
        w=cv2.warpAffine(x,np.float32([[1,0,-dx],[0,1,-dy]]),(W,H),borderMode=cv2.BORDER_REFLECT);R.append(cv2.seamlessClone(w,x,k.copy(),(540,956),cv2.NORMAL_CLONE))
    graba(R,o,24)
if __name__=='__main__':
    if sys.argv[1]=='j':jorge('o/c_C3DC148D.mov',6.5,1.9,'lim/jorge.mp4')
    else:chico('o/c_88C21443.mov',float(sys.argv[2]),f'lim/p{sys.argv[2]}.mp4',int(sys.argv[3]))
