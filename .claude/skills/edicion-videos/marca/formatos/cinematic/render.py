import subprocess,numpy as np,json,sys,os,librosa
from concurrent.futures import ThreadPoolExecutor as P
from film import *;from corte import S as C
O='../o/';FPS=30000/1001
WB={'casa':(.915,1.012,1.085),'calle':(1.03,1,.96),'local':(1,1,1),'mall':(1.01,1,.99)};OBJ={'casa':.53,'calle':.42,'local':.40,'mall':.36}
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','mus/60days.m4a','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'f4')
o=librosa.onset.onset_strength(y=x,sr=22050,hop_length=128);b=json.load(open('mus/beats.json'))
def g(p):
    i=int(p);t=b[i]+(p-i)*(b[i+1]-b[i]);k=int(t*22050/128);w=8;s=o[max(0,k-w):k+w+1]
    j=int(np.argmax(s));return (max(0,k-w)+j)*128/22050 if s[j]>o.mean()*1.5 else t
p=0;cu=[0]
for s in C: p+=s[2];cu.append(round(g(p)*FPS))
json.dump(cu,open('cortes.json','w'))
G=np.linspace(0,1,49);R=np.stack(np.meshgrid(G,G,G,indexing='ij'),-1).transpose(2,1,0,3).reshape(-1,3)
def ev_auto(c,t,e):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t+.2),'-i',O+f'0{c}.mp4','-frames:v','1','-vf','scale=320:180:in_color_matrix=bt709','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'<u2').reshape(-1,3)/65535.
    E=np.arange(-1,1.01,.1);m=[np.median(film(a,v,WB[e])@W)for v in E];v=float(E[np.argmin(np.abs(np.array(m)-OBJ[e]))]);return round(v*.75,2)
def seg(i):
    c,t,_,e,ev,z,cx,cy=C[i];n=cu[i+1]-cu[i]+(24 if i==len(C)-1 else 0)
    if ev is None: ev=ev_auto(c,t,e)
    L=f'lut/{e}_{ev:.2f}.cube'
    if not os.path.exists(L):
        with open(L+f'.{i}','w') as h: h.write('LUT_3D_SIZE 49\n');np.savetxt(h,film(R,ev,WB[e]),'%.5f')
        os.replace(L+f'.{i}',L)
    cr=f'crop=iw/{z}:ih/{z}:(iw-iw/{z})*{cx}:(ih-ih/{z})*{cy},' if z>1 else ''
    vf=f"{cr}scale=1920:1080:in_color_matrix=bt709:flags=lanczos,format=gbrp16le,lut3d={L}:interp=tetrahedral,split[a][b];[b]curves=all='0/0 .78/0 1/.22',gblur=22[h];[a][h]blend=all_mode=screen:all_opacity=.35,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le"
    q=subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-ss',str(t),'-i',O+f'0{c}.mp4','-an','-filter_complex',vf,'-frames:v',str(n),'-c:v','libx264','-preset','ultrafast','-crf','9','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg/{i:03d}.mp4'],capture_output=True,text=True)
    return i,c,ev,n,q.stderr[-200:]
if __name__=='__main__':
    I=[int(k) for k in sys.argv[1:]] or range(len(C))
    with P(4) as p:
        for r in p.map(seg,I):print(*r)
    print('total',cu[-1]/FPS)
