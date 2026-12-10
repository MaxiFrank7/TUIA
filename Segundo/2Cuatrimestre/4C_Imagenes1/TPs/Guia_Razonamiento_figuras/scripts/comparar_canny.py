"""Compara umbrales de Canny sobre monedas.jpg sin ejecutar problema1.py.

Reproduce los pasos de problema1.py:72-91 (blur, Canny, morfología, componentes).
Solo cambia los umbrales de Canny. Lee la imagen; no escribe en el TP.
"""
import sys
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path

TP = Path('D:/Github/TUIA/Segundo/2Cuatrimestre/4C_Imagenes1/TPs/Procesamiento_Imagenes_Grupo8_TP2')
SALIDA = Path(__file__).parent

K_BLUR, K_DIL, K_OPEN = 15, 35, 41          # mismos valores que problema1.py:11-14
BAJOS = [int(x) for x in sys.argv[1:]] or [8, 10, 15, 20, 30, 50]   # alto = 3 * bajo (md, tabla de parámetros)


def imfillhole_v2(img):                     # copia de problema1.py:41-48
    ff = img.copy()
    h, w = img.shape[:2]
    cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 255)
    return img | cv2.bitwise_not(ff)


gray = cv2.cvtColor(cv2.imread(str(TP / 'monedas.jpg')), cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (K_BLUR, K_BLUR), 0)
se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (K_DIL, K_DIL))
se_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (K_OPEN, K_OPEN))

fig, ax = plt.subplots(2, len(BAJOS), figsize=(4 * len(BAJOS), 7.5))
for j, t1 in enumerate(BAJOS):
    t2 = 3 * t1
    can = cv2.Canny(blur, t1, t2)
    trozos = cv2.connectedComponents(can, connectivity=8)[0] - 1
    seg = cv2.morphologyEx(cv2.erode(imfillhole_v2(cv2.dilate(can, se)), se), cv2.MORPH_OPEN, se_open)
    n_obj = cv2.connectedComponents(seg, connectivity=8)[0] - 1
    print(f'Canny {t1:>2}/{t2:<3} | bordes {np.count_nonzero(can):>7} px | trozos {trozos:>5} | objetos tras apertura {n_obj}')
    ax[0, j].imshow(can, cmap='gray')
    ax[0, j].set_title(f'Canny {t1}/{t2}\n{np.count_nonzero(can)} px · {trozos} trozos', fontsize=10)
    ax[1, j].imshow(seg, cmap='gray')
    ax[1, j].set_title(f'Segmentación final\n{n_obj} objetos', fontsize=10)
for a in ax.ravel():
    a.set_xticks([]); a.set_yticks([])
fig.suptitle(f'monedas.jpg · blur {K_BLUR}x{K_BLUR} · dilatación/erosión {K_DIL} · apertura {K_OPEN}')
fig.tight_layout()
fig.savefig(SALIDA / 'comparacion_canny.png', dpi=110)
