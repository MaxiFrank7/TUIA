# Plan de estudio de Computer Vision

Plan aprobado por Maxi el 15/11/2026. Todas las URL se consultaron ese día.

## Cómo retomar en otra sesión

1. Leer este archivo completo.
2. Leer `progreso.md` para saber la semana y la clase actual.
3. Leer completo el notebook de la clase antes de explicarla.
4. Dar una clase por vez, en el orden de la tabla semanal.
5. Actualizar `progreso.md` al cerrar cada clase.

## Contexto

- Maxi estudia la Tecnicatura Universitaria en Inteligencia Artificial (FCEIA, UNR).
- Cursa Computer Vision en marzo de 2027.
- Base declarada: solo Procesamiento de Imágenes.
- Meta: un proyecto de Computer Vision en GitHub antes de cursar, y un trabajo en el área.
- Dedicación: 10 horas por semana.
- Hardware: GPU AMD RX 5700. Los entrenamientos corren en Google Colab con GPU T4.

## Reglas de trabajo

1. Los apuntes de la cátedra son la fuente principal. Leerlos antes de explicar.
2. La carpeta de apuntes es solo lectura. No modificar ni borrar nada.
3. Los archivos nuevos van solo en `estudio_cv\`.
4. Preguntar antes de instalar paquetes, descargar datasets o ejecutar código pesado.
5. Citar el archivo en cada dato de los apuntes. Citar URL y fecha en cada dato de la web.
6. Marcar `[no verificado]` lo que no se pueda comprobar. No inventar cursos, versiones, links ni requisitos.
7. Trabajar por fases y detenerse al final de cada una.
8. Escribir con las reglas de humanizer: frases cortas, sin remates, sin relleno.

## Formato de cada clase (Fase 3)

1. La idea en una frase.
2. La explicación desde cero, anclada a procesamiento de imágenes.
3. Una intuición con ejemplo simple. Cada símbolo de las fórmulas explicado.
4. Código corto en Python, comentado, con el stack de los apuntes.
5. Errores comunes.
6. Tres ejercicios y dos preguntas de control.
7. La conexión con el proyecto de portfolio.

Después de la clase: esperar las respuestas, corregirlas y actualizar `progreso.md`.

## Temario de la cátedra

Orden tomado del número de cada archivo. Los apuntes no traen cronograma.

| Unidad | Tema | Archivos |
|---|---|---|
| 0 | Repaso: imagen como matriz, espacios de color, histogramas, convolución | `class_0_inicio_y_repaso.ipynb` |
| 1 | Visión clásica: Sobel, Canny, Harris, pirámides, SIFT, ORB, matching | `class_1a_tecnicas_clasicas_vision.ipynb`, `class_1b_features_y_matching.ipynb` |
| 2 | Datasets y CNN base: anotaciones, backbone, neck, head, ResNet50, Faster R-CNN, IoU, mAP | `Class_1_Convolutions_Datasets_CNN_and_Base_Architecture.ipynb`, `class_1c_redes_neuronales_cnn.ipynb` |
| 3 | CNN modernas: normalización, depthwise, ConvNeXt, EfficientNetV2, YOLO, Mask R-CNN, SE, CBAM | `Class_2_Modern_CNN.ipynb` |
| 4 | Transfer learning: fine-tuning, embeddings, similitud coseno, domain shift | `Class_2_Hands_on_lab.ipynb`, `class_2a_cnn_modernas.ipynb`, `class_2b_features_similitud_transfer_learning.ipynb` |
| 5 | Conceptos de detección: anchors, RoI Align, NMS, AP, mAP, focal loss, pérdidas IoU | `class_3_Key_Concepts_for_Deep_Learning_CV.ipynb`, `class_3_key_concepts.ipynb` |
| 6 | Transformers y reconocimiento facial: self-attention, ViT, MTCNN, InsightFace, ArcFace, pgvector | `class_4_ViT_and_FD.ipynb`, `class_4_reconocimiento_facial.ipynb` |
| 7 | DINOv2, DINOv3, Swin, DETR, segmentación panóptica | `class_5_Dino_Detr_and_Swin.ipynb`, `class_5_dino_detr_y_swin.ipynb` |
| 8 | SAM 3, CLIP, SigLIP, Grounding DINO | `class_6_Clip_and_SAM.ipynb` |
| 9 | Tracking y rendimiento: Kalman, ByteTrack, BoT-SORT, YOLO11, CPU contra GPU | `class_7_CPU_vs_GPU_YOLOV11_vs_SAM3.ipynb` |
| 10 | Modelos generativos: difusión, latent diffusion, CFG, LoRA, ControlNet | `class8_stable_diffusion_course.ipynb` |

El trabajo práctico de la edición anterior es un sistema de reconocimiento facial completo. Fuente: `TP_Viejo/ENUNCIADO.md`. La entrega fue el 03/11/2026 según `TP_Viejo/ENUNCIADO_TP_Reconocimiento_Facial.pdf`.

## Herramientas de la cátedra

| Uso | Herramienta | Fuente |
|---|---|---|
| Lenguaje | Python 3.12 | `TP_Viejo/README.md` |
| Entorno | Google Colab con GPU T4 | `class_5_dino_detr_y_swin.ipynb` |
| Redes | PyTorch 2.11.0, torchvision 0.26.0, timm 1.0.26 | `TP_Viejo/requirements.txt` |
| Imagen clásica | OpenCV, opencv-contrib, NumPy, PIL, matplotlib | `class_1b_features_y_matching.ipynb` |
| Modelos preentrenados | transformers, ultralytics, diffusers, peft | `class_6_Clip_and_SAM.ipynb`, `class8_stable_diffusion_course.ipynb` |
| Facial | facenet-pytorch, insightface 0.7.3, onnxruntime 1.24.4 | `class_4_ViT_and_FD.ipynb`, `TP_Viejo/requirements.txt` |
| Métricas | scikit-learn, torchmetrics, pycocotools | `class_3_key_concepts.ipynb` |
| Datos | albumentations 2.0.8, datasets, kagglehub | `TP_Viejo/requirements.txt`, `class_4_ViT_and_FD.ipynb` |
| App del TP | FastAPI, Gradio, PostgreSQL con pgvector, Docker, uv | `TP_Viejo/README.md` |

Fricciones conocidas:

- `class_4_ViT_and_FD.ipynb` fija Pillow 9.5.0. `class_4_reconocimiento_facial.ipynb` pide Pillow 11 o superior. Usar entornos separados.
- `facebook/sam3` es un repositorio con acceso restringido en Hugging Face. Fuente: `class_6_Clip_and_SAM.ipynb`.
- AMD no lista la RX 5700 para PyTorch en Windows. Fuente: https://www.amd.com/en/resources/support-articles/release-notes/RN-AMDGPU-WINDOWS-PYTORCH-7-2.html

## Brechas detectadas (diagnóstico del 15/11/2026)

| # | Brecha | Dónde pesa | Cuándo se cierra |
|---|---|---|---|
| 1 | PyTorch y ciclo de entrenamiento | Unidades 2 a 10 y el TP | Semanas 1 a 4 |
| 2 | Fundamentos de redes: softmax, pérdida, overfitting | Unidades 2 a 6 y el TP | Semana 3 |
| 3 | Aritmética de una capa convolucional | Unidades 2, 3 y 5 | Semana 4 |
| 4 | Vectores: producto punto, norma, similitud coseno | Unidades 4, 6, 8 y el TP | Semana 1 |
| 5 | Features clásicas: Harris, SIFT, ORB, matching | Unidad 1 | Semana 2 |
| 6 | Git por consola y Docker | Entrega del TP | Semanas 1, 2 y 15 |

Sin dato todavía: nivel de NumPy, lectura técnica en inglés, métricas de evaluación.

## Recursos externos

| # | Recurso | Costo | Última actualización | Uso en el plan |
|---|---|---|---|---|
| 1 | PyTorch: Learn the Basics. https://docs.pytorch.org/tutorials/beginner/basics/intro.html | Gratis | 20/01/2026, versión 2.15 | Semanas 1 y 3 |
| 2 | MIT 6.S191. https://introtodeeplearning.com/ | Gratis, licencia MIT | Edición 30/03 al 25/05/2026 | Semanas 3 y 4 |
| 3 | Stanford CS231n. https://cs231n.stanford.edu/schedule.html | Gratis (slides y tareas) | Spring 2026 | Semanas 5, 9, 10, 12 y 15 |
| 4 | Hugging Face Computer Vision Course. https://huggingface.co/learn/computer-vision-course/unit0/welcome/welcome | Gratis [no verificado] | [no verificado] | Semanas 6, 11 y 13 |
| 5 | Documentación de Ultralytics. https://docs.ultralytics.com/ | Gratis | 06/11/2026 | Semanas 8 y 14 |
| 6 | openHPI: Practical Computer Vision with PyTorch. https://open.hpi.de/courses/computervision2025 | Gratis [no verificado] | 24/11/2025 | Semanas 7 y 16 |
| 7 | OpenCV Bootcamp. https://opencv.org/university/free-opencv-course/ | Gratis | [no verificado] | Semana 2 |

Descartados por tener más de 12 meses sin actualizar:

- fast.ai. https://course.fast.ai/ muestra la edición 2022.
- learnpytorch.io. El libro gratis dice "Last update: April 16 2023". Sirve como consulta.

Los videos 2026 de CS231n son solo para alumnos de Stanford. Hay videos públicos de años anteriores.

## Mercado laboral

No apareció ninguna oferta junior de Computer Vision abierta en Argentina. Fuentes: Indeed Argentina, Get on Board y búsqueda web.

| # | Oferta | Lugar | Fecha | Experiencia | Habilidades |
|---|---|---|---|---|---|
| 1 | Computer Vision / AI Systems Engineer, WAKAPI. https://to.indeed.com/aaw9f796zkn7 | Mendoza | 29/09/2026 | 3+ años | Python, PyTorch, OpenCV, YOLO, DETR, tracking, OCR, video en vivo, ONNX, TensorRT |
| 2 | ML Engineer Edge AI & Computer Vision, Marvik. https://marvik.na.teamtailor.com/jobs/673303-machine-learning-engineer-edge-ai-computer-vision | Remoto | 03/08/2026 (Indeed) | No indica años | Python, C++, PyTorch, OpenCV, Docker, Git, ONNX, TensorRT, inglés avanzado |
| 3 | Backend SSR Computer Vision & AI, Talent Connect. https://to.indeed.com/aaygvf8z2bnf | CABA, híbrido | 05/06/2026 | Semi senior | Python, FastAPI, PostgreSQL, Azure, video analytics, tests |
| 4 | AI Research Engineer Multi-Modal & Vision, Tether. https://to.indeed.com/aa7kfkzrlhf4 | Remoto global | 19/05/2026 | MS o PhD preferido | Modelos visión-lenguaje, fine-tuning, destilación, datasets |
| 5 | Computer Vision Engineer (Junior). https://freehire.me/jobs/computer-vision-engineer-junior-mqdp6m4k | Remoto global | 08/08/2026, cerrada | Junior | Python, OpenCV, CNN, álgebra lineal, PyTorch o TensorFlow |
| 6 | Computer Vision Engineer (Junior). https://freehire.me/jobs/computer-vision-engineer-junior-abymstin | Remoto global | 08/08/2026, cerrada | Junior | OpenCV, redes neuronales, proyectos personales valorados |
| 7 | Computer Vision, Retina Lab. https://www.getonbrd.com/empleos/machine-learning-ai/computer-vision-retina-lab-remote | Remoto global | 27/03/2026, cerrada | Lidera proyectos | OpenCV, scikit-image, clustering |
| 8 | Búsqueda Desarrollador Visión, Zowl Labs. https://to.indeed.com/aarwxzvvxrj7 | Buenos Aires | 13/11/2026 | [no verificado] | Detalle no leído |
| 9 | Analista Geo AI, Aeroterra. https://to.indeed.com/aajrqmv8dv88 | Buenos Aires | 22/08/2026 | [no verificado] | Detalle no leído |

Habilidades más repetidas en las 7 ofertas con detalle leído:

- Python y OpenCV: 5 ofertas cada una.
- PyTorch: 3 ofertas.
- ONNX o TensorRT: 2 ofertas.
- Backend con FastAPI, PostgreSQL, Docker y Git: 2 ofertas.
- Curado de datasets: 2 ofertas.
- Inglés avanzado: 2 ofertas.
- Detección con YOLO o DETR, tracking y video: 1 oferta directa y 1 por video analytics.

Las ofertas abiertas en Argentina piden 3 años o perfil semi senior. El backend en Python con visión es una entrada posible.

## Proyectos de portfolio

Orden aprobado: primero el C, después el A. El B queda como reemplazo del A.

### Proyecto C: clasificador de imágenes satelitales (semanas 3 a 7)

- Problema: clasificar uso del suelo en imágenes satelitales.
- Dataset: EuroSAT, el mismo de `Class_2_Hands_on_lab.ipynb`.
- Modelos: CNN propia contra ResNet con transfer learning.
- Stack: PyTorch, torchvision, timm, scikit-learn, Colab.
- Entregables: notebook ejecutado, curvas, matriz de confusión, análisis de errores, modelo en ONNX, README.
- Demuestra: ciclo de entrenamiento, evaluación y transfer learning.

### Proyecto A: conteo de vehículos en video (semanas 8 a 16)

- Problema: contar vehículos que cruzan una línea en una esquina de Rosario.
- Dataset: video propio, 300 a 500 frames etiquetados a mano. Difuminar caras y patentes.
- Modelos: YOLO26 con fine-tuning contra un detector tipo DETR. Tracking con ByteTrack.
- Stack: PyTorch, Ultralytics, OpenCV, ONNX, FastAPI, Docker, Colab.
- Entregables: repositorio, dataset documentado, tabla de mAP, benchmark de latencia en CPU, demo en video.
- Demuestra: detección, tracking, video, ONNX, curado de datos y backend.

### Proyecto B: buscador de imágenes por similitud y por texto (reemplazo, 4 semanas)

- Problema: encontrar imágenes parecidas a una foto o a una frase.
- Dataset: Flowers-102, usado en `class_5_dino_detr_y_swin.ipynb`, o fotos propias.
- Modelos: embeddings de DINOv2 y CLIP, sin entrenamiento.
- Stack: PyTorch, transformers, PostgreSQL con pgvector, FastAPI, Docker, Gradio.
- Entregables: repositorio, métrica de recuperación top-K, demo web.
- Demuestra: embeddings, base vectorial, modelos multimodales y backend.

## Plan semanal

17 semanas, del 16/11/2026 al 14/03/2027. Inicio de cursada asumido: 15/03/2027 [no verificado]. Cada semana son 10 horas.

| Sem. | Fechas | Temas de la cátedra | Recurso externo | Ejercicio | Proyecto |
|---|---|---|---|---|---|
| 1 | 16 al 22 nov | Unidad 0: repaso. Vectores, norma, coseno | PyTorch Basics: Tensors | Ejercicio 5 de `class_0_inicio_y_repaso.ipynb` | Crear repositorio. Usar Git por consola |
| 2 | 23 al 29 nov | Unidad 1: Sobel, Canny, Harris, SIFT, ORB, matching | OpenCV Bootcamp | Ejercicio 6 de `class_1b_features_y_matching.ipynb` | Armar entorno con uv y Python 3.12 |
| 3 | 30 nov al 6 dic | Redes desde cero: pérdida, gradiente, softmax, overfitting | MIT 6.S191 clase 1. PyTorch Basics completo | Entrenar una red densa simple | C: explorar EuroSAT |
| 4 | 7 al 13 dic | Unidad 2: datasets, convolución, backbone, neck, head | MIT 6.S191 clase 3 | Calcular tamaños y pesos de capas | C: CNN propia |
| 5 | 14 al 20 dic | Unidad 2: ResNet50, Faster R-CNN, IoU, mAP | CS231n clase 6 | Ejercicios 1 y 2 de `class_1c_redes_neuronales_cnn.ipynb` | C: curvas y overfitting |
| 6 | 21 al 27 dic | Unidad 3: normalización, depthwise, ConvNeXt, EfficientNetV2 | Hugging Face unidad 2 | Ejercicio 1 de `class_2a_cnn_modernas.ipynb` | C: transfer learning con timm |
| 7 | 28 dic al 3 ene | Unidad 4: fine-tuning, embeddings, domain shift | openHPI módulo 1 | Ejercicio 2 de `class_2b_features_similitud_transfer_learning.ipynb` | C: errores, ONNX, README. Publicar |
| 8 | 4 al 10 ene | Unidad 3: Faster R-CNN, YOLO, Mask R-CNN | Ultralytics: entrenamiento | Ejercicio 3 de `class_2b_features_similitud_transfer_learning.ipynb` | A: grabar video y etiquetar |
| 9 | 11 al 17 ene | Unidad 5: anchors, NMS, AP, pérdidas | CS231n clase 9 | Ejercicio 2 de `class_3_key_concepts.ipynb` | A: primer fine-tuning y mAP |
| 10 | 18 al 24 ene | Unidad 6: self-attention y ViT | CS231n clase 8 | Programar la atención escalada | A: análisis de errores |
| 11 | 25 al 31 ene | Unidad 6: reconocimiento facial, ArcFace, pgvector | Hugging Face unidad 3 | Ejercicio 1 de `class_4_reconocimiento_facial.ipynb` | A: mejorar etiquetas |
| 12 | 1 al 7 feb | Unidad 7: DINOv2, DINOv3, Swin, DETR | CS231n clase 12 | Ejercicio 3 de `class_5_dino_detr_y_swin.ipynb` | A: segundo detector y comparación |
| 13 | 8 al 14 feb | Unidad 8: SAM 3, CLIP, Grounding DINO | Hugging Face unidades 4 y 11 | Clasificar EuroSAT con CLIP zero-shot | A: etiquetado asistido |
| 14 | 15 al 21 feb | Unidad 9: Kalman, ByteTrack, BoT-SORT, latencia | Ultralytics: tracking | Medir latencia en CPU | A: tracking, conteo, ONNX |
| 15 | 22 al 28 feb | Unidad 10: difusión, LoRA, ControlNet | CS231n clases 13 y 14 | Un ejercicio inicial de `class8_stable_diffusion_course.ipynb` | A: API con FastAPI y Docker |
| 16 | 1 al 7 mar | Repaso. Lectura de `TP_Viejo/ENUNCIADO.md` | openHPI módulo 2 | Levantar la plantilla del TP | A: README, demo, publicar |
| 17 | 8 al 14 mar | Margen para atrasos | Ninguno | Pendientes | Actualizar perfil y postular |

Notas:

- La semana 3 no sigue un notebook. Cierra las brechas 1 y 2 antes de la unidad 2.
- La unidad 3 se parte en dos: arquitecturas en la semana 6, detección en la semana 8.
- La unidad 10 va liviana. Pesa poco en las ofertas.
- Los números de clase de CS231n corresponden a la edición Spring 2026.

## Puntos [no verificado]

- Fecha de inicio de la cursada 2027. No se encontró el calendario de la FCEIA.
- Orden real de dictado de las clases.
- Vigencia del TP de reconocimiento facial para 2027.
- Contenido completo de 17 notebooks. En la Fase 0 se leyeron títulos, imports e instalaciones.
- Requisitos de Zowl Labs y Aeroterra. Indeed limitó las consultas.
- Elegibilidad de Argentina en la oferta de Marvik.
- Costo y fecha de actualización del curso de Hugging Face.
- Costo de openHPI y fecha de actualización de OpenCV Bootcamp.
- Framework de los labs de MIT 6.S191.
- Las ofertas 5 y 6 muestran empresa desconocida y origen en Telegram.
