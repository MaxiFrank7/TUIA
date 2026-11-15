# Progreso de Computer Vision

Leer `plan_cv.md` antes que este archivo. Actualizar este archivo al cerrar cada clase.

## Estado actual

- Fecha de última actualización: 15/11/2026.
- Fase: 3 (clases). Clase 1 dada el 15/11/2026. Esperando respuestas de Maxi.
- Semana del plan: 1 (16 al 22 nov).
- Clase en curso: 1, unidad 0, con `class_0_inicio_y_repaso.ipynb`. Tema: imagen como arreglo, convolución como producto punto, similitud coseno.
- Próxima clase: 2, unidad 1, con `class_1a_tecnicas_clasicas_vision.ipynb` y `class_1b_features_y_matching.ipynb`. Leer ambos completos antes.
- Entorno local probado: `D:\Github\TUIA\Segundo\2Cuatrimestre\4C_Imagenes1\venvPDI` tiene NumPy 2.5.3 y OpenCV 5.0.0. No tiene PyTorch.
- Proyecto en curso: ninguno. El C empieza en la semana 3.

## Fases cerradas

| Fase | Fecha | Resultado |
|---|---|---|
| 0 Inventario | 15/11/2026 | 18 notebooks y `TP_Viejo/` relevados. Temario de 11 unidades |
| 1 Diagnóstico | 15/11/2026 | 6 brechas detectadas |
| 2 Investigación y plan | 15/11/2026 | 7 recursos, 9 ofertas, 3 proyectos, plan de 17 semanas. Aprobado |

## Respuestas del diagnóstico

| Pregunta | Respuesta de Maxi | Resultado |
|---|---|---|
| 1 Sobel y features clásicas | Sobel detecta bordes. No vio Harris, SIFT ni ORB | Parcial |
| 2 Salida y pesos de una capa convolucional | No sabe | Brecha |
| 3 Similitud coseno y PCA | PCA reduce dimensiones. No calculó el coseno | Parcial |
| 4 Descenso por gradiente, softmax, overfitting | Busca un mínimo. No recuerda softmax ni overfitting | Parcial |
| 5 PyTorch | Nunca entrenó una red | Brecha |
| 6 Herramientas | GitHub Desktop. Docker olvidado. GPU AMD RX 5700 | Brecha en Git por consola y Docker |

## Brechas

| # | Brecha | Estado |
|---|---|---|
| 1 | PyTorch y ciclo de entrenamiento | Abierta |
| 2 | Softmax, pérdida, overfitting | Abierta |
| 3 | Aritmética de una capa convolucional | Abierta |
| 4 | Producto punto, norma, similitud coseno | Abierta |
| 5 | Harris, SIFT, ORB, matching | Abierta |
| 6 | Git por consola y Docker | Abierta |

## Avance semanal

| Sem. | Fechas | Clase | Ejercicios | Proyecto | Notas |
|---|---|---|---|---|---|
| 1 | 16 al 22 nov | Clase 1 dada | Esperando respuestas | Pendiente: repositorio y Git por consola | |
| 2 | 23 al 29 nov | Pendiente | Pendiente | Pendiente | |
| 3 | 30 nov al 6 dic | Pendiente | Pendiente | Pendiente | |
| 4 | 7 al 13 dic | Pendiente | Pendiente | Pendiente | |
| 5 | 14 al 20 dic | Pendiente | Pendiente | Pendiente | |
| 6 | 21 al 27 dic | Pendiente | Pendiente | Pendiente | |
| 7 | 28 dic al 3 ene | Pendiente | Pendiente | Pendiente | |
| 8 | 4 al 10 ene | Pendiente | Pendiente | Pendiente | |
| 9 | 11 al 17 ene | Pendiente | Pendiente | Pendiente | |
| 10 | 18 al 24 ene | Pendiente | Pendiente | Pendiente | |
| 11 | 25 al 31 ene | Pendiente | Pendiente | Pendiente | |
| 12 | 1 al 7 feb | Pendiente | Pendiente | Pendiente | |
| 13 | 8 al 14 feb | Pendiente | Pendiente | Pendiente | |
| 14 | 15 al 21 feb | Pendiente | Pendiente | Pendiente | |
| 15 | 22 al 28 feb | Pendiente | Pendiente | Pendiente | |
| 16 | 1 al 7 mar | Pendiente | Pendiente | Pendiente | |
| 17 | 8 al 14 mar | Pendiente | Pendiente | Pendiente | |

## Registro de clases

Agregar una entrada por clase con este formato:

```
### Clase N: tema (fecha)
- Notebook leído: archivo
- Ejercicios: resultado de cada uno
- Preguntas de control: resultado de cada una
- Errores a repasar:
- Brechas que cambian de estado:
```

Sin entradas todavía.

## Proyectos

| Proyecto | Estado | Repositorio | Próximo paso |
|---|---|---|---|
| C: clasificador EuroSAT | No iniciado | Sin crear | Semana 3: explorar el dataset |
| A: conteo de vehículos en video | No iniciado | Sin crear | Semana 8: grabar video y etiquetar |
| B: buscador por similitud | Reemplazo del A | Sin crear | Solo si se descarta el A |

## Permisos pendientes

Pedir permiso a Maxi antes de cada uno:

- Instalar uv y crear el entorno con Python 3.12.
- Instalar PyTorch, torchvision y OpenCV en el entorno.
- Descargar EuroSAT.
- Instalar Docker Desktop.

## Pendientes de Maxi

- Confirmar la fecha de inicio de la cursada cuando la FCEIA publique el calendario 2027.
- Abrir la oferta de Zowl Labs y anotar los requisitos: https://to.indeed.com/aarwxzvvxrj7
- Avisar si la cátedra cambia el TP o el orden de las clases.
