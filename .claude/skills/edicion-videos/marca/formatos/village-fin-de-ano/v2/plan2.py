K=0.90                     # la voz llega rapida: se baja al 90 % sin cambiar el tono
A0=0.41
t=lambda a:round((a-A0)/K,3)
TOTAL=round(t(18.63)+0.35,2)
# corte en segundos del audio original, clip, desde, velocidad, espejo
P=[(A0,'copy',10.25,1.0,1),(1.36,'9841',1.2,2.2,0),(2.38,'9848',0.4,2.0,0),
(3.46,'copy',0.0,1.0,0),(4.18,'9824',0.6,2.2,0),(4.68,'9825',2.0,1.0,0),(5.28,'9827',8.3,0.9,0),
(6.30,'9833',1.0,2.2,0),(7.10,'9850',1.6,1.8,0),(8.08,'9852',1.6,2.2,0),(8.98,'9835',1.6,2.2,0),
(10.10,'copy',12.33,0.78,1),(11.38,'9842',0.3,1.8,0),
(13.12,'9853',0.6,1.8,0),(14.40,'9828',0.3,1.6,0),
(16.33,'9847',0.3,1.8,0),(17.46,'9837',7.7,1.3,0)]
S=[(A0,'Se termina el año'),(1.14,'y en Village lo despedimos'),(2.38,'con una promo para vos'),(3.46,'Armás tu pack'),
(4.18,'y cuantas más prendas sumás'),(5.28,'menos te sale cada una'),(6.30,'Además tenés'),(7.02,'3 cuotas sin interés'),
(8.08,'y envío gratis'),(8.98,'desde $100.000'),(10.10,'Si dudás con el talle'),(11.38,'escribinos por WhatsApp'),
(12.28,'y te asesoramos'),(13.12,'Te esperamos en la tienda online'),(14.40,'o en Avenida Cabildo 1709'),
(16.33,'Gracias por acompañarnos'),(17.46,None)]
