import subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from color import sat,W,S
from color2 import rng
C='/tmp/claude-0/s/850910578359/scratchpad/cine/'
F=[('0169',.55,.09,.97,.36),('0181',1.75,.10,.92,.44),('0184',.6,.10,.92,.38),('0161',.7,.10,.90,.56)]
def l(t,s):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',C+f'o/{t}.mp4','-frames:v','1','-vf','scale=960:540:in_color_matrix=bt709','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,'<u2').reshape(540,960,3)/65535.
def base(a,n,b,obj):
    c=np.clip((a-n)/(b-n),0,1.05);y=np.clip((c@W)[...,None],1e-4,None);g=np.clip(np.log(obj)/np.log(np.median(np.clip(y,.01,.99))),.75,1.5)
    y2=np.where(y<1,y**g,y);y2=np.where(y2>.7,.7+.27*np.tanh((y2-.7)/.27),y2);return c*(y2/y)
def op(c,k):
    y=(c@W)[...,None]
    if k==1: q=sat(c,1.12)
    if k==2: q=sat(c,1.12)*np.array([1.035,1.0,.94])
    if k==3: q=sat(c,.88)*np.array([1.02,1.0,.96]);q=.03+q*.92
    return np.clip(q,0,1)
R=[]
for t,s,n,b,o in F:
    a=l(t,s);c=base(a,n,b,o);R.append(np.hstack([(cv2.resize(x,(640,360),interpolation=3)*255).astype('u1') for x in [np.clip(op(c,k),0,1) for k in (1,2,3)]]))
im=Image.fromarray(np.vstack([np.full((80,1920,3),18,'u1')]+R));d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',34)
for i,x in enumerate(['1  Natural','2  Natural cálido','3  Natural suave']): d.text((640*i+24,20),x,font=f,fill=(240,236,226))
im.save('opciones-color.jpg',quality=93)
