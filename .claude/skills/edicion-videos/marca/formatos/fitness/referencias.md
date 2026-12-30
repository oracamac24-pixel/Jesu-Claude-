# Formato fitness: referencias de Jesu (2026-12-30)

Se copia la manera de editar, nunca las tomas. Excepción pedida por Jesu el 2026-12-30: usar el audio de una referencia en el video de gym.

## A. Ráfaga en blanco y negro (reel DheLbLzOaTw, 7,1 s)
- 33 tomas, 0,2 s cada una (la más larga, 0,3 s). Sin transiciones, corte seco.
- Blanco y negro oscuro, negros algo lavados, leve grano.
- Letra serif blanca muy chica, fija en el centro. Dos frases en todo el video; la segunda se completa por partes.
- Mezcla entrenamiento con vida: cielo, comida, suplemento, correr, bici. Mezcla primer plano y plano abierto.
- Música cantada, unos 123 golpes por minuto. Muchos cortes caen cerca de un golpe, no todos.

## B. Frase y golpe (reel DgavTH0xEv4, 15,3 s)
- Voz motivacional. La frase aparece palabra por palabra sobre negro total, con la voz.
- Entre frases, ráfagas de 4 o 5 tomas de 0,13 a 0,3 s. Termina con una toma larga y calma de 1,3 s.
- Serif condensada, blanco y rojo oscuro. Cambian tamaño y posición, alguna palabra va en vertical.
- Color muy oscuro, piel cálida, acentos rojos (zapatillas y pared) que combinan con la letra.
- Más de la mitad del video es texto sobre negro: necesita pocas tomas. Repite algunas (Jesu no quiere repetir).

## C. Reel DgXyqN6h69F: NO VISTO
Instagram no lo muestra fuera de la app. Falta que Jesu lo suba al Drive o lo describa.

## Video 1 (gym)
- v1 (2026-12-30, FALTA SU RESPUESTA): 16 s, 26 tomas distintas de los 27 archivos de "Video gym Life 1". Código en `v1/` (`plan.py` tiempos en pulsos, `ext.py` recorte vertical, `fin.py` color y texto, `son.py` audio).
- Estructura: placa, frase palabra por palabra sobre negro con música tranquila, ráfaga de 0,2 a 0,4 s cuando entra el golpe, "una más / otra más / la última", cierre lento de 1,6 s con "Viniste igual.".
- Texto propuesto (no es suyo, FALTA QUE LO APRUEBE): "Nadie ve los días que no tenías ganas, pero viniste igual". Letra: Instrument Serif angosta, blanco y rojo oscuro.
- Color: oscuro, casi sin color salvo piel y rojos. Ojo: la sombra de la gorra se vuelve violeta bajo los ojos; `fin.py` lo corrige sin tocar luz ni textura.
- Música: "Yup" (Tricky Diesel, 150 pulsos por minuto, CC BY 3.0, exige crédito), desde 77,52 s: la calma y la explosión ya están en el tema.
- No había voz grabada. Mejora ofrecida: que grabe la frase.
- Correcciones a la v1: prefiere el audio de una de las referencias (si hace falta graba, no tiene problema); el color "no me gustó nada, no se pronuncia nada", quiere calidad, contraste, luces; sacar la toma donde acomoda la cámara (era la más larga). Mientras se hacía la v2: "no sobresatures los colores".
- Regla: NUNCA usar tomas donde prende, apaga, mira o acomoda la cámara (principio y final de cada archivo).
- Color de la v2 (`v2/col.py`): fondo oscurecido con la silueta recortada (RVM), luz sobre el cuerpo, volumen en los músculos, lámparas encendidas, violeta y lima casi neutros, piel y rojos naturales SIN saturar de más.
- Dijo que pasó el material en D-Log, pero los archivos del Drive llegaron con color normal (negros en 0, blancos al tope, etiqueta bt709; 10 bits en los del Pocket 3).
- v2 (2026-12-30, FALTA SU RESPUESTA): 15,3 s, 22 tomas, audio completo de la referencia B (discurso en inglés: "If you don't fail, you're not even trying…"), palabras sincronizadas, cortes en los golpes. El audio no es propio: conviene usar el audio original dentro de Instagram.
- Sobre la v2: "entendiste mejor el sentido de la idea". Correcciones: los cortes no van a la par del sonido ("que cada tan quede justo con el cambio de imagen, muy preciso"); el color "nefasto". No sabe cómo explicar el color que quiere: mostrarle opciones numeradas y pedirle una captura de ejemplo.
- Lección de cortes: NO usar los tiempos de la transcripción (se corren hasta 0,16 s). Marcar cada golpe en el espectrograma (salto de energía arriba de 1500 Hz) y cortar en ese cuadro. Ninguna imagen cambia sin un sonido o palabra debajo. Al final, medir en el archivo exportado: diferencia máxima de medio cuadro.
- Golpes del audio B: 1,564 1,788 1,976 2,167 2,374 / 4,765 4,972 5,165 5,352 5,556 / 8,778 8,990 9,178 9,365 9,559 / 14,523.
- Lección de color: no recortar ni oscurecer el fondo por separado (queda artificial). Curva de película (AgX, como `cinematic/film.py`), exposición igualada por la piel, blancos que llegan a blanco, y bajar violeta y lima sin tocar el brillo.
- v3 (2026-12-30, FALTA SU RESPUESTA): 18 tomas, color 1 "cálido con contraste". Se mandó lámina con 4 colores (cálido, natural, frío, blanco y negro) para que elija.
- Sobre la v3: eligió el color 3 (frío, sombras azules) "para ver". Sintió las tomas borrosas o con zoom: "lo que más tiene que notarse acá es la calidad de la toma. Siempre, en todo lo que hagamos".
- v4 (2026-12-30, FALTA SU RESPUESTA): tomas elegidas por nitidez medida en la persona (`nit.py`, `med.py`, `pre.py`), sin zoom agregado, sin golpe de zoom en los cortes, casi sin grano ni resplandor.
- Tomas con foco flojo, evitar: d0989, d0991, d0988, d0987, x1600. Las más nítidas: i0311, i8259, x87CF, d0999, d0004, d0986, d0922.
- Sobre la v4: el color "sigue sin gustarme tanto", algunas tomas buenas y otras no. Pidió escenas donde se vea más marcada la espalda o la zona que esté entrenando. Pasó referencia de color: reel DgKc1Qlubpt.
- COLOR DE REFERENCIA (DgKc1Qlubpt, ajustes de Fotos del iPhone): exposición -50, altas luces -10, contraste +20, brillo -40, punto negro +10, saturación sin tocar. Gym oscuro, piel cálida, LED vivo. Curva medida en `v5/col.py`: medio 0,19 pasa a 0,04; piel 0,39 pasa a 0,18.
- Adaptación a su gym (más claro que el de la referencia): paredes y techo violáceos a la mitad de luz, piel a 0,27 en todas las tomas, sombras abiertas solo en las de remera negra para que se lea la espalda.
- Dónde se marca cada zona: espalda d0992 18,4 s (remo) y d0921 2,5 s y d0922 2 s (jalón); hombro d0990 21,9 s; brazo y pecho d0001 16,8 s; piernas i0311 24,7 s e i8259 20,6 s.
- v5 (2026-12-30, FALTA SU RESPUESTA).
- Sobre la v5: "se ve muy mal, pierde muchísima calidad, pixelado, muy oscuro, no me gusta que se vea oscuro, es todo lo contrario lo que quiero". NO usar el look oscuro de DgKc1Qlubpt.
- Lección: comparado a tamaño real, el original de la cámara estaba perfecto y la edición lo arruinaba (curva fuerte, máscaras de color, desenfoques, viñeta). Los archivos no son D-Log: vienen con color normal.
- v6 (2026-12-30, FALTA SU RESPUESTA): se parte del original y se toca lo mínimo (`v6/col.py`): luz y blanco apenas corregidos por toma, contraste suave, violeta y lima más calmados, sin máscaras ni efectos, exportado a 25 Mbps.
- Sobre la v6: prefiere el remo (d0992) "porque se me ve muy bien la espalda", aunque el foco sea más suave. No le gustan algunas de las tomas elegidas: va a mirar sus videos y pasar capturas o el minuto exacto de las que le gustan. ESPERAR ESA LISTA antes de cambiar el resto.
- v7 (2026-12-30): vuelve el remo, segundo 18,1, en el hueco largo de la primera ráfaga. El resto igual que la v6.
- Sobre la v7: el remo con la espalda estirada muestra la piel con demasiado detalle y no le favorece. Pidió el momento del tirón, un poco más adelante.
- v8 (2026-12-30, mismo código que la v7): remo desde el segundo 13,42, del hombro contraído al codo atrás.
