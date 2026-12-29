import json
W=json.load(open('t.json'))['w'];Z=json.load(open('c6.json'));C6=Z['c'];TOTAL=22.0;FIN=Z['fin']
# corte, clip, desde, espejo, centro x, centro y, ancho | PRENDA (ninguna se repite). Prohibido: 9823 (pantalon con sueter)
X=[(0,'copy',10.35,1,.5,.5,1),        # Jesu chomba roja
(1,'9835',1.2,0,.5,.4,.8),         # camisa marron
(2,'copy',6.1,0,.5,.44,.84),          # pila camisas celestes (mesa)
(3,'9848',.4,0,.5,.45,.86),           # polo tejido azul
(4,'copy',.05,0,.56,.42,.8),          # naranja y verde (mesa)
(5,'9824',.3,0,.48,.5,.66),           # chomba roja (mesa)
(6,'9847',.4,0,.5,.45,.88),           # bermuda
(7,'9827',6.2,0,.6,.47,.76),          # camisa rayas negras (mesa)
(8,'9839',.4,0,.5,.42,.82),           # campera beige
(9,'9831',.2,0,.5,.55,.9),            # camisas en estante
(10,'9833',.4,0,.5,.45,.88),          # blazer lino
(12,'9827',8.85,0,.47,.42,.8),        # camisa celeste cuadros (mesa)
(13,'9834',.6,0,.5,.4,.72),          # perchero buzos
(14,'copy',12.33,1,.5,.5,1),          # Jesu chomba marron
(15,'9850',.3,0,.5,.45,.86),          # polo cierre marron
(16,'copy',38.18,0,.45,.46,.84),       # perchero rojo y gris
(18,'9841',.3,0,.5,.45,.88),          # camisa lisa celeste
(19,'9832',.4,0,.5,.43,.8),           # perchero y estante
(21,'9828',.6,0,.5,.45,.86),          # mostrador completo (direccion)
(23,'9852',.4,0,.5,.45,.86),          # blazer azul
(24,'9827',3.5,0,.54,.45,.68),        # camisa blanca (mesa)
(25,'9825',.0,0,.36,.545,.52)]          # chomba rosa con etiqueta Village
P=[(C6[x[0]],)+x[1:] for x in X]
