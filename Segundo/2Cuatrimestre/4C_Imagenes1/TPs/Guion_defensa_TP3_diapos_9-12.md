# Guion de defensa TP3: diapositivas 9 a 12

Duración estimada: 4 minutos. El cronómetro del HTML marca 15 minutos en total.

## Antes de empezar

- Dejá el video en **ruta_1**. El selector es común a todas las diapositivas.
- Usá el **mouse** para los controles.
- No toques **← →** ni **espacio** dentro de tu bloque: cambian de diapositiva.
- Para ver tus notas, apretá **P** (ventana aparte). **N** las muestra al público.

| Diapositiva | Tema | Tiempo |
|---|---|---|
| 9 | Una recta por lado | 1:10 |
| 10 | Promedio simple contra pesado | 0:50 |
| 11 | Parámetros de Hough | 1:10 |
| 12 | Recorrido del video | 0:50 |

---

## Diapositiva 9: Una recta por lado

**Estado inicial:** ruta_1, "Línea izquierda", los 5 segmentos tildados.

| Hacé | Decí |
|---|---|
| Señalá la tabla. | "Ya separamos los segmentos por lado. Hough devolvió cinco a la izquierda." |
| Señalá la imagen. | "Necesitamos una sola recta. Cada segmento solo daría una recta distinta." |
| Señalá las columnas m, b y L. | "Cada fila tiene pendiente, ordenada al origen y longitud." |
| Señalá la fórmula. | "Promediamos pendiente y ordenada. Cada segmento pesa según su longitud." |
| Señalá x(540) y x(340). | "Con esa recta calculamos dos puntos. Uno en el borde inferior, otro en la fila 340." |
| **Destildá el segmento 4.** | "Saco el más largo, de 166 píxeles. El punto inferior pasa de 122 a 129." |
| **Volvé a tildarlo.** | "Los segmentos largos influyen más en el resultado." |
| Señalá las dos cajas de abajo. | "Acá el promedio simple da 124 y el pesado 122. La diferencia grande aparece ahora." |

**Opcional, si sobra tiempo:** dejá tildado solo el 4. El punto inferior baja a 107.

---

## Diapositiva 10: Promedio simple contra pesado

**Estado inicial:** ruta_1, "Ambos", "Línea izq.".

**Importante:** esta diapositiva usa Hough **20 / 20 / 100**. No son los parámetros finales.

| Hacé | Decí |
|---|---|
| Señalá el título chico. | "Esta comparación usa nuestros primeros parámetros de Hough." |
| Señalá el gráfico. | "Muestra dónde corta la recta izquierda el borde inferior, frame a frame." |
| Señalá las dos curvas. | "Rojo es promedio simple. Azul es promedio pesado." |
| Señalá un círculo amarillo. | "Un círculo marca un salto de más de 25 píxeles entre frames." |
| **Clic en ruta_2.** | "En ruta_2 el problema es claro. El simple tiene 27 saltos, el pesado ninguno." |
| **Clic en "Pesado".** | "Con el peso, la curva queda sin saltos." |
| **Clic en "Ambos" y en ruta_1.** | "Con los parámetros finales la diferencia es chica. Igual mantuvimos el peso." |

**Si preguntan por qué hay 23 círculos y 27 saltos:** los círculos muestran solo la línea elegida, en el borde inferior. El número suma las dos líneas y las dos filas.

---

## Diapositiva 11: Parámetros de Hough

**Estado inicial:** ruta_1, threshold 50, minLineLength 40, maxLineGap 100, frame 4.

| Hacé | Decí |
|---|---|
| Señalá los tres controles. | "Threshold son los votos mínimos. minLineLength es el largo mínimo." |
| Señalá maxLineGap. | "maxLineGap es el hueco máximo que Hough une en un segmento." |
| Señalá la tabla de colores. | "Calculamos 45 combinaciones sobre todos los frames de los dos videos." |
| Señalá el 100 %. | "Con la elegida, todos los frames tienen dos líneas y no hay saltos." |
| **Clic en maxLineGap 10.** | "Bajo el hueco a 10. Queda 72,9 % y en este frame falta la izquierda." |
| Señalá el frame. | "La izquierda es discontinua. Hough ya no une sus tramos." |
| **Clic en ruta_2.** | "En ruta_2 la discontinua está a la derecha. Ahora falta la derecha." |
| **Clic en maxLineGap 100 y en ruta_1.** | "Con 100 volvemos al 100 %." |

**Cuidado:**
- No digas "solo con 100 funciona". Con **50** también da 100 %.
- Con **minLineLength 20**, maxLineGap 10 también da 100 %. El hueco pesa cuando el largo mínimo es 40.
- La nota del HTML dice "Con 100 o más están todos". En la tabla, con 50 también.

---

## Diapositiva 12: Recorrido del video

**Estado inicial:** ruta_1, frame 0, "Segmentos de Hough" y "Rectas azules" tildados.

| Hacé | Decí |
|---|---|
| Señalá la imagen. | "Verde y rojo son segmentos de Hough. Azul es la recta final." |
| **Clic en Reproducir** (dura 9 segundos). | "Los segmentos cambian en cada frame. Las rectas azules siguen la pintura." |
| Señalá la ficha mientras corre. | "El ancho del carril se mantiene cerca de 700 píxeles." |
| **Clic en Pausa. Tildá ROI.** | "Este trapecio es la región donde buscamos." |
| **Tildá "Punto de fuga".** | "Las dos rectas se cruzan apenas arriba del trapecio. Es coherente con la perspectiva." |
| Señalá el video. | "Cada frame se procesa solo. No usamos información de frames anteriores." |

**Cierre:** "Ahora vemos los videos completos que genera el script."

**Controles:** arrastrá la barra con el mouse, o usá **↑ ↓**. No uses **← →**.

---

## Preguntas probables

**¿Por qué pesar por longitud?**
"Un segmento corto cambia mucho de pendiente con un error chico en un extremo. Uno largo define mejor la dirección."

**¿Por qué no usar solo el segmento más largo?**
"Descartaría la información del resto. Solo, el más largo da 107 en vez de 122."

**¿Qué es b?**
"La ordenada al origen: la fila donde la recta cruza la columna 0."

**¿Por qué 50 / 40 / 100 y no otra combinación sin saltos?**
"Probamos seis primero. Elegimos sin saltos y con el umbral de votos más alto."

**¿Por qué 100 y no 50 en maxLineGap?**
"En estos videos los dos dan 100 %. 100 deja margen para huecos más grandes."

**¿Por qué la curva de la diapositiva 10 oscila?**
"Cada frame se procesa solo. No suavizamos en el tiempo."

**¿El ancho de 700 píxeles es el ancho real?**
"No. Es en píxeles, sobre el borde inferior. No calibramos la cámara."

---

## Aviso para el grupo

La diapositiva 13 carga `video_web/ruta_1_resultado_web.mp4` y `ruta_2`. Esa carpeta no está junto a `E:\Descargas\Chrome\presentacion_TP3.html`. Abran el HTML desde la carpeta `defensa`, o copien `video_web` al lado.
