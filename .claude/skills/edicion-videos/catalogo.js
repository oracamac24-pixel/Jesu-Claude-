// Única fuente del catálogo: la lee Claude y también menu.html.
// Cada estilo: [código, nombre, descripción, origen]. origen: "visto" en el video o "propio".
const CATALOGO = [
  { letra: "A", nombre: "Edición avanzada", nota: "Transforman la toma entera. Una o dos por video.", estilos: [
    ["A1", "Mapa animado", "El recorrido de un lugar a otro se dibuja solo y la foto aparece al llegar.", "propio"],
    ["A2", "Cámara en movimiento", "Una toma con la cámara quieta gana acercamientos, giros y barridos.", "propio"],
    ["A3", "Clones", "Varias versiones tuyas en la misma escena: una cuenta, otra actúa y otra mira.", "propio"],
    ["A4", "Sin silencios", "Se sacan las pausas y el video queda más ágil.", "propio"],
    ["A5", "Cambio de fondo", "El fondo cambia con lo que contás: un color, un logo, un estudio.", "propio"]
  ]},
  { letra: "H", nombre: "Gancho", nota: "Segundos 1 a 3. Completo desde el primer cuadro.", estilos: [
    ["H1", "Título detrás de la cabeza", "Línea chica en cursiva y título grande en color de acento con borde oscuro, ubicado detrás de la persona recortada.", "visto"],
    ["H2", "Etiquetas con logos", "Etiquetas blancas apiladas con borde negro, cada una con el nombre y el logo de una marca. Para comparar.", "visto"],
    ["H3", "Mayúsculas de máquina de escribir", "Mayúsculas color crema con borde café, subtítulo caramelo y algún sticker. Cálido y cercano.", "visto"],
    ["H4", "Título fijo con cinta", "Título arriba en dos colores y, debajo, una cinta de color apenas inclinada con la promesa. Queda durante todo el gancho.", "visto"],
    ["H5", "Tarjeta de resultado", "Tarjeta con la miniatura de un video anterior y sus números reales, a la altura del pecho.", "visto"],
    ["H6", "Frase de choque", "Una sola frase con un dato concreto, en grande, sobre un primer plano. Sin ningún otro gráfico.", "propio"],
    ["H7", "Logo de fondo", "Un logo o imagen conocida a pantalla completa, la persona recortada abajo, un título en manuscrita que se escribe solo y una frase que promete mostrarlo distinto.", "propio"]
  ]},
  { letra: "C", nombre: "Subtítulos", nota: "Uno solo por video.", estilos: [
    ["C1", "Palabra clave en cursiva", "De 2 a 4 palabras blancas por vez, con la palabra importante en cursiva y color de acento. En el tercio inferior.", "visto"],
    ["C2", "Palabra por palabra", "Una palabra por vez, en mayúsculas blancas, debajo de la cara.", "visto"],
    ["C3", "Bloque limpio", "Frase completa en una o dos líneas, blanca con sombra suave, sin resaltar nada.", "propio"],
    ["C4", "Sin subtítulos", "Solo textos puntuales. Para videos donde manda la imagen.", "visto"]
  ]},
  { letra: "L", nombre: "Layout", nota: "Cómo se reparte la pantalla.", estilos: [
    ["L1", "Cámara completa", "La persona ocupa todo y los gráficos aparecen alrededor de la cara.", "visto"],
    ["L2", "Pantalla dividida", "Material de apoyo arriba y persona abajo.", "visto"],
    ["L3", "Pantalla con recuadro", "Lo que se muestra ocupa todo y un recuadro redondeado con borde claro enseña el ejemplo.", "visto"],
    ["L4", "Tarjeta sobre color", "El video achicado como una foto sobre un fondo de color liso.", "visto"]
  ]},
  { letra: "P", nombre: "Prueba", nota: "Siempre con capturas reales.", estilos: [
    ["P1", "Comentarios que se suman", "Panel blanco donde los comentarios reales aparecen de a uno, con nombres y fotos tapados.", "visto"],
    ["P2", "Grilla de resultados", "Dos filas, antes y después, que cambian cada segundo para mostrar varios ejemplos.", "visto"],
    ["P3", "Captura resaltada", "Captura de una nota o documento con la frase importante marcada con resaltador.", "visto"]
  ]},
  { letra: "V", nombre: "Apoyos visuales", nota: "Entran con la palabra que ilustran.", estilos: [
    ["V1", "Título de sección con destellos", "Título corto en cursiva con una fila de estrellitas arriba. Marca el cambio de tema.", "visto"],
    ["V2", "Notas a mano con flecha", "Nota corta manuscrita con una flecha dibujada que señala algo.", "visto"],
    ["V3", "Contador de lista", "Título de la serie fijo arriba, contador 01/05 y nombre grande de cada punto.", "visto"],
    ["V4", "Cartel fijo de comentario", "Línea manuscrita arriba durante todo el video con la palabra que hay que comentar.", "visto"],
    ["V5", "Comentario que se escribe", "Panel de comentarios donde se escribe la palabra clave, se publica y recibe un corazón. Para el cierre.", "visto"],
    ["V6", "Barra de guardar", "Íconos de me gusta, comentar, enviar y guardar; se rellena el que se nombra.", "visto"]
  ]},
  { letra: "B", nombre: "B-roll animado", nota: "Pantallas recreadas, sin datos de terceros.", estilos: [
    ["B1", "Pregunta y respuesta", "Un mensaje se escribe y se envía, y la respuesta aparece de a poco.", "visto"],
    ["B2", "Chat grupal", "Conversación dentro del marco de un teléfono.", "visto"],
    ["B3", "Presentación de personajes", "Caras que aparecen en fila con su nombre.", "visto"],
    ["B4", "Diagrama de concepto", "Explicación animada simple, con pocas formas que se conectan.", "visto"],
    ["B5", "Logo cinematográfico", "Imagen de la marca en cámara lenta y el logo que entra deslizándose.", "visto"]
  ]},
  { letra: "X", nombre: "Efectos protagonistas", nota: "Un segundo. Uno por idea, nunca juntos.", estilos: [
    ["X1", "Órbita", "Tarjetas con otros videos giran alrededor de la persona, por detrás y por delante del cuerpo.", "visto"],
    ["X2", "Pared de collage", "La pared se llena de miniaturas y capturas. La persona queda recortada adelante.", "visto"],
    ["X3", "Mundo de interfaz", "El fondo pasa a ser una app clara y el pedido se escribe en una barra arriba de la cabeza.", "visto"],
    ["X4", "Salirse del marco", "La toma se achica a un marco de teléfono sobre fondo oscuro y el cuerpo sobresale del borde.", "visto"]
  ]},
  { letra: "E", nombre: "Contar historias", nota: "Para historias y para lo aprendido.", estilos: [
    ["E1", "Línea de tiempo", "Los años avanzan de costado y cada uno trae su foto y una frase corta.", "propio"],
    ["E2", "Foto con vida", "Zoom lento sobre una foto vieja, con la persona separada del fondo para dar profundidad.", "propio"],
    ["E3", "Recorte de diario", "Titular y foto sobre papel, con la frase clave resaltada. Es una recreación: no usar el nombre de un diario real.", "propio"],
    ["E4", "Número que sube", "El dato cuenta desde cero hasta la cifra real y después aparece qué significa.", "propio"],
    ["E5", "Congelado", "La imagen se frena con un flash, la persona queda recortada con borde blanco y aparece una frase a mano.", "propio"]
  ]},
  { letra: "T", nombre: "Transiciones", nota: "Pocas por video: una para cada cambio de tema.", estilos: [
    ["T1", "Barrido", "Un movimiento rápido y borroso hacia el costado que une dos planos.", "propio"],
    ["T2", "Pasar por delante", "La persona cruza la pantalla en grande y, a su paso, cambia la escena.", "propio"],
    ["T3", "Papel rasgado", "La escena se rompe en dos con borde de papel y deja ver la siguiente.", "propio"]
  ]},
  { letra: "Z", nombre: "Cierres", nota: "Uno solo, al final.", estilos: [
    ["Z1", "Bucle", "El final entra en un cuadro que es igual al comienzo, así el video vuelve a empezar sin que se note.", "propio"],
    ["Z2", "Próximo capítulo", "El fondo se oscurece y aparece el tema del próximo video, detrás de la persona.", "propio"]
  ]},
  { letra: "M", nombre: "Movimiento y ritmo", nota: "Elegir uno entre M1, M2 y M3. M4 y M5 se suman a cualquiera.", estilos: [
    ["M1", "Acercamientos suaves", "Zoom leve en las frases importantes, alternado entre cortes para disimularlos.", "propio"],
    ["M2", "Cortes secos", "Sin silencios ni transiciones, un cambio visual cada 2 o 3 segundos.", "propio"],
    ["M3", "Ritmo calmo", "Planos más largos y pausas que se respetan. Para contar algo personal.", "propio"],
    ["M4", "Silencio antes del dato", "Se corta el sonido y se oscurece la imagen menos de un segundo. Después cae el dato en grande.", "propio"],
    ["M5", "Barra de progreso", "Una línea fina dividida en partes que se va llenando, con el título de cada punto.", "propio"]
  ]},
  { letra: "S", nombre: "Sonido", nota: "Cerca de -14 LUFS, siempre debajo de la voz.", estilos: [
    ["S1", "Efecto en cada gráfico", "Pops, barridos y golpes suaves en todo lo que aparece.", "visto"],
    ["S2", "Efectos justos", "Sonido solo en los momentos grandes.", "visto"],
    ["S3", "Cama musical", "Música baja de fondo, con licencia.", "visto"]
  ]},
  { letra: "G", nombre: "Color y acabado", nota: "Uno solo por video.", estilos: [
    ["G1", "Cálido con destellos", "Tono sepia suave, texto crema, una línea en cursiva de color y brillos chiquitos.", "visto"],
    ["G2", "Claro y limpio", "Paneles blancos suaves y líneas finas. Sin emojis ni insignias.", "visto"],
    ["G3", "Cálido de cine", "Tono cálido leve, viñeta y ambiente desenfocado detrás de las tarjetas.", "visto"],
    ["G4", "Pastel", "Fondo pastel con stickers.", "visto"],
    ["G5", "Editorial oscuro", "Imagen oscura y sobria, serif blanca grande y mucho aire, como entrevista de estudio.", "visto"],
    ["G6", "Lienzo de color", "Fondo liso del color de acento con el video como tarjeta. Va con L4.", "visto"]
  ]}
];
// Orden y número de cada efecto cuando se piden por número: el 1 es H7, el 2 es H1, etc.
const GUIA = [
  ["Para empezar", "H7 H1 H6 H4 H5 H2 H3"],
  ["Para contar una historia", "E1 E2 E3 E4 E5"],
  ["Efectos que sorprenden", "X1 X2 X3 X4"],
  ["Para cambiar de tema", "T1 T2 T3"],
  ["Títulos y notas", "V1 V2 V3 M5"],
  ["Subtítulos", "C1 C2 C3 C4"],
  ["Para mostrar pruebas", "P1 P2 P3"],
  ["Chats y esquemas", "B1 B2 B3 B4 B5"],
  ["Pantalla", "L1 L2 L3 L4"],
  ["Color", "G1 G2 G3 G4 G5 G6"],
  ["Ritmo", "M1 M2 M3"],
  ["Sonido", "S1 S2 S3 M4"],
  ["Para cerrar", "Z2 Z1 V5 V4 V6"],
  ["Edición avanzada", "A1 A2 A3 A4 A5"]
];
