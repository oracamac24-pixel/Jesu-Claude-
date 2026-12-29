import subprocess,numpy as np,cv2,sys,json
sys.path[:0]=['v2']
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
from color import sat,W
A="150:14 150:18 151:0 151:6 155:0 155:4 156:0 156:4 156:8 156:16 156:18 158:0 158:4 158:6 159:0 159:16 159:18 160:8 160:12 164:12 165:6 167:0 167:18 167:22"
B="169:1 171:4 171:20 174:4 175:4 175:6 176:4 176:10 177:0 177:2 177:6 180:2 181:4 186:10 186:14 187:4 220:4 245:0 245:4 245:8 245:14 246:6 246:10 247:0"
def nat(a,o):
    n=.085;b=float(np.clip(np.percentile(a@W,99.7),.84,.97));c=np.clip((a-n)/(b-n),0,1.05);y=np.clip((c@W)[...,None],1e-4,None)
    g=np.clip(np.log(o)/np.log(np.median(np.clip(y,.01,.98))),.7,1.45);y2=np.where(y<1,y**g,y);y2=np.where(y2>.72,.72+.26*np.tanh((y2-.72)/.26),y2);return np.clip(sat(c*(y2/y),1.18),0,1)
def f(x):
    c,s,o=x;d=[]
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(max(0,float(s)-.3)),'-i',f'o/0{c}.mp4','-frames:v','18','-vf','scale=640:360:in_color_matrix=bt709','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'<u2').reshape(-1,360,640,3);k=max(range(len(a)),key=lambda i:cv2.Laplacian((a[i][60:300,120:520,1]>>8).astype('u1'),cv2.CV_64F).var())
    return (nat(a[k]/65535.,o)*255).astype('u1')
def hoja(L,o,ini,out,tit):
    T=[(*q.split(':'),o) for q in L.split()]
    with Pool(4) as p: I=p.map(f,T)
    C=3;R=(len(I)+2)//3;im=Image.new('RGB',(1952,90+R*376),(18,18,18));d=ImageDraw.Draw(im);F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',46)
    d.text((20,18),tit,font=F,fill=(240,236,226))
    for i,a in enumerate(I):
        x=(i%C)*656;y=90+(i//C)*376;im.paste(Image.fromarray(a),(x,y));n=str(ini+i);w=d.textlength(n,font=F)+28;d.rectangle((x,y,x+w,y+60),fill=(18,18,18));d.text((x+14,y+2),n,font=F,fill=(255,214,64))
    im.save(out,quality=92);return {ini+i:t[:2] for i,t in enumerate(T)}
M={**hoja(A,.50,1,'elegir-1-casa.jpg','EN CASA'),**hoja(B,.42,25,'elegir-2-calle.jpg','CALLE Y GALERÍAS')};json.dump(M,open('elegir.json','w'))
