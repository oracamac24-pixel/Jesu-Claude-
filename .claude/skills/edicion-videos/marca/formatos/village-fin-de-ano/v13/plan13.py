import json
W=json.load(open('t.json'))['w'];Z=json.load(open('c6.json'));C6=Z['c'];TOTAL=22.0;FIN=Z['fin']
# corte, clip, desde, espejo, cx, cy, ancho | solo clips que Jesu dejo; cada tramo elegido donde la camara se acerca de verdad
X=[(0,'copy',10.35,1,.5,.5,1),        # Jesu chomba roja
(1,'a6ce',.12,0,.5,.5,1),              # fachada Village
(2,'9829',1.5,0,.58,.55,.74),         # estante camisas rosas (paneo)
(4,'copy',.05,0,.56,.42,.8),          # chombas naranja y verde
(5,'copy',6.1,0,.5,.44,.84),          # pila camisas azules
(6,'9828',1.2,0,.5,.52,.8),           # mesa completa ("cuantas mas prendas sumas")
(8,'9834',2.0,0,.5,.42,.8),           # perchero abrigo
(9,'9824',1.0,0,.5,.5,.72),           # chomba roja
(10,'9827',8.7,0,.5,.45,.84),         # camisa celeste
(12,'9851',1.0,0,.5,.45,.95),         # polo marron con cierre
(13,'9833',3.1,0,.5,.42,.86),         # blazer lino
(14,'copy',12.33,1,.5,.5,1),          # Jesu chomba marron
(15,'9827',6.2,0,.62,.45,.76),        # camisa rayas negras (se ve el talle)
(16,'9832',2.2,0,.5,.45,.8),          # perchero claro
(18,'9827',1.5,0,.5,.45,.8),          # camisa blanca
(19,'9839',3.4,0,.5,.42,.9),          # campera beige
(21,'a6ce',3.1,0,.5,.5,1),            # entrada al local ("en Avenida Cabildo 1709")
(23,'9852',2.0,0,.5,.45,.9),          # blazer azul
(25,'9825',.1,0,.36,.545,.56)]        # chomba rosa con etiqueta Village
COL={16:'colorbalance=rm=-.10:bm=.14:rh=-.05:bh=.08:rs=-.04:bs=.05,eq=saturation=.86,'}  # interior muy naranja
P=[(C6[x[0]],)+x[1:] for x in X]
