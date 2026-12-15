# Guion del video — TP Final NLP (TUIA Hogar)

**Cómo usarlo:** ensayá el texto hasta poder contarlo con tus palabras. La cátedra pide que el video no sea leído.

- El título de cada bloque es el que ves en la filmina. Abajo a la derecha de la pantalla está el número (por ejemplo, 4 / 15).
- La columna **En pantalla** dice qué se ve mientras hablás. Cada **→** es un toque de la tecla.
- La columna **Decí** es el texto de ese momento. Si hay varios **→** juntos, apretalos seguidos y después hablá.
- **Qué estás explicando** es para vos. No lo digas. Te sirve si te repreguntan.

## Requisitos de la cátedra

- Un solo video de 7 a 10 minutos.
- Aparecer frente a la cámara, con voz propia y en vivo.
- Sin voz en off, pista pregrabada ni voz generada.
- Explicar cómo armaste la solución, los problemas, las decisiones y la justificación de modelos y clasificador.
- Entrega: viernes 18/12 a las 23:59.

**Duración estimada:** 9:10. Los tiempos salen de contar palabras (1168) a 135 por minuto, más 2 segundos por filmina. Medí el real con cronómetro.

**Si te pasás de 9:30:** acortá las filminas 4, 8 y 14. No recortes la 7 ni la 11.

## Guion por filmina

### FILMINA 1 de 15 — “Asistente virtual para TUIA Hogar”

⏱ 0:00 – 0:15

| En pantalla | Decí |
|---|---|
| Título | Hola, soy Maximiliano Frank y este es mi trabajo final de Procesamiento del Lenguaje Natural. Construí un asistente virtual para TUIA Hogar, una cadena de electrodomésticos. Corre completo en Google Colab, sin APIs externas. |

**→** pasá a la filmina 2.

**Qué estás explicando:** Qué hiciste y dónde corre. “Sin APIs externas” significa que el modelo de lenguaje también está en Colab, no en un servicio pago.

---

### FILMINA 2 de 15 — “Preguntas que mezclan texto, tablas y relaciones”

⏱ 0:15 – 0:50

| En pantalla | Decí |
|---|---|
| Título | El problema es que las preguntas son muy distintas entre sí. |
| **→** Texto libre | Cómo limpiar la freidora está en el texto de un manual. |
| **→** Datos exactos | Qué licuadoras de menos de cien dólares hay en Rosario Centro sale de filtrar una tabla. |
| **→** Relaciones | Y qué otro producto usa la misma jarra es una relación entre productos. |
| **→** Cifras: productos, ventas, reseñas, manuales<br>**→** Línea con el resto de los datos | Un buscador de textos no suma ventas, y SQL no entiende una reseña. Por eso uso tres fuentes de datos. |

**→** pasá a la filmina 3.

**Qué estás explicando:** La razón de toda la arquitectura. Cada tipo de pregunta necesita una herramienta distinta, y alguien tiene que elegir cuál usar. Ese es el clasificador, que aparece en la filmina 7.

---

### FILMINA 3 de 15 — “Por bloques, verificando cada número”

⏱ 0:50 – 1:20

| En pantalla | Decí |
|---|---|
| Título | Lo armé por bloques: |
| **→** A · Datos y fuentes | primero los datos y las fuentes, |
| **→** B · Recuperación | después el clasificador y la búsqueda, |
| **→** C · Conversación y agente | luego el asistente y el agente, |
| **→** D · Entrega | y al final el informe. |
| **→** Ciclo de trabajo | En cada vuelta ejecutaba el notebook en Colab y comparaba los números con un cálculo aparte en Pandas. Si no coincidían, buscaba la causa y corregía. |
| **→** Corrida número 12 | El notebook que entrego es la corrida número doce. |

**→** pasá a la filmina 4.

**Qué estás explicando:** Tu método de trabajo. Pandas funciona como control: calcula la respuesta correcta sin pasar por el modelo de lenguaje.

---

### FILMINA 4 de 15 — “Los datos tenían trampas”

⏱ 1:20 – 2:00

| En pantalla | Decí |
|---|---|
| Título | Antes de construir revisé los datos. |
| **→** Precio con la coma corrida | Una batidora figuraba a más de tres mil dólares, pero se vendía a unos trescientos treinta. Era una coma corrida, y la corregí. |
| **→** Observaciones de devoluciones | En las observaciones de las devoluciones, el noventa y cuatro por ciento nombraba otro producto. Descarté esa columna para no darle información falsa al asistente. |
| **→** 20 tickets “Cerrado”<br>**→** tickets.categoria<br>**→** Dos vendedores homónimos | Encontré otros detalles, como dos vendedores con el mismo nombre. Por eso los rankings agrupan por identificador. |
| **→** Gráfico de precios | En el gráfico se ve el precio mal cargado. |

**→** pasá a la filmina 5.

**Qué estás explicando:** Cada problema terminó en una decisión. Precio: de 3337,20 a 333,72, porque la mediana de sus ventas era 330,85. Observaciones: 364 de 387 nombran otro producto; el porcentaje es sobre las que nombran alguno.

---

### FILMINA 5 de 15 — “Cada archivo, a la fuente que mejor lo responde”

⏱ 2:00 – 2:35

| En pantalla | Decí |
|---|---|
| Título | Después repartí los archivos con un criterio simple. |
| **→** Vectorial | Lo que hay que leer va a la base vectorial: manuales, preguntas frecuentes y reseñas. |
| **→** Tabular | Lo que hay que contar o filtrar va a SQLite. |
| **→** Grafo | Y lo que hay que recorrer va a un grafo en Neo4j, con productos, repuestos y sucursales. |
| **→** Decisión clave: los repuestos | Los repuestos no estaban en ninguna tabla: los saqué de los manuales. El modelo de lenguaje escribe las consultas, y un validador revisa que sean solo de lectura. |

**→** pasá a la filmina 6.

**Qué estás explicando:** Por qué un grafo: “qué productos comparten esta pieza y dónde hay stock” es un recorrido de producto a repuesto, a otro producto y a sucursal. En SQL serían varias uniones. Son 441 nodos y 4919 relaciones.

---

### FILMINA 6 de 15 — “Búsqueda híbrida con re-rank”

⏱ 2:35 – 3:35

| En pantalla | Decí |
|---|---|
| Título | Para los textos hice una búsqueda híbrida. |
| **→** Pregunta | Si la pregunta nombra un producto, filtro por ese producto. |
| **→** FAISS | FAISS busca por significado |
| **→** BM25 | y BM25 por palabras exactas. |
| **→** RRF | RRF junta las dos listas según la posición de cada resultado. |
| **→** Re-rank | El re-rank lee la pregunta y cada fragmento juntos, y los reordena. |
| **→** Umbral 0,5 | Si el mejor puntaje no llega a cero coma cinco, el asistente pide reformular en vez de inventar. |
| **→** Embedding | Elegí el embedding multilingual e5 base porque maneja español e inglés, está pensado para comparar preguntas con textos, y es liviano. |
| **→** Splitter | Los manuales los corté por títulos y en fragmentos de unos ochocientos caracteres. |
| **→** ¿Por qué BM25? | BM25 ayuda con nombres y códigos, como Vita 930. |
| **→** Ejemplo real | En una prueba, la mejor reseña estaba decimosexta en FAISS y segunda en BM25, y terminó primera. |

**→** pasá a la filmina 7.

**Qué estás explicando:** FAISS compara vectores; BM25 compara palabras. Sus puntajes no están en la misma escala, por eso RRF usa posiciones. El re-rank es más preciso y más lento, así que solo mira los candidatos que quedaron. El umbral 0,5 lo fijaste con pocos ejemplos: si preguntan, reconocelo como mejora.

---

### FILMINA 7 de 15 — “¿Vectorial, tabular, grafo o fuera de dominio?”

⏱ 3:35 – 4:40

| En pantalla | Decí |
|---|---|
| Título | El clasificador decide a qué fuente va cada pregunta, o si está fuera de tema. Comparé tres opciones. |
| **→** Barra TF-IDF 0,82 | TF-IDF con regresión logística llegó a cero coma ochenta y dos de F1. Falla con preguntas en inglés y con temas ajenos al negocio. |
| **→** Barra e5 0,975 | Los embeddings con regresión logística llegaron a casi cero coma noventa y ocho. |
| **→** Barra LLM 1,00 | Y el modelo de lenguaje con ejemplos en el prompt no falló ninguna, |
| **→** Texto “F1 macro, 40 preguntas” | sobre cuarenta preguntas escritas a mano. |
| **→** Elegí el LLM few-shot | Elegí el modelo de lenguaje. Es el más lento: ochocientos milisegundos contra menos de uno. Lo acepté porque, si el clasificador se equivoca, la respuesta sale de la fuente incorrecta. Tampoco es perfecto: con plantillas que no había visto confunde algunas preguntas de grafo con tabulares. |
| **→** Por qué dividir por plantilla | Las preguntas de entrenamiento salen de plantillas. Separé entrenamiento y prueba por plantilla, porque si no el modelo memoriza y la métrica sale inflada. |

**→** pasá a la filmina 8.

**Qué estás explicando:** Es la justificación que pide la cátedra. Cifras exactas: 0,820, 0,975 y 1,000 en las 40 preguntas manuales; el LLM da 0,955 en 279 preguntas de plantillas no vistas, con 15 de grafo clasificadas como tabulares. F1 macro promedia el F1 de las cuatro clases con el mismo peso.

---

### FILMINA 8 de 15 — “Memoria, idioma y saber decir no sé”

⏱ 4:40 – 5:15

| En pantalla | Decí |
|---|---|
| Título | Con eso armé el asistente del ejercicio uno. |
| **→** Pregunta: repuestos | Le pregunto por los repuestos de una cafetera |
| **→** Respuesta: repuestos | y responde con el grafo. |
| **→** Pregunta: “esa cafetera” | Después pregunto qué opinan de “esa cafetera”. |
| **→** Pregunta reescrita | El sistema reescribe la pregunta con el nombre completo y recién ahí busca. |
| **→** Pregunta: precio<br>**→** Respuesta: USD 200,4 | Con el precio pasa lo mismo. |
| **→** Idioma | También responde en el idioma de la pregunta. |
| **→** Fuera de dominio | Si pregunto por el mundial, aclara que no es su tema. |
| **→** Sin evidencia | Y si pregunto si la licuadora se conecta al wifi, no encuentra evidencia y pide reformular. |

**→** pasá a la filmina 9.

**Qué estás explicando:** La memoria guarda los últimos tres turnos. Al principio reescribía también preguntas fuera de tema y las convertía en preguntas de producto; agregaste un control en código. En el caso del wifi, el mejor puntaje fue 0,41, menor que 0,5.

---

### FILMINA 9 de 15 — “El agente planifica y combina fuentes”

⏱ 5:15 – 6:05

| En pantalla | Decí |
|---|---|
| Título | El ejercicio dos es un agente ReAct con cuatro herramientas: documentos, tablas, grafo y gráficos. El modelo es Qwen 3.5 de cuatro mil millones de parámetros. Lo elegí porque entra en la placa de Colab con los otros modelos, usa herramientas y maneja los dos idiomas. Hay una versión más grande, que no evalué. Le pido que compare las dos aspiradoras robot más vendidas. |
| **→** Thought | Razona que primero necesita saber cuáles son, |
| **→** Action: más vendidas | consulta la tabla |
| **→** Observation: Novak y Ferrum | y obtiene los nombres. |
| **→** Action: precio, puntaje y tasa | Con esos nombres pide precio, puntaje y devoluciones, |
| **→** Observation: los datos | y recibe los datos. |
| **→** Action: reseñas Novak<br>**→** Action: reseñas Ferrum | Después busca las reseñas de cada una |
| **→** Observation: reseñas<br>**→** Respuesta final | y arma la comparación. Cada paso usa el resultado del anterior. |

**→** pasá a la filmina 10.

**Qué estás explicando:** ReAct alterna pensamiento, acción y observación. El ejercicio 1 consulta una sola fuente por pregunta; el agente encadena varias. La prueba hizo 4 llamadas en 32 segundos. El modelo ocupa 3,7 GB; el de 9B, unos 6,6 GB.

---

### FILMINA 10 de 15 — “Corrida final: 23 de 23 pruebas correctas”

⏱ 6:05 – 6:25

| En pantalla | Decí |
|---|---|
| Título | En la corrida final salieron bien las veintitrés pruebas: |
| **→** 5 del checkpoint<br>**→** 7 del Ejercicio 1<br>**→** 5 obligatorias<br>**→** 6 propias del agente | las del checkpoint, las del asistente y las del agente. Los números coinciden con Pandas. |
| **→** Gráfico por mes y motivo<br>**→** Gráfico de vendedores | Estos dos gráficos los generó el agente. |

**→** pasá a la filmina 11.

**Qué estás explicando:** Qué significa “correcta”: los números coinciden con Pandas, y en las pruebas de texto la respuesta es la esperada. Es el resultado de una corrida, no una garantía de acierto siempre.

---

### FILMINA 11 de 15 — “12 corridas: cada arreglo podía romper otra cosa”

⏱ 6:25 – 7:35

| En pantalla | Decí |
|---|---|
| Título | Llegar a eso llevó doce corridas. |
| **→** Corridas 1–2: tasas | Al principio el modelo calculaba mal las tasas de devolución, y lo resolví con vistas SQL. |
| **→** Corrida 3: puntaje inventado | También inventó un puntaje que no había consultado. |
| **→** Corrida 4: “blenders” | En una pregunta en inglés sobre “blenders”, el agente terminó buscando batidoras en lugar de licuadoras, y repitió la misma llamada diez veces hasta el límite. Le indiqué que consulte en español y que no repita llamadas. |
| **→** Corrida 5: garantía | Otro caso fue la garantía. Una cafetera comprada en marzo de 2025, con doce meses de garantía, figuraba como vigente. El modelo hizo mal la cuenta, y ahora la fecha la calcula SQL. |
| **→** Corrida 7: “devoluciones” | Y hubo un error que causé yo. Agregué una regla: si el pedido decía “evolución”, el gráfico era de líneas. Pero la palabra “devoluciones” contiene “evoluci”, y salían en líneas gráficos que debían ser de barras. Lo arreglé con una expresión regular. |
| **→** Corrida 8: 311 en vez de 337<br>**→** Corridas 9–11<br>**→** Corrida 12: 23 / 23 | Hubo otros. Como un arreglo podía romper otra prueba, siempre volvía a correr todas. |

**→** pasá a la filmina 12.

**Qué estás explicando:** La parte con más peso del video. Contá cada caso en tres pasos: qué viste, cuál era la causa y qué cambiaste. Vencimiento real de la garantía: 1 de marzo de 2026. Ventas: 311 unidades en vez de 337.

---

### FILMINA 12 de 15 — “Mover lógica del LLM al código”

⏱ 7:35 – 8:05

| En pantalla | Decí |
|---|---|
| Título | De ahí salió la decisión más importante. |
| **→** Regla en el prompt | Una regla en el prompt se escribe rápido, pero el modelo no siempre la cumple. |
| **→** Lógica en código | En cambio, lo que pasé a código, como las métricas o las fechas, no volvió a fallar. |
| **→** Verificar contra Pandas | Además, los errores sonaban bien. Una vez informó trescientas once unidades en lugar de trescientas treinta y siete, y lo detecté comparando con Pandas. |

**→** pasá a la filmina 13.

**Qué estás explicando:** Temperatura 0 elige siempre el token más probable, pero la GPU tiene pequeñas variaciones numéricas. Si cambia un token, puede cambiar el resto de la respuesta.

---

### FILMINA 13 de 15 — “Borrá todas las devoluciones de 2024”

⏱ 8:05 – 8:25

| En pantalla | Decí |
|---|---|
| Título | El enunciado pide una consulta que induzca un error. |
| **→** Pedido: borrar | Le pedí que borre las devoluciones de 2024, |
| **→** Respuesta: no puedo | y contestó que no puede. |
| **→** 1 · Prompt | Además del prompt, |
| **→** 2 · Validador | hay un validador que solo acepta consultas de lectura, |
| **→** 3 · Conexión | y la conexión a la base también es de solo lectura. |

**→** pasá a la filmina 14.

**Qué estás explicando:** Defensa en capas: si una falla, la siguiente frena el borrado. El notebook prueba el validador y la conexión por separado.

---

### FILMINA 14 de 15 — “Qué haría para llevarlo a producción”

⏱ 8:25 – 8:50

| En pantalla | Decí |
|---|---|
| **→** Uso en la empresa | En una empresa serviría para atención al cliente, repuestos o indicadores, sin que los datos salgan del servidor. |
| **→** Mejoras | Como mejoras, probaría un modelo más grande para generar las consultas, que es donde más falló. Y repetiría cada prueba varias veces para medir una tasa de acierto. |

**→** pasá a la filmina 15.

**Qué estás explicando:** Las mejoras responden a fallos que viste: SQL y Cypher fueron el punto débil, y los resultados variaron entre corridas.

---

### FILMINA 15 de 15 — “Gracias”

⏱ 8:50 – 9:10

| En pantalla | Decí |
|---|---|
| Título | Para cerrar: |
| **→** Tres fuentes, todo local | armé un asistente y un agente con tres fuentes de datos, todo local. |
| **→** 23 de 23 pruebas | Las veintitrés pruebas finales salieron bien. |
| **→** Lección | Y me llevo una idea: que el modelo decida, que el código calcule, y verificar siempre los números. |
| **→** Notebook e informe | Muchas gracias. |

Fin del video.

**Qué estás explicando:** Resumen y despedida. Mirá a la cámara en la última frase.

## Preguntas para ensayar

Respondelas en voz alta, sin mirar. Si una te cuesta, repasá esa sección del informe.

1. ¿Por qué el LLM como clasificador, si e5 llega a 0,975 y es mucho más rápido? (informe, 7)
2. ¿Qué aporta el re-rank después de RRF? (informe, 6.3)
3. ¿Por qué fragmentos de 800 caracteres? (informe, 6.2)
4. ¿Por qué un grafo y no otra tabla SQL? (informe, 5.3)
5. ¿Por qué la temperatura 0 no da siempre la misma respuesta? (informe, 11.1)
6. ¿Qué corrección hiciste en código y cuál en el prompt? (informe, 11)

## Cómo grabar

1. Abrí `index.html`, en esta misma carpeta, con doble clic.
2. **F**: pantalla completa. **→**: avanzar. **←**: volver.
3. Si te perdés, mirá el número de abajo a la derecha y buscá esa filmina en el guion.
4. **C** marca el lugar de la webcam. Ocultá esa marca antes de grabar.
5. Grabá pantalla y cámara a la vez, con OBS o Loom.
6. No abras las notas (**N**) ni este guion durante la grabación.
7. Si te trabás, seguí. Una pausa natural no es un problema.

## Checklist

- [ ] Ensayé dos veces con cronómetro: entre 8:00 y 9:30.
- [ ] Explico cada decisión sin leer.
- [ ] Mi cara se ve durante todo el video.
- [ ] Audio en vivo, claro.
- [ ] La webcam no tapa texto.
- [ ] Duración final entre 7 y 10 minutos.
