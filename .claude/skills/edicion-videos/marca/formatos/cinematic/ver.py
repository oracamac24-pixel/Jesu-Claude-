import subprocess,numpy as np,cv2,sys
from concurrent.futures import ThreadPoolExecutor as P
from film import *
C='/tmp/claude-0/s/850910578359/scratchpad/cine/'
F=eval(open(C+'v3/tomas.txt').read())
def l(x):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(x[1]),'-i',C+f'o/{x[0]}.mp4','-frames:v','1','-vf','scale=960:540:in_color_matrix=bt709:flags=lanczos','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'<u2').reshape(540,960,3)/65535.;q=film(a,x[2],x[3]);y=q@W;print(x[0],np.percentile(a@W,[1,50,99]).round(2),'->',np.percentile(y,[1,50,99]).round(2));return (q[...,::-1]*255).astype('u1')
I=list(P(4).map(l,F));cv2.imwrite(C+'v3/ver.jpg',np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]),[1,93])
from PIL import Image
def g(x):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(x[1]),'-i',C+f'o/{x[0]}.mp4','-frames:v','1','-vf','scale=1920:1080:in_color_matrix=bt709:flags=lanczos','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    q=film(np.frombuffer(r,'<u2').reshape(1080,1920,3)/65535.,x[2],x[3])
    # luces con un resplandor muy leve, como en lente de cine
    h=cv2.GaussianBlur(np.clip(q-.78,0,1).astype('f4'),(0,0),22);q=np.clip(1-(1-q)*(1-h*.35),0,1)
    return Image.fromarray((q*255+.5).astype('u1'))
sel=[F[i] for i in (0,3,5,6,7,9)];J=list(P(3).map(g,sel))
im=Image.new('RGB',(1920,1080*6+20*5),(12,12,12))
for i,j in enumerate(J):im.paste(j,(0,i*1100))
im.save(C+'v3/color-cine.jpg',quality=92)
