# Version suave: menos contraste, negros levantados, piel mas calida
import numpy as np
from film import film,lineal,W
P={'casa':(1.0,1.05,.026),'calle':(1.10,1.02,.018),'local':(1.08,1.0,.018),'mall':(1.12,1.02,.016)}
def suave(c,ev,wb,e):
    con,s,l=P[e];return film(c,ev,wb,con=con,sat=s)*(1-l*1.2)+l
