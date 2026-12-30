import sys;sys.path.insert(0,'v3')
import fin;from fin import *
ALL=json.load(open('v3/ev.json'));f=ImageFont.truetype('../let/archivo-black/x.ttf',60) if False else ImageFont.truetype('v1/is.ttf',74)
FR=[(6,3),(8,3),(9,30),(17,10)]
def z(a):
    k,(i,n)=a;x=cv2.imread(f'v3/s/{i:02d}_{n:03d}.png',-1)[...,::-1].astype('f4')/65535;x=film(x,ALL[str(k)][i][0]+{9:.8,6:.3,8:.1}.get(i,0),k,PS(S[i][0]))*VI
    return cv2.resize((np.clip(x,0,1)*255).astype('u1'),(480,853),interpolation=cv2.INTER_AREA)
with ThreadPoolExecutor(4) as e:o=list(e.map(z,[(k,q) for k in(2,1,3,4) for q in FR]))
R=[]
for j,t in enumerate(('1   Cálido con contraste (el del video)','2   Más natural, luz suave','3   Más frío, sombras azules','4   Blanco y negro')):
    b=Image.new('RGB',(1920,100),(12,12,12));ImageDraw.Draw(b).text((30,6),t,font=f,fill=(243,238,229));R+=[np.array(b),np.hstack(o[j*4:j*4+4])]
cv2.imwrite('v3/colores.jpg',np.vstack(R)[...,::-1],[1,93])
