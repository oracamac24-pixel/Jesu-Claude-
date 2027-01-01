# Reglas de la marca

Mandan sobre cualquier estilo del catálogo. Completar la primera vez y sumar cada corrección nueva.

- **Quién es y qué cuenta:** Jesu Mikel (@jesumikel), moda masculina, Buenos Aires. Respuestas cortas, lo importante primero.
- **Letras:** principal: · elegante: · manuscrita: · nota: · palabras o frases que van siempre en una letra fija:
- **Signos que le faltan a la letra principal** (mirar `muestra.jpg`): 
- **Color de los subtítulos y cómo entran** (de golpe o con animación, de a una palabra o en frase):
- **Sonidos:** cuáles repetir y cuáles usar con cuentagotas:
- **Música:** la pone la persona en la app o va en el video:
- **Referencias que le gustan:** (falta que diga qué le gusta de cada una)
  - freddielong__ DhfvPiIR38D, vista completa, 34 s: título serif itálica blanca al pecho que sube con fundido, bajada fina entre
    paréntesis y fila de personas recortadas abajo (1,2 s). Subtítulo serif chico, blanco, de a frase (C3). Foto rectangular sin borde
    al centro, con la palabra que ilustra, 1 a 2 s. Cortes secos con cambio de encuadre (M2). Sin color de acento.
  - juan.angaritaaa DhgIf2Ih0VY, solo se vio la tapa: título en mayúsculas blancas muy gruesas y anchas arriba de la cabeza.
  - daniman.jpg DLVVRt8NOMJ, solo se vio la tapa: producto en primer plano y título blanco grueso al centro.
- **Lo que se repite entre todas sus referencias:** (comienzo, ritmo, subtítulos, sonidos, color, cierre)
- **Letras, efectos o sonidos que no quiere ver nunca:**
- **Formatos o series fijas:** Top 3. El estilo que se apruebe en "top 3 cortes de pantalón" se usa en todos los top 3 siguientes.
  Orden: gancho, puesto 1, 2 y 3, cierre con guardar y compartir.
- **Temas que no se tocan:**

## Correcciones que ya hizo

- 2026-12-28: sacar todos los silencios, respiraciones y tiempo muerto ANTES de tocar estética, subtítulos, fotos o transiciones.
- 2026-12-28: 1:50 es muy largo para un reel.
- 2026-12-28: el gancho cierra mirando a cámara y con entonación de cierre. Si hay varias tomas, elegir por cómo cierra, no por ser la última. Ninguna toma termina mirando al costado ni en silencio.
- 2026-12-28: oraciones siempre completas. No cortar a mitad de frase ni al ras: dejar unos 80 ms después del último sonido, medido con umbral bajo (-60 dB en interior), porque los finales de palabra son suaves.
- 2026-12-28: cortar siempre las partes en que no mira a cámara. Entre dos tomas iguales, gana la que mira más a cámara.
- 2026-12-28: la reflexión del cierre ("no hay nada más importante que usar cosas que te representan") queda. Para acortar, proponer oraciones enteras y que decida él.
- 2026-12-28: top 3 = 1 minuto. Cero silencio entre frases: el video corta apenas termina la palabra y la cola suave del audio (0,1 s) queda por debajo de la frase siguiente. Código usado en `formatos/top3-corte-ejemplo.py` (tramos y rutas de ese video: cambiarlos).
- 2026-12-28: "guardá este video y enviale a tu amigo" va junto y al final, después de la reflexión. Se probó en el medio como micro gancho y no le gustó: haría falta grabarlo con otro tono.
- 2026-12-28: nunca acelerar la voz, se nota. Velocidad normal aunque pase unos segundos del minuto (1:04 está bien).
- 2026-12-28: corte de "top 3 pantalones" APROBADO, 1:08.
- 2026-12-28: la edición tiene que ser dinámica sí o sí, porque lo hablado solo no alcanza para entretener. Una imagen por cada cosa que explica: si dice "barril", se ve un barril.
- 2026-12-28: las fotos no son solo de Jesu. Mezclar con ejemplos aspiracionales de otras personas. Sus fotos: carpeta de Drive "Jesumikel fotos".
- Las fotos nunca tapan la cara: si no entran, acercar y subir a la persona en el encuadre.
- 2026-12-28: pidió recursos que ayuden a entender (video explicativo o similar). Propuesta en muestra, FALTA APROBAR: dibujos animados del corte (el pantalón se ensancha, flechas en cadera y rodilla, se convierte en barril), pantalla partida, tarjetas y sonidos. Código en `formatos/top3-animado/` (tiempos y rutas del video de pantalones).
- 2026-12-29: cada sonido tiene que corresponder a la acción que se ve (tachar = marcador, foto = obturador de cámara, madera = golpe en madera) y sonar en el mismo cuadro en que aparece. Efectos libres CC0 en `formatos/top3-animado/efectos/` (paquete npm `@fastmotion/sfx`).
- 2026-12-29: no le gustó la letra serif fina, ni la muy gruesa y grande, ni la sombra oscura alrededor ("marco"). Quiere letra rellena pero más finita, bien pegada, más chica y lisa; subtítulos de una o dos palabras. En prueba: Inter Tight 700, 76 px, blanca, relieve fino, y brillos del video un poco más bajos para que se lea sobre remera blanca. FALTA APROBAR.
- 2026-12-29: dibujos solo para explicar formas (barril, siluetas): esos le gustaron. Lo que existe en la vida real (zapas, outfits) va siempre con foto, nunca dibujado.
- 2026-12-29: nada de fotos generadas con IA: las rechazó. Las fotos que falten las carga en la carpeta del video.
- 2026-12-29: primera versión completa de "top 3 pantalones" (1:08) armada con las fotos que cargó en la carpeta del video. FALTA APROBAR. Estructura: título del puesto sobre foto, dibujo que explica la forma en panel partido, fotos de calzado, video caminando, cierre con guardar, enviar y "Baggys" tachado.
- Fotos: no usar las que muestren el número de una casa ni marcas de agua o textos de otra cuenta; recortarlas o elegir otra.
- 2026-12-29: las fotos van NATURALES: sin filtro, sin oscurecer, sin destello, sin zoom, completas y en la mejor calidad. Nunca agrandarlas más que su tamaño original: si son chicas, van enmarcadas sobre fondo crema o de a dos. Convertir el color de iPhone (Display P3) a sRGB con `fotos.py`; si se pierde ese perfil, se ven reeditadas.
- 2026-12-29: no quiere ser tan protagonista: 50 y 50. Mezclar sus fotos con las de otros modelos. La foto no tiene que coincidir exacto con lo que dice.
- 2026-12-29: quiere que le proponga opciones y le amplíe la visión de lo que se puede hacer, no solo ejecutar.
- 2026-12-29: criterio para elegir sus fotos: de frente o mirando a cámara, pose suelta y aire alrededor. No le gustan las fotos donde mira para otro lado ni las apretadas. Las mejores son las que carga en la carpeta de ese video; de "Jesumikel fotos", solo sumar alguna que sirva. Ante la duda, mandar una hoja numerada para que elija.
- 2026-12-29: le gustó el ritmo de los cambios, sobre todo el video del pinzado con plano más cerrado y cambio de toma siguiendo la voz. Mantenerlo.
- 2026-12-29: la intro lleva otra letra (parecida pero distinta) y el "2027" tiene que contrastar y entrar con sonido. En `escena.html` hay tres opciones (#A Bricolage con sello rojo, #B Anton con 2027 detrás de la cabeza, #C Unbounded con contador). FALTA ELEGIR.
- 2026-12-29: prefiere ver las propuestas en un video corto antes que leerlas. Ideas mostradas, sin aprobar: ficha del outfit, bien y mal, persona recortada adelante de las fotos.
- 2026-12-29: rechazó dos veces las fotos suyas elegidas (IMG 1122, 4797, 4815, 4818, 4833, 4836, 4848, 5290, 5342, 9351, 9353, 9356). No volver a usarlas en este video sin que las pida. Preferir sus tomas en video antes que fotos quietas. Versión 4 con otras: FALTA APROBAR.
- 2026-12-29: no repetir fotos dentro del mismo video y aprovechar todas las de Pinterest que carga. Excepción: las tarjetas de "estos modelos", que vuelven a mostrar los tres pantalones. "He de decir" se deja como está.
- 2026-12-29: la foto de Sante (IMG 1339) es bootcut, no barrel, y le gusta mucho: va en el título "Bootcut". Antes de ubicar una foto, confirmar el corte del pantalón. Dijo que con esto ya "estamos dando con el video final" (versión 6, FALTA SU OK).
- 2026-12-29: "top 3 pantalones" APROBADO, con la intro A (sello rojo 2027) y sin las ideas extra. Es la base visual de los próximos top 3.
- 2026-12-29: dinámica que pidió: al aprobar cada video, analizarlo y decirle qué se puede mejorar en el siguiente. El foco es mejorar siempre. Puede pasar las métricas.
- Mejoras propuestas para el próximo top 3 (sin aprobar): mostrar el primer pantalón en los primeros 2 segundos; grabar 3 o 4 tomas propias caminando por cada prenda; remera que no sea blanca, porque el subtítulo blanco se pierde encima; más planos de detalle; sumar la ficha del outfit.
- 2026-12-29: ninguna foto o video ocupa todo el ancho con crudo solo arriba y abajo: parece mal puesto. O llena la pantalla entera, o va en marco parejo: 736 px de ancho, mismo centro, crudo en los cuatro lados, misma entrada, mismo sonido de cámara y subtítulo oscuro debajo. De a dos: 440 px cada una con margen de 80. Ya está en `escena.html` y `fotos.py` (archivos m_ y c_).
- 2026-12-29: "top 3 pantalones" cerrado y aprobado en la versión FINAL-2 (marco parejo). Partir de esta para el próximo top 3.

## Cinematic (horizontal, Osmo Pocket 3 en D-Log)

Estas reglas son aparte de las del top 3.

- 2026-12-29: sus videos cinematic son HORIZONTALES (16:9). No cambiar nunca el formato.
- 2026-12-29: cada toma elegida tiene que tener una razón dentro de la historia. Buscar su mejor ángulo, donde se ve más fachero.
- 2026-12-29: la música va primero. Cada corte, cambio y sonido cae a tiempo con ella y con lo que se ve.
- Color de referencia (tutorial que pasó, pensado para CapCut): filtro "Green Orange", saturación 30, temperatura 25, tono 3, sombras 25, negros 10, luces 20, contraste 15 a 20, nitidez y claridad 30, viñeta 2. Resultado: cielo turquesa, crema en las luces, rojos y dorados ricos, piel cálida sin pasarse a naranja.
- Referencias que pasó: apertura con ráfaga rápida en blanco y negro, cortes de 0,3 a 1 s, detalles, arquitectura desde abajo, carteles de calle, título grande y cierre calmo con el nombre.
- Criterio propio, FALTA QUE LO CONFIRME: su mejor ángulo es tres cuartos, mentón apenas arriba, pelo suelto a la vista. Evitar la cámara muy pegada (deforma) y los cuadros con los ojos entrecerrados.
- No usar cámara lenta inventada cuando hay una mano moviéndose: deja fantasma.
- 2026-12-29: primera versión de "Galerías Pacífico" RECHAZADA entera: "es lo peor que vi". Falló el color (brillante, saturado, afilado, con halo), los sonidos agregados sin contexto, la música inventada y la falta de una línea (ráfaga, tomas repetidas, saltos en el tiempo). No repetir nada de eso.
- Antes de editar, medir las referencias (luz, color, cortes) y comparar al lado. Las suyas son oscuras (luz media cerca de 0,30), casi sin blancos puros, sombras apenas verdosas, luces crema, edificios ocre y cielo turquesa.
- La historia sigue una sola línea, en el orden en que grabó, sin repetir tomas. Sin efectos de sonido salvo que los pida.
- Segunda versión (13 s) con ese criterio y el audio de su primera referencia como guía. FALTA APROBAR. Código en `formatos/cinematic/` (`color2.py` usa funciones de `color.py`; tiempos y rutas de ese video).
- 2026-12-29: segunda versión RECHAZADA: pocas tomas, no le gusta cómo sale en ninguna, faltan las tomas vistiéndose, color "poco natural, todo saturado". El color va NATURAL, sin teñir cielos ni edificios. Tres opciones en `formatos/cinematic/natural.py`, FALTA ELEGIR.
- El criterio del "tres cuartos" para su mejor ángulo queda descartado: elige sus tomas en una hoja numerada.
- En la carpeta de Drive había solo 8 clips (numerados del 0161 al 0244), ninguno vistiéndose. Antes de editar, contar los clips y avisar si faltan. Drive pagina de a 5: seguir hasta la última página.
- Orden de trabajo propuesto: 1) todas las tomas, 2) hoja numerada para que elija dónde se ve bien, 3) color aprobado en fotos quietas, 4) recién ahí el video.
- 2026-12-29: subió el resto: 80 tomas distintas (0150 a 0247, casi todas duplicadas en Drive), 16 minutos en 4K. Hay de todo: vistiéndose (0150 a 0163), perfume (0166, 0167), barbería (0171), caminata (0172 a 0202), entrada a Galerías (0203), encuentro con su acompañante (0211, 0216), coro (0221 a 0237), brindis (0241), árbol (0245, 0246), cierre de a dos (0247).
- Le mandé 48 momentos numerados con color natural. FALTA QUE ELIJA. El número de cada uno está en `formatos/cinematic/elegir.json` (toma y segundo).
- Color, en sus palabras: "que se vea cinemático, no saturado… que se vea natural… de calidad". El color de las hojas numeradas también fue RECHAZADO (gris, plano).
- Propuesta nueva: `formatos/cinematic/film.py` (D-Log a luz lineal, curva de película, saturación baja, exposición por toma). FALTA QUE LA APRUEBE.
- Su novia puede aparecer en todas las tomas en que esté.
- Color de `film.py`: le gustó en general ("luces que caigan suave es una buena forma de definirlo"); lo juzga del todo con el video terminado. Casa MÁS FRÍA: balance (.92, 1, 1.11), exposición -.3 a -.45. Su novia nunca sobreexpuesta: exposición -.5 a -.75, y aparece solo si entra en la narrativa, sin forzarla (corrige la línea anterior).
- Música: Larry June, The Alchemist o ese estilo. FALTA que pase el tema y los números de las hojas donde se ve bien.
- Selección: pidió no elegir; "fíjate con criterio donde mejor salgamos". Criterio usado: ojos abiertos, sin ceño fruncido ni muecas, evitar primerísimos planos con la lente abierta, preferir medio cuerpo, tres cuartos y perfil.
- v3 (2026-12-29, FALTA SU RESPUESTA): 37 s, 77 tomas en orden (vestirse, perfume, barbería, calle, Galerías, encuentro, coro, brindis, árbol, beso), cortes en el pulso de "60 Days" (Larry June y The Alchemist, 75 pulsos por minuto), sin efectos de sonido. Montaje en `corte.py`, render en `render.py`. Casa: balance (.915, 1.012, 1.085).
- Sobre v3: "mejoraste bastante… mejoró muchísimo". Correcciones: color de casa más suave y menos marcado ("me veo raro"); jugar con las tomas y meter efectos en los cambios (flash u otros); título al principio; nada de torso descubierto; que no titilen las luces.
- Lección: en casa cada toma tenía otro tono de pared (lila o verde) y otro brillo. Igualar siempre la pared toma por toma antes de dar el color (`ajuste` en v4/render.py). No poner seguidas tomas de la cúpula con luces de distinto color.
- v4 (FALTA SU RESPUESTA): curva suave (`film2.py`), 3 flashes en los cambios de lugar, barridos, acercamientos y rampas de velocidad, título "Cinematic Vlog" (dictó "blog"; se le avisó). Sin flash cerca de su novia.
- 2026-12-29: cinematic v4: "de nuevo mejoró, pero le siguen faltando cosas". Queda en STAND-BY a su pedido.
- 2026-12-31: RETOMADO. Primera referencia nueva de color: reel Dg-VhWzhmaH (@fedecristofari, viaje, 8,7 s, 16:9, un corte cada 0,32 s, una sola frase serif chica fija en el centro). "Ejemplo de colorización que me gusta". Va a pasar más ejemplos.
- Medido (L de 0 a 100): luz media 28 contra 58 de nuestra v4; negros en 0 contra 4; croma 10,7 contra 7. Su color: medios bajos, negro real, altas luces crema sin quemar, cielo turquesa, rojos y ocres densos, verdes oliva. El v4 quedaba lavado y gris.
- Propuesta `film3.py` (FALTA SU RESPUESTA): en casa menos contraste y pared crema (con el contraste de la calle la pared queda gris sucia y la cara oscura); en la calle no bajar más de 0,35 puntos de exposición. Prueba en fotos: `prueba3.py`. Medidor: `medir_color.py`.
- 2026-12-31: pidió verlo en video. v5 (FALTA SU RESPUESTA): mismo montaje y música que la v4 con el color nuevo en las 75 tomas, la pared de casa igualada toma por toma, sin tomas recortadas ni acercamientos en los cambios. La toma 155 salió porque el recorte tapaba el torso descubierto; entró la 156 (3,7 s).
- Lección: al acelerar una toma, usar un solo cuadro por vez. Promediar cuadros deja imagen doble (pasó con el colectivo).

## Village Polo Club: mensaje de fin de año (2026-12-29, EN CURSO)
- Pedido: un video como el de Navidad que ya hizo, pero de fin de año, alternando esas tomas con otras de la carpeta "Village Polo club" de Drive. La voz la graba Jesu.
- Referencia (`copy_….mov`): vertical 1080x1920, 39,8 s, voz en off de 30 s y cola con música, 30 tomas de producto, casi todas de 1,1 s, sin texto en pantalla. Jesu aparece del 10 al 13 con chomba roja y marrón.
- Crudos: 26 clips verticales 4K a 100 fps. Los de Jesu y la chomba naranja no están: solo dentro de la referencia.
- Promos vistas ese día en la web: packs, 3 cuotas sin interés, envío gratis desde $100.000.
- Falta: su voz grabada.
- El texto largo no le gustó ("sé más lineal, iría directo a la promo y listo"): para marcas, promo primero, sin listar prendas.
- Música: pidió navideña estilo Sinatra, muy por debajo de la voz. v1 usa provisoria "I Knew a Guy" (Kevin MacLeod, CC BY 3.0, exige crédito). La elegida es "O Christmas Tree" de Airmen of Note (Wikimedia, bloqueaba la descarga). Nivel: unos 20 dB bajo la voz.
- v1 (FALTA SU RESPUESTA): 22,4 s, 19 tomas atadas a lo que dice, cierre "Feliz 2027". Archivos en `formatos/village-fin-de-ano/`.
- Correcciones a la v1: la música no se oía; la voz acelerada y con finales de palabra cortados; la voz arranca con el video y sin silencios; subtítulos minimalistas en el medio, sin marco, letra no tan grande; tomas mejor elegidas ("bien de mierda").
- Lecciones: medir la música por encima de 300 Hz (los celulares no dan graves) y dejarla unos 14 dB bajo la voz. Avisar enseguida si el audio recibido ya viene cortado. En tomas de producto: prenda colgada con el nombre visible y acercamiento real; nada de estantes con reflejos, percheros amontonados ni prendas lavadas.
- v2 (FALTA SU RESPUESTA): voz al 90 %, música "We Wish You a Merry Christmas" (United States Marine Band, dominio público en EE.UU.). El audio original trae sílabas finales perdidas ("cada u", "acompañarno"): se le pidió otro.
- Correcciones a la v2: subtítulo demasiado grande, quiere UNA PALABRA por vez en vez de frases; música menos navideña, "más tipo neoyorquino, más Frank Sinatra". De las tomas nuevas no se quejó.
- v3 (FALTA SU RESPUESTA): audio nuevo completo, silencios sacados sin tocar palabras (`voz.py`), voz al 95 %, subtítulo de 50 px palabra por palabra, música "Off to Osaka" (Kevin MacLeod, CC BY 3.0: exige crédito en la descripción), cortes en el pulso.
- Para elegir música sin poder oírla: `elegir_musica.py` puntúa cada tema contra una descripción en palabras (modelo CLAP).
- Correcciones a la v3: la letra sigue sin gustar (va a pasar una de las que usa cuando edita); las tomas duraban mucho, quiere cambios mucho más rápidos y con el sonido; más mostrador y menos prendas individuales; en una toma se cruzaba una persona (9828, entre 3,1 y 4,2 s del crudo: NO usar ese tramo).
- Lección: revisar el video terminado ENTERO (un cuadro de cada 4), no solo el principio y el final de cada toma.
- v4 (FALTA SU RESPUESTA): 33 tomas de 0,7 s de promedio, cortes en el pulso, mayoría mostrador, estantes y percheros. Entregada sin texto, a la espera de la letra.
- Correcciones a la v4: tomas mucho mejor elegidas, pero se repetían: NO repetir tomas. La música "no tiene nada que ver"; tiene que acompañar SÍ O SÍ el timing de los cortes.
- Letras favoritas de CapCut: Mighty, Clásico, Classic, ArtDeco, SymphonyPro, Rousie, Ugly Dave, Rubik, Glifta, Optima, Tooth Nail, Leftover, Peaceful Script, Blithe, Prosecco, Poffen, Indivisible, Integral-EB, Clostan-Bd, Kabel, Montserrat.
- v5 (FALTA SU RESPUESTA): "Private Eye" (Kevin MacLeod, CC BY 3.0, exige crédito), un corte cada dos pulsos, 25 tomas únicas, zoom corto en cada golpe, Montserrat Bold 52 px. El golpe final del tema cierra el video.
- Big band real de dominio público: Airmen of Note en Wikimedia Commons (`v5/com2.json`, ej. "Sheridan Square"). El 29/12/2026 el sitio pedía esperar 10 min por descarga y no llegó a bajar.
- Correcciones a la v5: "se escucha muy robótico y la música es muy mala". Lección: NO estirar la voz (rubberband) y NO usar música hecha con instrumentos de computadora (Kevin MacLeod); solo grabaciones de músicos reales.
- v6 (FALTA SU RESPUESTA): voz a velocidad natural, sin estirar; "Art of the Groove" (Rob Walker con Brent Jensen, CC BY 4.0, exige crédito), saxo real, final real de la banda sobre "Feliz 2027"; 26 tomas únicas, cortes en los golpes.
- Correcciones a la v6: la música "no está tan mal" (se queda "Art of the Groove"); las tomas no: muchas perchas en vez de mostrador, mal estabilizadas, "mala elección de frame".
- Lección: NO acelerar crudos en mano (multiplica el temblor). Usar solo los tramos donde la cámara está quieta (`g.py` los mide), a velocidad 1 o menos, y fijar la toma (`rend7.py`). Con crudos 4K se pueden sacar primeros planos sin perder nitidez.
- v7 (FALTA SU RESPUESTA): 23 tomas, todo mostrador y estantes con ropa doblada, más dos de Jesu; sin zoom de golpe; cierre sobre la etiqueta de Village.
- Correcciones a la v7: la selección "no está tan mal", pero el plano temblaba (el original NO tiembla), algunas tomas mostraban la esquina de la mesa sin contexto (se tiene que ver la ropa) y se veía polvo.
- Lección (REEMPLAZA la de v7 sobre fijar tomas): NO estabilizar ni fijar los crudos de Jesu; mi fijado metía 3 a 6 veces más temblor. Usar su cámara tal cual, 1 de cada 3 cuadros exactos (crudos a 100 cps -> 30), sin zoom digital. `temb.py` compara contra el original.
- Polvo: evitar estantes de vidrio (9829, 9830, 9831) y la camisa negra (9830), que tiene pelusa.
- v8 (FALTA SU RESPUESTA): 23 tomas, solo mesa de ropa doblada, encuadre lleno de prendas, 3 apariciones de Jesu.
- Correcciones a la v8: "acompañarnos" sonaba sin la "s" (en la grabación se la comió); la toma del pantalón con el suéter (9823) repetida le pareció horrible: PROHIBIDA; no repetir tomas, usar todo el producto distinto y mezclarlo.
- Cómo leer sus pedidos: "menos X" es bajar la proporción, no eliminar, hasta que lo confirme. "No la uses más" sí es definitivo.
- Lección: hacer la lista de la prenda principal de cada toma y que ninguna aparezca dos veces, tampoco desde otro ángulo. Si falta una "s", se puede completar con una "s" propia de la misma grabación (`ese.py`).
- v9 (FALTA SU RESPUESTA): 23 tomas, una prenda principal distinta en cada una, mezcla de mesa, estante, percha y perchero.
- Respuesta a la v9: "regular, pero al menos no está mal como antes". El cierre no gustó: la etiqueta se veía "muy destruida". Pidió que yo elija y cambie las tomas más flojas.
- Lección: la última toma es la imagen de marca. Etiqueta sana, nítida, sin que el texto la pise ni se corte al moverse la cámara. No usar 9837 de cerca.
- Lección: antes de entregar, mirar cada toma en grande y descartar las lavadas (9849), con reflejos de vidrio (9829) o con pantalón y suéter, también en 9827 al principio.
- v10: cierre con la chomba rosa y su etiqueta colgante; salieron 9849, 9829 y 9837 de cerca.
- Respuesta a la v10: le sigue pareciendo mediocre y lo flojo son las tomas. Va a depurar y pasar mejores opciones.
- Después depuró la carpeta: borró 9823, 9835, 9836, 9837, 9841, 9842, 9847, 9848, 9849 y 9850. PROHIBIDAS esas prendas, también dentro de su video terminado (copy.mov). Pidió una versión con lo que quedó y quizás sube más.
- Lección: antes usaba el arranque de cada clip, donde la cámara está quieta. Medir el movimiento (`vida.py`) y usar el tramo donde se acerca, con temblor bajo. No es zoom digital.
- v11 (FALTA SU RESPUESTA): 19 tomas, tramos con movimiento de cámara real, 9829 y 9830 como paneos de estante.
- Combos de tipografía para títulos y cierres: ver `letras/combos/combos.md` (referencia de Jesu, 2026-12-30).
- v12 (FALTA SU RESPUESTA): igual que la v11, con el cierre en Abril Fatface + Raleway; "FELIZ" y "2027" entran con la voz.
- Respuesta a la v12: prefiere el combo de letras 2 para el cierre. Subió 6 videos sueltos a Mi unidad (fuera de la carpeta compartida): a6ce (fachada y entrada, vertical), a7fd (lo mismo, horizontal, no usado) e IMG_8204 a 8207, que pesan más de 10 MB y no se pudieron bajar hasta que los mueva a la carpeta de Village.
- v13 (FALTA SU RESPUESTA): fachada en "en Village", entrada al local en "Avenida Cabildo 1709", mesa completa en "prendas sumás"; salieron el estante azul y el perchero rojo y gris. En a6ce no usar 2,0 a 2,9 s: cruza una persona.
- Correcciones a la v13: la toma entrando al local (a6ce desde 3 s) está "muy mal": mal elegida y mal estabilizada. PROHIBIDA. Autorizó repetir la fachada en su lugar.
- Lección: no usar tomas caminando. Mirar el movimiento cuadro por cuadro (`fl.py`): si pasa de unos 5 px por cuadro o cambia de golpe, no va. En la v13 el temblor medido era el doble del resto y la usé igual.
- Fachada: solo es firme entre 0,07 y 0,80 s. `fach.py` la convierte en un recorrido lento y parejo; la cámara lenta común dejaba tirones.
- v14 (CERRADA Y APROBADA el 2026-12-30): fachada firme en "en Village" y en "Avenida Cabildo 1709"; el resto igual que la v13.
- Mejoras para el próximo de Village: (1) mirar todas las tomas y descartar antes de editar, no después; (2) grabar pensando en el guion, con ropa puesta y manos, y la fachada en buena calidad y firme; (3) definir letra y música antes de la primera versión.
- Idea de Jesu al cerrarlo: un recap del año cerraría mejor, con un audio parecido pero menos dirigido a la venta. PENDIENTE, falta guion, voz y material del año.
- Próximo proyecto: formato de fitness. Tiene muchas tomas y va a pasar referencias nuevas.

## Video de gorras (2026-12-30, EN CURSO)
- Pedido: estilo de "top 3 pantalones", fotos siempre según lo que está diciendo (historia, copa blanda, streetwear con estructura), bien dinámico y con el combo de letras 2 en algún lugar.
- v1 (FALTA SU RESPUESTA): 1:20, orden grabado, 16 fotos de su carpeta sin repetir, 5 paneles con dibujos (visera y sol, botón y costuras, formalidad, copa que se adapta, copa que suma volumen), combo 2 en los títulos (GORRA, +100, COPA, VESTITE) y el gancho tachado en el resumen. Código en `formatos/gorras/`.
- No usada: IMG_1422, tiene la marca de agua de Getty Images encima.
- El celular graba en espejo y así se queda: prefiere verse en espejo. No usar `hflip`; avisarle si un texto de la prenda queda al revés.
- Tarjetas y botones van arriba de la cabeza, nunca sobre la cara.
- 2026-12-30: v1 de gorras: "me encantó". Quiere que esta sea la BASE de una serie propia, con videos bastante parecidos, alternando algún efecto.
- Pidió: variar algunos sonidos respecto del video de pantalones; no usar siempre el mismo combo de letras, alternarlos; destacar un poco más ciertas palabras cambiando tipografía y color; que le proponga cosas distintas.
- Se ve "raro" frente a cámara. Medido: el video sin espejo lo muestra al revés de como se ve siempre, un lado de la cara recibe la mitad de luz, la visera tapa los ojos y los acercamientos lo agrandan. `muestras/luz.py` empareja la luz de toda la imagen sin tocar la forma de la cara. Eligió la opción 2: EN ESPEJO y con su luz original ("es lo que siento que es más mi cara").
- Muestra de 7 efectos enviada (título detrás, número que sube, pared de fotos, congelado, salirse del marco, papel rasgado, palabras destacadas). Eligió el número que sube y la pared de fotos ("zarpada edición").
- v2 de gorras (`formatos/gorras/v2/`): espejo, +100 que sube, pared de fotos, 12 palabras destacadas con el mismo par, sonidos variados. Respuesta: correcciones bien hechas, pero prefirió las letras de antes y le titilaba un brazo en la pared de fotos.
- LETRAS (vale esto, corrigió lo que había dicho antes): títulos GRANDES arriba con los combos de lettering que pasó, ALTERNADOS dentro del mismo video. No unificar todo en un solo par.
- Persona recortada delante de fotos: medir cuánto cambia el recorte entre cuadros en brazos y manga. Remera blanca sobre pared clara se pierde: fijar el contorno y seguirlo (`gorras/v3/brazo.py`).
- v3 de gorras (`formatos/gorras/v3/`): combos 1, 2 y 3 alternados, brazo firme. Respuesta: el lettering del comienzo (combo 1, serif crema + línea fina) "no está bueno", no se parecía al primero que probé.
- NO usar el combo 1 (Abril Fatface + Raleway) en títulos: en Village también prefirió el 2. Alternar el 2 (ancha roja + manuscrita, para el gancho y el cierre) con el 3 (gótica mostaza + condensada blanca).
- v4 de gorras (`formatos/gorras/v4/`): gancho original de la v1, combos 2 y 3. APROBADO, versión final (2026-12-30).
- CALIDAD DE LA TOMA (regla para TODOS los videos, salvo que pida otra cosa): lo que más tiene que notarse es la calidad de lo que grabó. Medir la nitidez y usar los tramos en foco, cuadro completo sin zoom agregado, nada de efectos que ensucien (grano fuerte, resplandor, golpe de zoom). Mirar cada toma a tamaño real antes de entregar.
- COLOR: claro, limpio y con contraste, nunca oscuro. El original manda: tocarlo lo mínimo, sin máscaras, curvas fuertes, viñeta ni grano. Antes de entregar, comparar original y editado a tamaño real, lado a lado: si el editado pierde detalle, está mal.
- Ejercicios: usar el momento de fuerza (el tirón, la contracción), no el de estiramiento. Entre repeticiones iguales, elegir la que más favorece y sin gente llamativa atrás.

## Top 3 telas para usar en verano (2026-12-30, EN CURSO)
- Pedido: replicar lo que gustó en "top 3 pantalones" y en gorras, todo en contexto y con lettering, pero SIN que sea idéntico: usar cosas distintas.
- v1 (FALTA SU RESPUESTA): 1:07, código en `formatos/telas/`. Lo nuevo: palabra grande detrás de la cabeza, tres retazos con borde de tijera zigzag en el primer segundo, costura que se dibuja alrededor de cada foto, corona en "el rey del verano", termómetro, camisa que se achica en la soga, y sonidos de tela, tijera, costura y agua. Se usan las 23 fotos y la grabación de pantalla, sin repetir.
- Letras: combo 2 en gancho, "Algodón" y cierre; combo 3 en "Viscosa" y "Lino". Sobre la chomba crema la manuscrita va roja con borde crema, porque la blanca se pierde.
- Lección: un hueco de más de medio segundo entre dos palabras del transcriptor puede esconder una frase repetida (pasó en la toma 1462). Volver a transcribir ese tramo solo.
- Lección: buscar los momentos en que mira al costado o para abajo y poner ahí las fotos.
- Con el panel partido, el subtítulo se ubica debajo del mentón (`c[5]` en `cara.js`).
- Falta en la carpeta: foto de un ambo o traje.
- El video de gym queda en STAND-BY: "no me convence, hay muchas cosas que faltan".
- Correcciones a la v1 (todavía la está mirando, puede sumar más): el video de las manos con la fibra es ALGODÓN y lo puse en la viscosa. MAL. Ya está pasado a "fibra natural" (algodón) y la viscosa se explica con dibujos.
- Lección: el material que se ve tiene que ser el que se nombra. Si no hay certeza de qué tela es una foto o un video, preguntar antes de usarlo.
- Correcciones a la v1 (sigue): no le gustó la letra gótica en "Lino" (el amarillo sí). Cambiada por la ancha (Syne) en mostaza, en el mismo lugar. Preguntar si "Viscosa" también cambia.
- El cierre no sonaba a final: las dos tomas de "guardá este video… servir" (1466 y 1467) terminan con la voz subiendo; "mirar la etiqueta" (1468) baja de 175 a 90 Hz. Cerrar con esa, en el orden en que lo grabó.
- Lección: la última frase del video tiene que terminar con la voz BAJANDO, aunque "guardá y enviá" quede penúltima. Medirlo con `formatos/telas/v2/tono.py` antes de elegir la toma o cambiar el orden.
- v2 (FALTA SU RESPUESTA): 1:08.
- Sobre la v2: duda de la parte "Obviamente cualquier tela… que no sea tan grave" después del gancho: la siente pesada para quien todavía no está enganchado y alarga la intro. Pidió verla en la mitad para decidir si queda o la saca.
- v3 (FALTA QUE ELIJA): A con esa parte entre algodón y lino (1:08), B sin ella (1:00). `v3/orden.py` reordena bloques ya hechos sin volver a renderizar todo.
- Lección: después del gancho, ir directo al puesto 1. Las explicaciones generales, más adelante o afuera.
- 2026-12-31: "top 3 telas" CERRADO Y APROBADO en la versión B de la v3 (1:00, sin la explicación general; "Viscosa" quedó en gótica). Base visual del próximo top 3, junto con gorras.
- Mejoras propuestas para el próximo top 3 (sin aprobar): grabar la frase final con tono de cierre; tomas propias de detalle tocando la tela o la prenda; nombrar cada foto con lo que muestra; remera que no sea blanca.

## Recap del año 2026 de Village Polo Club (2026-12-31, EN CURSO)
- Pedido: recap vertical, con voz que va a grabar después (tono parecido al de fin de año, menos venta). Que predominen las tomas del local. Primero invierno, después verano. El señor (Jorge, el dueño) en los primeros cuadros. Belu, Jorge y Jesús parejos; Carlos es quien menos aparece.
- Tomas estáticas, sin zoom, sin perder calidad. Transiciones entretenidas. Subtítulos dinámicos, tal vez, cuando esté el guion.
- v1 (FALTA SU RESPUESTA): 35 s, sin voz ni texto, código en `formatos/recap-2026/v1/`. 60 cuadros por segundo: lo grabado a 100 queda en cámara lenta pareja. Los cortes caen en los pulsos de "Art of the Groove" (Rob Walker con Brent Jensen, CC BY 4.0, lleva crédito).
- Transiciones: empuje, puertas que se abren, rayas de camisa para pasar de invierno a verano, y la cortina real del probador.
- Los videos ya publicados tienen subtítulos pegados: se usa la parte de arriba a tamaño real y abajo asoma la toma siguiente, que sube y la tapa. Así no hay que acercar.
- Los videos grabados en modo selfie (gorra) vienen espejados: darlos vuelta para que la gorra se lea bien.
- La persona del sweater marrón (IMG_8677) también es Belu, confirmado por Jesu.
- Referencia que pasó para el recap: contador "0/365 days" fijo sobre muchas tomas cortísimas, arranque quieto de 3 segundos y cortes al golpe. "No copiarla idéntico, pero algo por ahí". Pidió que se le presente algo terminado para construir desde ahí.
- v2 (FALTA SU RESPUESTA): 30 s, código en `formatos/recap-2026/v2/`. "Un año en Village" + contador de días que avanza al pulso, con una costura roja que se completa hasta 365. Arranque quieto con Jorge mientras la música se queda sin bajo; entra el golpe y corren las tomas. Descansos de 1 segundo en las personas y ráfagas de medio pulso en las prendas. Cierre con los cuatro y "Gracias 2026" en combo 2, sobre la fachada, sin tapar la vidriera.
- La música se elige por tramo: buscar dónde se va y vuelve el bajo, y poner ahí el arranque y el final.
- Respuesta a la v2: la música está bien (el audio se puede grabar pensando en ella). El ritmo de los cambios le pareció "horripilante" y las letras "nada que ver" con la marca. Pidió cambios mucho más sutiles, con timing e interesantes.
- Error medido en la v2: la canción va a 72 negras por minuto y se cortaba al doble (143), con unos 45 ms de atraso. Antes de cortar, comprobar el tempo real por autocorrelación y el ataque del golpe en la onda. No confiar en el primer detector. Cortar un cuadro antes del ataque.
- LETRAS DE VILLAGE: usar las de la marca, nunca combos ajenos (ni el 2) salvo que lo pida. Cartel: serif gruesa tipo Clarendon (Besley 800, mayúsculas, algo separada). Etiquetas y perchas: romana fina en mayúsculas espaciadas (EB Garamond). Títulos de la web: Bitter. Colores: azul noche y blanco.
- v3 (FALTA SU RESPUESTA): 36,7 s, código en `formatos/recap-2026/v3/`. Tomas de 1,7 s (algunas de 0,8 y dos de 3,3), fundidos cortos al empezar cada idea y corte seco solo dentro del mismo tema (perchero, traje; camperas). Tarjeta azul con la marca debajo de Jorge, que además tapa los subtítulos pegados sin acercar. Contador chico que cambia una vez por toma.
- Los videos ya editados traen cortes propios: buscarlos antes de elegir el tramo, porque caen fuera de ritmo.
- Respuesta a la v3: "no está mal, le falta ritmo, muy lento". Aclaró que la v2 no era una locura: estaba FUERA DE RITMO. Quiere muchos cortes, pero clavados en el golpe. No confundir "sutil" con lento.
- Después pidió más producto y el doble de cortes: 84. Dijo que en este video se pueden repetir ciertas prendas si queda mejor.
- v4 (FALTA SU RESPUESTA): 34,5 s, 84 cortes secos, código en `formatos/recap-2026/v4/`. Patrón por compás: larga (persona o gesto), corta-corta (local), ráfaga de cuatro fotos, corta-corta; al final, 16 fotos seguidas antes de la fachada. Cada corte usa el instante medido del golpe (`golpes.py`), no la grilla; las ráfagas parten en dos el tramo entre golpes.
- Fotos de producto: la tienda web tiene unas 96, de estudio, 1024x1537 (cambiar `-480-0.webp` por `-1024-1024.webp`). A ancho completo quedan nítidas, con franja azul abajo. En ráfaga, elegir seguidas las del mismo modelo y pose: parece que la prenda cambia sola.
- Respuesta a la v4: NO al fondo azul ("no es estético, corta"), NO a las fotos de la web ("desentonan") y NO a mezclar velocidades (las fotos cambiaban más rápido que los videos: "todo a destiempo"). Quiere el contador más parecido a la referencia, incluso con la misma tipografía.
- REGLA DE RITMO: un solo pulso. La referencia sostiene casi la misma duración en todas las tomas (unos 0,2 s) después de un arranque quieto. No mezclar largas, cortas y ráfagas.
- Contador de la referencia: tres renglones al centro, "thankyou 2026" (Work Sans), "N/365" (parecida a Work Sans, más fina y apretada), "DAYS" (tipo Noto Serif). El número corre sin parar. En español: "gracias 2026", "DÍAS".
- En este video no importa que el contador pise la cara de Belu (lo dijo).
- v5 (FALTA SU RESPUESTA): 38,9 s, 84 cortes, solo video a pantalla completa, código en `formatos/recap-2026/v5/`. Jorge abre 1,7 s y después cada toma dura media negra (0,41 s). `limpia.py` borra las palabras pegadas de los videos ya publicados: en Jorge, con el mismo fondo de un cuadro vecino; en las chombas, copiando la tela de al lado. Donde hay bordes cruzados se nota: cambiar la toma.
- Revisar los saltos grandes que no coinciden con un corte propio: son cortes internos del video de origen.
- Respuesta a la v5: "el ritmo está perfecto", "el contador está bien". Quedan CERRADOS: 84 cortes parejos de media negra y contador de tres renglones. Pidió terminar con el local de noche y el guion.
- v6: cierre con la fachada de noche a media velocidad, para que el cartel no se corte. Falta su voz.
- Guion propuesto (FALTA SU RESPUESTA): "Trescientos sesenta y cinco días. / Un año entero de levantar la persiana, prender las luces y esperar a que entres. / Arrancó con frío: camperas, sweaters, y vos buscando algo que abrigue y que además quede bien. / Después salió el sol y dimos vuelta el local: lino, chombas, camisas livianas. / Cambió la ropa. Lo que no cambió es lo que hacemos hace cincuenta años: recibirte, escucharte y ayudarte a elegir. / Por cada vez que cruzaste esa puerta, gracias. / Nos vemos en el 2027."
- Respuesta al guion: le gusta más el final ("Cambió la ropa... gracias. Nos vemos en el 2027") que el principio y la mitad. Lo que funciona es hablarle al cliente de lo que vivió con el local, no enumerar tareas ni prendas.
- Guion 2 (FALTA SU RESPUESTA): "Este año cruzaste nuestra puerta por mil motivos. / Por un casamiento. Por un trabajo nuevo. Por un regalo a último momento. O porque pasabas, y entraste a mirar. / En invierno viniste por un abrigo, y te quedaste charlando. / En verano volviste por una camisa, y ya sabíamos tu talle." + el mismo final.
- Respuesta al guion 2: mezclarlo con la tienda online y NO hacer tanto énfasis en los 50 años. Dato suyo: es el primer local a la calle de Village y abrió en 2026, aunque fabrican hace mucho.
- Guion 3 (FALTA SU RESPUESTA): "Hace años que hacemos ropa. Pero este año, por primera vez, abrimos una puerta a la calle. / Y entraste. / Por un casamiento, por un trabajo nuevo, o porque pasabas y te quedaste mirando. / En invierno viniste por un abrigo. En verano volviste por una camisa. / Y cuando no podías venir, entraste por la tienda online. / Cambió la ropa. Lo que no cambió son las ganas de recibirte, escucharte y ayudarte a elegir. / Por cada vez que cruzaste esa puerta, o entraste desde tu casa, gracias. / Nos vemos en el 2027."
- Respuesta al guion 3: sacar "Y entraste". Prefiere agradecer directo por comprar y por cada interacción.
- Guion 4 (FALTA SU RESPUESTA): "Hace años que hacemos ropa. Pero este año, por primera vez, abrimos nuestro local a la calle. / Y queremos agradecerte. / Por cada compra, en el local y en la tienda online. / Por cada mensaje, cada comentario y cada consulta. / En invierno viniste por un abrigo. En verano volviste por una camisa. / Cambió la ropa. Lo que no cambió son las ganas de recibirte, escucharte y ayudarte a elegir. / Gracias por ser parte de este año. / Nos vemos en el 2027."
- Voz recibida (Drive, "Fin de año vpc.m4a", 30 s). Dice "el año pasado" donde el guion decía "este año": avisado. Pidió: audio corrido sin silencios largos (salvo pausas que sirvan), que el video dure lo que dura la voz, subtítulos minimalistas y chicos, y palabras clave animadas o con combos de letra PROPIOS, no solo los que él cargó, en armonía con los colores.
- v7 (FALTA SU RESPUESTA): 28,2 s, código en `formatos/recap-2026/v7/`. Mismo pulso y contador; 58 cortes en vez de 84, tomas ordenadas por lo que dice (Jorge en "agradecerte", abrigos en "invierno", camisa blanca en "camisa"). "En verano" y "Nos vemos" caen justo en un corte.
- Letras de la v7: base Work Sans chica (la del contador); claves en Instrument Serif itálica, manuscrita Allura que se escribe sola, y Besley (cartel) que se prende letra por letra en "LOCAL A LA CALLE" y "2027". "ropa" cambia de letra; "tienda online" se tipea. Crema, camel claro y celeste.
- Respuesta a la v7: NO le gustaron los subtítulos ("sacalos directamente"). Pidió cortar más los silencios, también entre palabras, sin acelerar la voz; si queda alguno, que sea mínimo. Graba espaciado para que se entienda, no porque quiera las pausas.
- REGLA DE VOZ: por defecto, sacar todos los silencios de la grabación (unos 0,09 s entre palabras y 0,17 s entre frases), sin estirar ni acelerar. No dejar pausas "a propósito".
- v8 (FALTA SU RESPUESTA): sin subtítulos, 25,8 s, 52 cortes, código en `formatos/recap-2026/v8/` (`voz10.py` saca los silencios).
- Respuesta a la v8: no objetó la voz ni la falta de subtítulos. Pidió una animación en "nos vemos en el 2027": festejo o entrada del 2027 en números, y que desplace a "gracias 2026".
- v9 (FALTA SU RESPUESTA): 26,6 s, código en `formatos/recap-2026/v9/`. `fin27.py`: el 2027 baja girando con la letra del contador, empuja "gracias 2026 / 365/365" y ocupa su lugar; el 7 frena en un golpe, sobre la voz, y saltan papelitos crema, camel, celeste y rojo. No tapa el cartel. Cierre 0,8 s más largo.
- 2026-12-31: recap CERRADO Y APROBADO en la v9 ("Terminado"). Quedó "el año pasado" como lo grabó.
- Mejoras propuestas para el próximo (sin aprobar): tener la voz antes de armar las imágenes; filmar tomas propias de clientes y de la tienda online.

## Próximos top 3 y videos a cámara: su respuesta a las mejoras (2027-01-01)
- SÍ: grabar la última frase bajando la voz, con tono de cierre.
- NO pedirle tomas propias de detalle: prefiere referencias externas, le parecen más dinámicas y enganchantes, y muchas veces no tiene la prenda.
- NO pedirle que evite la remera blanca: se cambia el color de la letra. Elegirlo según la ropa que lleve puesta.
- Estas dos respuestas reemplazan las mejoras propuestas al cerrar "top 3 telas".

## Top 3 combos de color (2027-01-01, EN CURSO)
- Referencia suya: reel DhqLqughcxU de @soyandresldelacampa, "5 tríos de colores que combinan perfecto". Le gusta la edición. Solo se pudo ver la tapa: Instagram no entrega el video. En la tapa: habla a cámara y flotan tarjetas claras de esquinas redondeadas, algo inclinadas, cada una con un conjunto recortado sin persona; título amarillo en dos letras opuestas (ancha pesada + serif itálica).
- Lo graba el 2027-01-02. Guion propuesto en el chat (FALTA SU RESPUESTA): tríos de verano blanco/beige/chocolate, celeste/crudo/azul marino, bordó/crudo/marrón.
