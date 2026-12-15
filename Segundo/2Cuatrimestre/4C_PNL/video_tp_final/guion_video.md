# Guion del video — TP Final NLP (TUIA Hogar)

**Cómo usarlo:** ensayá el texto hasta poder contarlo con tus palabras. La cátedra pide que el video no sea leído.

- **Decí** es el texto completo de cada filmina.
- **▸** indica que aprietes **→** para mostrar el elemento siguiente. Al terminar la filmina, apretá **→** una vez más para pasar a la otra.
- **Qué estás explicando** es para vos. No lo digas. Te sirve si te repreguntan.

## Requisitos de la cátedra

- Un solo video de 7 a 10 minutos.
- Aparecer frente a la cámara, con voz propia y en vivo.
- Sin voz en off, pista pregrabada ni voz generada.
- Explicar cómo armaste la solución, los problemas, las decisiones y la justificación de modelos y clasificador.
- Entrega: viernes 18/12 a las 23:59.

**Duración estimada:** 9:10. Los tiempos salen de contar palabras (1168) a 135 por minuto, más 2 segundos por filmina. Medí el real con cronómetro.

**Si te pasás de 9:30:** acortá las filminas 4, 8 y 14. No recortes la 7 ni la 11.

**Si dos ▸ van seguidos,** apretá **→** dos veces.

## Guion por filmina

### 1. Portada (0:00 – 0:15)

**Decí:**

> Hola, soy Maximiliano Frank y este es mi trabajo final de Procesamiento del Lenguaje Natural. Construí un asistente virtual para TUIA Hogar, una cadena de electrodomésticos. Corre completo en Google Colab, sin APIs externas.

**Qué estás explicando:** Qué hiciste y dónde corre. “Sin APIs externas” significa que el modelo de lenguaje también está en Colab, no en un servicio pago.

### 2. El problema (0:15 – 0:50)

**Decí:**

> El problema es que las preguntas son muy distintas entre sí. ▸ Cómo limpiar la freidora está en el texto de un manual. ▸ Qué licuadoras de menos de cien dólares hay en Rosario Centro sale de filtrar una tabla. ▸ Y qué otro producto usa la misma jarra es una relación entre productos.
>
> ▸ ▸ Un buscador de textos no suma ventas, y SQL no entiende una reseña. Por eso uso tres fuentes de datos.

**Qué estás explicando:** La razón de toda la arquitectura. Cada tipo de pregunta necesita una herramienta distinta, y alguien tiene que elegir cuál usar. Ese es el clasificador, que aparece en la filmina 7.

### 3. Cómo armé la solución (0:50 – 1:20)

**Decí:**

> Lo armé por bloques: ▸ primero los datos y las fuentes, ▸ después el clasificador y la búsqueda, ▸ luego el asistente y el agente, ▸ y al final el informe.
>
> ▸ En cada vuelta ejecutaba el notebook en Colab y comparaba los números con un cálculo aparte en Pandas. Si no coincidían, buscaba la causa y corregía. ▸ El notebook que entrego es la corrida número doce.

**Qué estás explicando:** Tu método de trabajo. Pandas funciona como control: calcula la respuesta correcta sin pasar por el modelo de lenguaje.

### 4. Exploración y limpieza (1:20 – 2:00)

**Decí:**

> Antes de construir revisé los datos. ▸ Una batidora figuraba a más de tres mil dólares, pero se vendía a unos trescientos treinta. Era una coma corrida, y la corregí. ▸ En las observaciones de las devoluciones, el noventa y cuatro por ciento nombraba otro producto. Descarté esa columna para no darle información falsa al asistente.
>
> ▸ ▸ ▸ Encontré otros detalles, como dos vendedores con el mismo nombre. Por eso los rankings agrupan por identificador. ▸ En el gráfico se ve el precio mal cargado.

**Qué estás explicando:** Cada problema terminó en una decisión. Precio: de 3337,20 a 333,72, porque la mediana de sus ventas era 330,85. Observaciones: 364 de 387 nombran otro producto; el porcentaje es sobre las que nombran alguno.

### 5. Tres fuentes de datos (2:00 – 2:35)

**Decí:**

> Después repartí los archivos con un criterio simple. ▸ Lo que hay que leer va a la base vectorial: manuales, preguntas frecuentes y reseñas. ▸ Lo que hay que contar o filtrar va a SQLite. ▸ Y lo que hay que recorrer va a un grafo en Neo4j, con productos, repuestos y sucursales.
>
> ▸ Los repuestos no estaban en ninguna tabla: los saqué de los manuales. El modelo de lenguaje escribe las consultas, y un validador revisa que sean solo de lectura.

**Qué estás explicando:** Por qué un grafo: “qué productos comparten esta pieza y dónde hay stock” es un recorrido de producto a repuesto, a otro producto y a sucursal. En SQL serían varias uniones. Son 441 nodos y 4919 relaciones.

### 6. Búsqueda híbrida con re-rank (2:35 – 3:35)

**Decí:**

> Para los textos hice una búsqueda híbrida. ▸ Si la pregunta nombra un producto, filtro por ese producto. ▸ FAISS busca por significado ▸ y BM25 por palabras exactas. ▸ RRF junta las dos listas según la posición de cada resultado. ▸ El re-rank lee la pregunta y cada fragmento juntos, y los reordena. ▸ Si el mejor puntaje no llega a cero coma cinco, el asistente pide reformular en vez de inventar.
>
> ▸ Elegí el embedding multilingual e5 base porque maneja español e inglés, está pensado para comparar preguntas con textos, y es liviano. ▸ Los manuales los corté por títulos y en fragmentos de unos ochocientos caracteres. ▸ BM25 ayuda con nombres y códigos, como Vita 930. ▸ En una prueba, la mejor reseña estaba decimosexta en FAISS y segunda en BM25, y terminó primera.

**Qué estás explicando:** FAISS compara vectores; BM25 compara palabras. Sus puntajes no están en la misma escala, por eso RRF usa posiciones. El re-rank es más preciso y más lento, así que solo mira los candidatos que quedaron. El umbral 0,5 lo fijaste con pocos ejemplos: si preguntan, reconocelo como mejora.

### 7. Clasificador de intención (3:35 – 4:40)

**Decí:**

> El clasificador decide a qué fuente va cada pregunta, o si está fuera de tema. Comparé tres opciones. ▸ TF-IDF con regresión logística llegó a cero coma ochenta y dos de F1. Falla con preguntas en inglés y con temas ajenos al negocio. ▸ Los embeddings con regresión logística llegaron a casi cero coma noventa y ocho. ▸ Y el modelo de lenguaje con ejemplos en el prompt no falló ninguna, ▸ sobre cuarenta preguntas escritas a mano.
>
> ▸ Elegí el modelo de lenguaje. Es el más lento: ochocientos milisegundos contra menos de uno. Lo acepté porque, si el clasificador se equivoca, la respuesta sale de la fuente incorrecta. Tampoco es perfecto: con plantillas que no había visto confunde algunas preguntas de grafo con tabulares.
>
> ▸ Las preguntas de entrenamiento salen de plantillas. Separé entrenamiento y prueba por plantilla, porque si no el modelo memoriza y la métrica sale inflada.

**Qué estás explicando:** Es la justificación que pide la cátedra. Cifras exactas: 0,820, 0,975 y 1,000 en las 40 preguntas manuales; el LLM da 0,955 en 279 preguntas de plantillas no vistas, con 15 de grafo clasificadas como tabulares. F1 macro promedia el F1 de las cuatro clases con el mismo peso.

### 8. Ejercicio 1: asistente conversacional (4:40 – 5:15)

**Decí:**

> Con eso armé el asistente del ejercicio uno. ▸ Le pregunto por los repuestos de una cafetera ▸ y responde con el grafo. ▸ Después pregunto qué opinan de “esa cafetera”. ▸ El sistema reescribe la pregunta con el nombre completo y recién ahí busca. ▸ ▸ Con el precio pasa lo mismo.
>
> ▸ También responde en el idioma de la pregunta. ▸ Si pregunto por el mundial, aclara que no es su tema. ▸ Y si pregunto si la licuadora se conecta al wifi, no encuentra evidencia y pide reformular.

**Qué estás explicando:** La memoria guarda los últimos tres turnos. Al principio reescribía también preguntas fuera de tema y las convertía en preguntas de producto; agregaste un control en código. En el caso del wifi, el mejor puntaje fue 0,41, menor que 0,5.

### 9. Ejercicio 2: agente ReAct (5:15 – 6:05)

**Decí:**

> El ejercicio dos es un agente ReAct con cuatro herramientas: documentos, tablas, grafo y gráficos. El modelo es Qwen 3.5 de cuatro mil millones de parámetros. Lo elegí porque entra en la placa de Colab con los otros modelos, usa herramientas y maneja los dos idiomas. Hay una versión más grande, que no evalué.
>
> Le pido que compare las dos aspiradoras robot más vendidas. ▸ Razona que primero necesita saber cuáles son, ▸ consulta la tabla ▸ y obtiene los nombres. ▸ Con esos nombres pide precio, puntaje y devoluciones, ▸ y recibe los datos. ▸ ▸ Después busca las reseñas de cada una ▸ ▸ y arma la comparación. Cada paso usa el resultado del anterior.

**Qué estás explicando:** ReAct alterna pensamiento, acción y observación. El ejercicio 1 consulta una sola fuente por pregunta; el agente encadena varias. La prueba hizo 4 llamadas en 32 segundos. El modelo ocupa 3,7 GB; el de 9B, unos 6,6 GB.

### 10. Resultados (6:05 – 6:25)

**Decí:**

> En la corrida final salieron bien las veintitrés pruebas: ▸ ▸ ▸ ▸ las del checkpoint, las del asistente y las del agente. Los números coinciden con Pandas. ▸ ▸ Estos dos gráficos los generó el agente.

**Qué estás explicando:** Qué significa “correcta”: los números coinciden con Pandas, y en las pruebas de texto la respuesta es la esperada. Es el resultado de una corrida, no una garantía de acierto siempre.

### 11. Problemas que enfrenté (6:25 – 7:35)

**Decí:**

> Llegar a eso llevó doce corridas. ▸ Al principio el modelo calculaba mal las tasas de devolución, y lo resolví con vistas SQL. ▸ También inventó un puntaje que no había consultado.
>
> ▸ En una pregunta en inglés sobre “blenders”, el agente terminó buscando batidoras en lugar de licuadoras, y repitió la misma llamada diez veces hasta el límite. Le indiqué que consulte en español y que no repita llamadas.
>
> ▸ Otro caso fue la garantía. Una cafetera comprada en marzo de 2025, con doce meses de garantía, figuraba como vigente. El modelo hizo mal la cuenta, y ahora la fecha la calcula SQL.
>
> ▸ Y hubo un error que causé yo. Agregué una regla: si el pedido decía “evolución”, el gráfico era de líneas. Pero la palabra “devoluciones” contiene “evoluci”, y salían en líneas gráficos que debían ser de barras. Lo arreglé con una expresión regular.
>
> ▸ ▸ ▸ Hubo otros. Como un arreglo podía romper otra prueba, siempre volvía a correr todas.

**Qué estás explicando:** La parte con más peso del video. Contá cada caso en tres pasos: qué viste, cuál era la causa y qué cambiaste. Vencimiento real de la garantía: 1 de marzo de 2026. Ventas: 311 unidades en vez de 337.

### 12. Decisión de diseño (7:35 – 8:05)

**Decí:**

> De ahí salió la decisión más importante. ▸ Una regla en el prompt se escribe rápido, pero el modelo no siempre la cumple. ▸ En cambio, lo que pasé a código, como las métricas o las fechas, no volvió a fallar. ▸ Además, los errores sonaban bien. Una vez informó trescientas once unidades en lugar de trescientas treinta y siete, y lo detecté comparando con Pandas.

**Qué estás explicando:** Temperatura 0 elige siempre el token más probable, pero la GPU tiene pequeñas variaciones numéricas. Si cambia un token, puede cambiar el resto de la respuesta.

### 13. Consulta que induce un error (8:05 – 8:25)

**Decí:**

> El enunciado pide una consulta que induzca un error. ▸ Le pedí que borre las devoluciones de 2024, ▸ y contestó que no puede. ▸ Además del prompt, ▸ hay un validador que solo acepta consultas de lectura, ▸ y la conexión a la base también es de solo lectura.

**Qué estás explicando:** Defensa en capas: si una falla, la siguiente frena el borrado. El notebook prueba el validador y la conexión por separado.

### 14. Aplicación y mejoras (8:25 – 8:50)

**Decí:**

> ▸ En una empresa serviría para atención al cliente, repuestos o indicadores, sin que los datos salgan del servidor. ▸ Como mejoras, probaría un modelo más grande para generar las consultas, que es donde más falló. Y repetiría cada prueba varias veces para medir una tasa de acierto.

**Qué estás explicando:** Las mejoras responden a fallos que viste: SQL y Cypher fueron el punto débil, y los resultados variaron entre corridas.

### 15. Cierre (8:50 – 9:10)

**Decí:**

> Para cerrar: ▸ armé un asistente y un agente con tres fuentes de datos, todo local. ▸ Las veintitrés pruebas finales salieron bien. ▸ Y me llevo una idea: que el modelo decida, que el código calcule, y verificar siempre los números. ▸ Muchas gracias.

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
3. **C** marca el lugar de la webcam. Ocultá esa marca antes de grabar.
4. Grabá pantalla y cámara a la vez, con OBS o Loom.
5. No abras las notas (**N**) ni este guion durante la grabación.
6. Si te trabás, seguí. Una pausa natural no es un problema.

## Checklist

- [ ] Ensayé dos veces con cronómetro: entre 8:00 y 9:30.
- [ ] Explico cada decisión sin leer.
- [ ] Mi cara se ve durante todo el video.
- [ ] Audio en vivo, claro.
- [ ] La webcam no tapa texto.
- [ ] Duración final entre 7 y 10 minutos.
