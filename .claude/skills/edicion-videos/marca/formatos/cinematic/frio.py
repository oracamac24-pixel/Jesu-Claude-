import subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image
from film import *
C='/tmp/claude-0/s/850910578359/scratchpad/cine/'
def g(x):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(x[1]),'-i',C+f'o/{x[0]}.mp4','-frames:v','1','-vf','scale=1920:1080:in_color_matrix=bt709:flags=lanczos','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    q=film(np.frombuffer(r,'<u2').reshape(1080,1920,3)/65535.,x[2],x[3])
    h=cv2.GaussianBlur(np.clip(q-.78,0,1).astype('f4'),(0,0),22);q=np.clip(1-(1-q)*(1-h*.35),0,1)
    y=q@W;print(x[0],x[3],'p50/p99',np.percentile(y,[50,99]).round(2),'>.92:',round(float((y>.92).mean()*100),2),'%');return Image.fromarray((q*255+.5).astype('u1'))
def hoja(T,o,c=2,w=960):
    J=list(P(4).map(g,T));h=w*9//16;im=Image.new('RGB',(c*w+(c-1)*12,((len(J)+c-1)//c)*(h+12)-12),(12,12,12))
    for i,j in enumerate(J):im.paste(j.resize((w,h),3),((i%c)*(w+12),(i//c)*(h+12)))
    im.save(o,quality=94)
A,B,D=(1.05,1,.94),(.97,1,1.05),(.92,1,1.11)
hoja([('0160',8,-.3,k) for k in (A,B,D)]+[('0156',18.6,-.45,k) for k in (A,B,D)],'frio.jpg',3,640)
hoja([('0211',5,-.35,(1,1,1)),('0211',6,-.35,(1,1,1)),('0216',5,-.4,(1,1,1)),('0241',2,-.4,(1,1,1)),('0241',3,-.4,(1,1,1)),('0247',2,-.35,(1.01,1,.99))],'belu.jpg')
