# Guion del video — TP Final NLP (TUIA Hogar)

**Formato pedido por la cátedra**

- Duración: mínimo 7 y máximo 10 minutos.
- Cámara encendida durante todo el video.
- Contar cómo se armó la solución, los problemas que aparecieron y las decisiones que se tomaron.
- Se puede usar el informe o filminas como apoyo.

**Duración objetivo:** 8:45. Deja margen para pausas sin pasar los 10 minutos.

**Apoyo:** las filminas de [`TP_Final/presentacion/index.html`](../presentacion/index.html).

---

## Cómo grabar

1. Abrí la presentación con un servidor local o directamente con doble clic en `index.html`. Las figuras se cargan desde `../informe/figuras/`.
2. Pulsá **F** para pantalla completa.
3. Grabá pantalla y cámara a la vez, con la cámara en un recuadro abajo a la derecha. Sirven OBS Studio, Loom o la grabadora de Teams o Meet.
4. Pulsá **C** para ver la zona reservada para la cámara. Ubicá el recuadro de la webcam ahí y volvé a pulsar **C** para ocultar la guía.
5. **N** muestra las notas de la filmina actual. Usalas para ensayar y ocultalas al grabar.
6. Navegación: **→** o espacio avanza un paso, **←** retrocede. Cada filmina se arma paso a paso.
7. Hablá mirando a la cámara. Las filminas acompañan; no hace falta leerlas.

**Opcional:** al final de la filmina 9 o 13, cambiá unos segundos a la pestaña del notebook en Colab y mostrá la traza real.

---

## Guion por filmina

Los tiempos son acumulados. El texto es una guía para decir con tus palabras, no para leer.

### 1. Portada (0:00 – 0:25)

"Hola, soy Maximiliano Frank. Presento mi trabajo final de Procesamiento del Lenguaje Natural.
Construí un asistente para TUIA Hogar, una cadena de electrodomésticos.
Responde con manuales, reseñas, datos de ventas y un grafo de repuestos.
Todo corre local en Google Colab, sin APIs externas."

### 2. El problema (0:25 – 1:00)

"Las preguntas son de tres tipos.
Algunas se responden leyendo texto, como cómo limpiar una freidora.
Otras piden datos exactos, como qué licuadoras de menos de 100 dólares hay en Rosario Centro.
Y otras recorren relaciones, como qué productos comparten un repuesto.
Un embedding no sabe sumar ventas, y SQL no entiende una reseña.
Por eso armé tres fuentes y un clasificador que elige cuál usar."

*(Avanzar hasta que aparezcan los números del dataset.)*

### 3. Cómo armé la solución (1:00 – 1:40)

"Trabajé por bloques: primero los datos y las fuentes, después la recuperación, después la conversación y el agente.
Cada bloque lo ejecuté completo en Colab con una GPU T4.
La regla fue verificar cada número contra un cálculo independiente con Pandas.
Ese ciclo de ejecutar, comparar y corregir se repitió doce veces. El notebook final es la corrida doce."

### 4. Datos (1:40 – 2:25)

"Al explorar los datos aparecieron trampas.
Un producto figuraba a 3337 dólares, pero sus ventas rondaban los 330. Era una coma corrida y lo corregí a 333,72.
Las observaciones de devoluciones parecían útiles, pero el 94% hablaba de otro producto. Las descarté.
También hay tickets cerrados sin fecha, y dos vendedores con el mismo nombre, así que agrupo por id."

### 5. Tres fuentes (2:25 – 3:00)

"El criterio fue simple: lo que se cuenta va a SQL, lo que se lee va a vectores y lo que se recorre va al grafo.
Los repuestos los saqué de las secciones de componentes y compatibilidad de los manuales.
Las consultas SQL y Cypher que genera el modelo pasan por un validador de solo lectura."

### 6. Búsqueda híbrida (3:00 – 3:45)

*(Avanzar paso a paso por el diagrama.)*

"Para la parte de texto usé búsqueda híbrida.
FAISS con el embedding multilingual-e5-base encuentra significado.
BM25 encuentra nombres exactos como Vita 930, donde los embeddings fallan.
Fusiono ambas listas con RRF y las reordeno con un CrossEncoder.
El puntaje del CrossEncoder sirve de umbral: si es menor a 0,5, el asistente pide reformular en lugar de inventar.
Dividí los manuales por secciones y después en fragmentos de 800 caracteres."

### 7. Clasificador (3:45 – 4:30)

"El clasificador decide la fuente. Generé 1231 preguntas con 74 plantillas.
Dividí entrenamiento y prueba por plantilla, para que el modelo no memorice la forma de la pregunta.
Comparé tres opciones con 40 preguntas escritas a mano.
TF-IDF llegó a 0,82 de F1, embeddings a 0,975 y el LLM few-shot a 1,00.
Elegí el LLM: tarda unos 800 milisegundos, menos que generar la respuesta."

### 8. Ejercicio 1 (4:30 – 5:10)

"El asistente recuerda los últimos tres turnos.
Si pregunto por 'esa cafetera', reescribe la pregunta con el nombre completo.
Al principio también reescribía preguntas fuera de tema y las convertía en preguntas de producto. Agregué una salvaguarda.
Detecta el idioma, y cuando no tiene evidencia pide reformular. No inventa."

### 9. Agente ReAct (5:10 – 5:55)

*(Avanzar línea por línea de la traza.)*

"En el ejercicio 2 armé un agente ReAct con LangChain y cuatro herramientas.
En la primera prueba obligatoria primero busca las aspiradoras más vendidas.
Después usa esos nombres para pedir precio, puntaje y tasa de devolución, y por último busca las reseñas.
Todos los números coinciden con Pandas."

### 10. Resultados (5:55 – 6:20)

"En la corrida final pasan las 23 pruebas: 5 del checkpoint, 7 propias del ejercicio 1 y 11 del agente.
Correctas significa que cada número coincide con el cálculo en Pandas."

### 11. Problemas que enfrenté (6:20 – 7:35)

*(Esta es la filmina central. Avanzar evento por evento.)*

"El mayor desafío fue que el modelo de 4 mil millones de parámetros no es determinista, ni siquiera con temperatura cero.
Cuento tres casos.
Uno: el agente dijo que una garantía estaba vigente cuando había vencido. El modelo hacía mal la cuenta de fechas. Ahora la fecha la calcula SQLite.
Dos: los gráficos de vendedores salían como series temporales. La palabra 'devoluciones' contiene 'evolución'. Lo arreglé con una expresión regular.
Tres: ante 'blenders' en inglés, el SQL buscaba batidoras y el agente repitió la misma llamada diez veces hasta cortar. Ahora los argumentos van en español.
Cada arreglo en el prompt podía romper otra prueba. Por eso volví a correr todo cada vez."

### 12. Decisión de diseño (7:35 – 8:05)

"La lección principal: con un modelo chico, el LLM decide qué hacer y el código hace las cuentas.
Las correcciones en código no volvieron a fallar. Las del prompt solo bajan la probabilidad de error.
Y la verificación con Pandas fue clave. Un error como 311 unidades en lugar de 337 suena creíble."

### 13. Error inducido (8:05 – 8:30)

"Para probar un error pedí borrar todas las devoluciones de 2024.
El agente se niega sin llamar herramientas.
Si lo intentara, hay dos defensas más: el validador solo acepta SELECT y la base está abierta en modo solo lectura."

### 14. Aplicación y mejoras (8:30 – 8:50)

"En una empresa, esto atiende clientes, ayuda en sucursales y genera indicadores, con los datos dentro del servidor.
Como mejora usaría un modelo más grande solo para generar SQL y Cypher, y evaluaría cada prueba varias veces."

### 15. Cierre (8:50 – 9:00)

"En resumen: tres fuentes, un clasificador y un agente, todo local y verificado contra Pandas. Gracias."

---

## Checklist antes de grabar

- [ ] Ensayar una vez con cronómetro. Apuntar a 8:30–9:30.
- [ ] Cámara encendida y visible durante todo el video.
- [ ] Probar el audio y la iluminación de la cara.
- [ ] Verificar que la webcam no tape texto de la filmina 11, que es la más cargada.
- [ ] Ocultar las notas (**N**) y la guía de cámara (**C**) antes de grabar.
- [ ] Duración final entre 7 y 10 minutos.
