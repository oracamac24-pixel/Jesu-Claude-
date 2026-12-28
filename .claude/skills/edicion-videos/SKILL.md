---
name: edicion-videos
description: Edita videos verticales hablados a cámara (Reels, TikTok, Shorts) y miniaturas de YouTube con un método paso a paso. Usar al editar un video, elegir estilos o cargar la marca.
---

# Edición de videos, paso a paso

El método es fijo. La identidad (letras, colores, sonidos y gustos) está aparte, en `marca/`, y es de quien
usa la skill. Los textos, fechas y nombres de los ejemplos son de relleno: cambiarlos siempre.

## Primera vez: cargar la marca

Si `marca/reglas.md` dice "(sin completar)", hacer esto antes de editar. Pedir todo junto, en un solo mensaje:

1. **Letras**, hasta cuatro: `principal` (títulos y subtítulos, gruesa y legible), `elegante` (cursiva fina, para la
   palabra clave), `manuscrita` (firma) y `nota` (escrita a mano). Guardarlas con ese nombre en `marca/letras/`.
2. **Colores**, tres: `acento` (claro, resalta), `fuerte` (oscuro, el de la marca) y `oscuro` (casi negro). Van en
   `marca/marca.json`, como `#1A2B3C`.
3. **Sonidos**: `pop`, `click`, `foto`, `swoosh` y `tipeo`, con ese nombre en `marca/sonidos/`. El código saca el silencio
   del comienzo y encuentra el golpe solo. Si uno suena fuerte, bajar su número en `volumen`.
4. **Referencias**: de 3 a 5 videos que le gusten, y qué le gusta de cada uno. Mejor el archivo o una grabación de pantalla,
   en `marca/referencias/`: los enlaces no siempre se pueden abrir. Si uno no abre, decirlo y no adivinar qué muestra.
5. **Reglas**: completar `marca/reglas.md` con sus palabras.
6. `python3 marca.py muestra` revisa todo y arma `marca/muestra.jpg`. Mostrársela y pedir el visto bueno. Mirar si la
   letra trae `¿ ¡ ñ` y tildes; si no, reformular las frases o usar otra letra para esos signos.

**Cómo leer una referencia.** Mirar los cuadros y medir: cómo empieza, cada cuánto cambia la imagen, cómo son los subtítulos, qué
efectos y sonidos usa, colores y cierre. Pasarlo a códigos del catálogo y anotar en `marca/reglas.md` lo que se repite entre
todas. Mostrarle ese resumen en pocas líneas y que lo confirme. Lo que ningún código cubre se arma aparte, con un cuadro de
muestra antes. Se toma la manera de editar, no el contenido: no copiar textos, guion, logo ni material ajeno.

Lo que falte se reemplaza por una letra libre, y sin sonido. Avisarlo. Si no manda sonidos, ofrecer buscarlos de uso libre.
Cada corrección que haga se anota en `marca/reglas.md`, para no repetir el error. Si la skill se usa en una carpeta que
se borra al terminar, devolverle la carpeta `marca/` completa para que la guarde.

## Según lo que pida

- **"Mostrame los estilos"**: `menu.html` y `catalogo.js`, juntos. Si no puede abrirlo, listarlos en el chat.
- **Pide por número**: contar de corrido en `GUIA`, al final de `catalogo.js`, y confirmar los nombres en una línea.
- **Video + códigos** (H1 C1 X2): el proceso, con esos códigos.
- **Video sin códigos**: mirarlo y proponer UNA mezcla, cercana a sus referencias, con el motivo en una línea. No hacerle elegir de todo el catálogo.
- **Reseña de un producto** o **serie con opciones que se revelan**: ver los formatos listos.
- **Va a grabar**: vertical, buena luz, pared lisa con aire arriba de la cabeza. Repetir cada frase hasta que salga.

## Proceso

1. **Mirar.** `ffprobe`, cuadros con `ffmpeg` y `python3 herramientas/transcribir.py VIDEO CARPETA`. Revisar uno por uno
   los nombres y las marcas. Si un cartel o etiqueta se lee al revés, la cámara grabó espejado: `"espejo": true`.
2. **Cortar y mostrar el corte.** Escribir `tramos.json` y correr `python3 herramientas/cortar.py tramos.json CARPETA`.
   - Queda la última toma limpia de cada frase. No reordenar las tomas sin avisar.
   - Sacar el aire, sin comerse finales de palabra. Resolver cada `REVISAR` y `AIRE`, y volver a transcribir el corte:
     tiene que decir lo mismo.
   - **Frenar hasta que apruebe el corte.** Todos los tiempos que siguen dependen de él.
3. **Storyboard, y frenar.** Tabla: segundo, qué dice, qué se ve, código, sonido. Sumar un cuadro fijo real por estilo:
   en palabras no se imagina. Si duda del comienzo, dar dos o tres opciones en imagen. Pedir acá el material que falta.
   **No renderizar todo hasta que lo apruebe.**
4. **Armar** con "Código de los efectos" o un formato listo. Lo que pasa detrás de la persona se compone en este orden:
   fondo, gráfico, persona recortada.
5. **Poner los sonidos.** Uno por cada cambio en pantalla, en el cuadro en que el cambio ya se ve y no en el que se programa.
   El swoosh cansa: una vez, o pocas y separadas.
6. **Controlar.** `python3 herramientas/controlar.py final.mp4` y mirar los cuadros: cara tapada, texto cortado, bordes del
   recorte, ortografía, sincronía. Transcribir el final y compararlo con el corte. Corregir antes de entregar.
7. **Entregar** MP4 H.264, 1080x1920, 30 fps, más una vista previa liviana. No pisar el original ni las versiones anteriores.
8. **Corregir.** Cambiar solo lo que pidió y decir en qué segundo está. Si lo aprueba y lo va a repetir, guardar el
   formato en `marca/reglas.md`.

## Reglas fijas

- El gancho se entiende desde el primer cuadro. No adelantar ahí lo que se revela después.
- Nunca tapar la cara.
- Todo centrado y en zona segura. En 1080x1920: libres unos 220 px arriba, 400 abajo y 150 a la derecha.
- Un solo efecto protagonista (X) por idea, de alrededor de un segundo. Nunca dos juntos.
- Cada gráfico entra con la palabra que ilustra. Si no ilustra nada, se saca. Simple le gana a cargado.
- Un solo estilo de subtítulos (C) y un solo acabado (G) por video. Mirar que se lean sobre cada fondo.
- Volumen entre -16 y -14 LUFS, con los efectos debajo de la voz.
- Música solo con licencia, o la pone la persona en la app.
- Fotos: primero las propias. Si faltan, de uso libre, y avisar cuáles se usaron.
- En capturas de chats o comentarios, tapar nombres y fotos de terceros.
- No inventar datos, métricas, comentarios ni resultados. Verificar fechas y cifras antes de escribirlas en pantalla.
- Canjes y colaboraciones: recordar la etiqueta de publicidad y no atribuirle a la marca nada que no se haya confirmado.

## Código de los efectos

`efectos/escena.html` tiene 57, por código (los A están abajo). Cada uno dura 3,8 s; usar el tramo que haga falta.
Necesitan `ffmpeg`, Playwright con Chromium y, en Python, `onnxruntime`, `opencv-python-headless` y `numpy`.

1. `python3 efectos/preparar.py VIDEO CARPETA --desde SEG [--foto F] [--foto2 F] [--logo F]` recorta a la persona cuadro
   a cuadro, reconstruye el fondo y copia la marca.
2. Editar los textos en `CARPETA/escena.html` (es una copia, no tocar la de la skill).
3. `node efectos/render.js CARPETA H1,X1` deja un MP4 mudo por código. Si avisa `FALTA`, falta ese archivo en la carpeta.
4. Unir con `ffmpeg` sobre el audio original. S1 a S3 y M4 se resuelven en el audio: acá solo está su parte visual.

- `--texto 0.18 0.25` si la toma ya trae subtítulos: franja que ocupan, de 0 a 1 del alto. Revisar `CARPETA/fondo.jpg`.
- `foto` se usa en E1, E2 y E3; `foto2` en E1; `logo` en H7, L2, B5, E1, M2, T1, T2 y T3. Pedir imágenes grandes.
- E3 es una recreación: nunca ponerle el nombre de un diario real.

## Edición avanzada (A1 a A5)

En `efectos/avanzado/`. Sale con la voz original, ya cortada y sincronizada.

1. Copiar `plan-ejemplo.json` y cambiar todo: video, tramos en segundos y subtítulos (segundo del original, texto y `1` si
   va en color de acento).
2. `python3 efectos/avanzado/preparar.py plan.json CARPETA`. Tarda cerca de un minuto cada 15 segundos de video.
3. `node efectos/avanzado/render.js CARPETA 10,60,120` saca cuadros sueltos. Sin números, deja `CARPETA/final.mp4`.

- `texto`: `[0.17, 0.26]`, franja con subtítulos quemados. No ponerlo si la toma está limpia.
- `mapa`: nombre, longitud y latitud. `llega` es el segundo en que nombra el destino.
- `escucha`: segundo donde está en silencio, con los ojos abiertos. Lo usan los clones que miran.
- `fondo_de`: número de escena (desde 0) con la cámara quieta, para reconstruir el fondo.
- A3: `cambio` es el segundo en que deja de hablar el clon de la izquierda y sigue el de la derecha.
- A4: corta solo las pausas de más de 0,2 s. Dejar aire después de una frase importante.
- A5: `fondos` son los cuatro cambios, en segundos desde el inicio de la escena.
- `"muestra": true` agrega la toma original (A2) o la onda (A4). Es para explicar el efecto, no para un video final.
- El pelo suelto deja algo de borde sobre fondos claros: mirarlo antes de entregar.

## Formato listo: reseña de producto

En `efectos/resena-producto/`. Un reproductor de música avanza mientras la persona cuenta el producto por partes. Nació para
fragancias (salida, corazón y fondo) y sirve para todo lo que tenga etapas o ingredientes.

Orden: toma limpia con una foto por cada cosa que nombra; entra el reproductor con el nombre; cada parte con su foto y la barra
que avanza; el corazón se prende cuando dice qué le gustó; título y fotos si hay algo extra; cierre con el reproductor.

1. `CARPETA/corte.mp4` aprobado y `CARPETA/fotos/`.
2. Copiar `plan-ejemplo.json` y cambiar todo, en segundos del corte. `cortes` los imprime `cortar.py`; `pistas` es
   `[desde, nombre, rótulo, foto]`; `avance`, `[segundo, % de la barra]`; `corazon`, `[aparece, se prende]`.
3. `python3 efectos/resena-producto/resena.py plan.json CARPETA cuadros 45 90 215` deja `cuadros.jpg`. Sin `cuadros` hace
   `final.mp4` y `vista-previa.mp4` en un par de minutos: correrlo en segundo plano.

- Comienzo simple, sin letras gigantes. La tapa del reproductor es el producto, no la cara.
- Los sonidos salen solos del plan, alineados al cuadro.
- Ingredientes y datos: solo los que dice la persona o la etiqueta.

## Formato listo: serie de combinaciones

En `efectos/serie-combinaciones/`. Pensado para "cómo combinar un color"; sirve para series con varias opciones que se revelan.

Orden: título de tres líneas sobre un muro de fotos que se mueve; pedido de guardado que se tipea; revelación del tema; por qué;
tarjetas "?"; opciones 1/4 a 4/4 con su collage de fondo; tip final y palabra para comentar.

1. `CARPETA/voz.mp4` (el corte aprobado), `CARPETA/palabras.json` (de `transcribir.py` sobre ese corte) y `CARPETA/fotos/`, en jpg.
2. Copiar `plan-ejemplo.json` y cambiar todo. `lineas` son las tres del comienzo, `rotulo` el nombre de las tarjetas "?".
3. `python3 efectos/serie-combinaciones/serie.py plan.json CARPETA cuadros 20 50 190` deja `cuadros.jpg`: mostrarlo antes del
   render. Sin `cuadros` hace `final.mp4` y `vista-previa.mp4`: unos 4 minutos por minuto de video, en segundo plano.

- Sin spoilers: el tema no se nombra al comienzo y cada opción se ve recién cuando la dice.
- Muro: unas 28 imágenes. `recortes` saca pedazos de los collages.
- Si falta un collage, `"foto"` acepta cuatro fotos y lo arma, con `muestra` para el color.
- `collages` dice dónde se corta cada uno, para que entre foto por foto.
- `correcciones`: número de palabra (desde 0) y cómo se escribe. `manuscritas` y `cursivas`: palabras en otra letra.
- `letra` en una escena cambia el color de los subtítulos.
- `"quitar": {"de", "a", "x", "y"}` borra del recorte un objeto oscuro de la pared pegado al pelo.
- No cambiar el color real de la ropa o del producto.

## Miniaturas de YouTube

`efectos/miniaturas/` tiene tres diseños: **1** drama (fondo, personaje y la persona), **2** dato (número gigante) y
**3** curiosidad (logo grande y la persona). Entregar opciones, con un título para cada una.

1. Copiar `plan-ejemplo.json` y cambiar textos e imágenes. `yo` es una foto, o `[video, segundo]`.
2. `python3 efectos/miniaturas/miniaturas.py plan.json CARPETA`.

- Hasta cuatro palabras. El título completa la idea, no la repite.
- Ojos abiertos y expresión clara. Mejor una foto que un cuadro de video.
- `"texto_quemado": 0.26` si el cuadro trae subtítulos arriba de la cabeza.
- Abajo a la derecha va la duración: no poner texto ahí. Mirarlas también a 200 px de ancho.

## Mezclas de partida

| Video | Mezcla |
|---|---|
| Hablado a cámara, contar algo aprendido | H1 C1 L1 V1 M1 S2 G1 |
| Tutorial o paso a paso | H4 C1 L3 V3 M2 S2 G2 |
| Contar una historia | H7 C1 E1 E2 E4 T3 Z2 M4 S2 G1 |
| Mostrar resultados propios | H5 C1 P1 P2 M1 S2 G1 |

## Origen

Los estilos marcados `visto` en el catálogo se describieron, con palabras propias, a partir de un video público de @brandnat en
TikTok. Los marcados `propio` se agregaron para completar cada categoría.
