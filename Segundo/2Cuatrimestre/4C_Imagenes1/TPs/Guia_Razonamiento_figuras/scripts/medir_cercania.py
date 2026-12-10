"""Mide cuánto margen tienen las tolerancias del filtro por cercanía (problema2.py:14-16).

Copia candidatos/agrupar/elegir T de problema2.py, con las tolerancias como parámetros.
No ejecuta problema2.py. Solo lee las imágenes del TP.
"""
import cv2
import numpy as np
from pathlib import Path

TP = Path('D:/Github/TUIA/Segundo/2Cuatrimestre/4C_Imagenes1/TPs/Procesamiento_Imagenes_Grupo8_TP2')
UMBRALES = range(20, 241, 5)
AREA_MIN, AREA_MAX, RA_MIN, RA_MAX = 15, 300, 1.5, 3.0
BASE = dict(dh=0.25, dy=0.5, dx=6)
MARGEN_X, MARGEN_Y = 0.8, 0.6


def candidatos(gray, T):
    th = cv2.threshold(gray, T, 255, cv2.THRESH_BINARY)[1]
    st = cv2.connectedComponentsWithStats(th, connectivity=8, ltype=cv2.CV_32S)[2][1:]
    st = st[(st[:, 4] >= AREA_MIN) & (st[:, 4] <= AREA_MAX)]
    ra = st[:, 3] / st[:, 2]
    return st[(ra >= RA_MIN) & (ra <= RA_MAX)]


def agrupar(st, dh, dy, dx):
    mejor = []
    for a in st:
        g = [b for b in st if abs(b[3] - a[3]) <= dh * a[3] and abs(b[1] - a[1]) <= dy * a[3] and abs(b[0] - a[0]) <= dx * a[3]]
        if len(g) > len(mejor):
            mejor = g
    return sorted(mejor, key=lambda s: s[0])


def pipeline(gray, dh, dy, dx):
    grupos = {T: agrupar(candidatos(gray, T), dh, dy, dx) for T in UMBRALES}
    validos = [len(g) for g in grupos.values() if len(g) <= 6]
    if not validos:
        return None, []
    n_max = max(validos)
    Ts = [T for T, g in grupos.items() if len(g) == n_max]
    T = Ts[len(Ts) // 2]
    g = np.array(grupos[T])
    H, W = gray.shape
    alto = g[:, 3].mean()
    x0, y0 = max(int(g[:, 0].min() - MARGEN_X * alto), 0), max(int(g[:, 1].min() - MARGEN_Y * alto), 0)
    x1, y1 = min(int((g[:, 0] + g[:, 2]).max() + MARGEN_X * alto), W), min(int((g[:, 1] + g[:, 3]).max() + MARGEN_Y * alto), H)
    return T, agrupar(candidatos(gray[y0:y1, x0:x1], T), dh, dy, dx)


grises = {f'img{i:02d}': cv2.cvtColor(cv2.imread(str(TP / f'img{i:02d}.png')), cv2.COLOR_BGR2GRAY) for i in range(1, 13)}

print('== Medidas sobre los caracteres finales con las tolerancias del TP ==')
print('imagen | T | n | alto medio | dif. alto máx (en altos) | dif. y máx (en altos) | ancho del grupo (en altos) | hueco máx entre caracteres (en altos)')
peor = dict(dh=0, dy=0, dx=0)
for n, g in grises.items():
    T, car = pipeline(g, **BASE)
    c = np.array(car)
    h = c[:, 3].astype(float)
    dh = max(abs(h[i] - h[j]) / h[j] for i in range(len(c)) for j in range(len(c)))
    dy = max(abs(float(c[i, 1]) - float(c[j, 1])) / h[j] for i in range(len(c)) for j in range(len(c)))
    span = (c[:, 0].max() - c[:, 0].min()) / h.min()
    huecos = [(c[k + 1, 0] - (c[k, 0] + c[k, 2])) / h.mean() for k in range(len(c) - 1)]
    peor['dh'], peor['dy'], peor['dx'] = max(peor['dh'], dh), max(peor['dy'], dy), max(peor['dx'], span)
    print(f'{n} | {T:>3} | {len(c)} | {h.mean():4.1f} | {dh:4.2f} | {dy:4.2f} | {span:4.2f} | {max(huecos):4.2f}')
print('Peor caso en las 12:', {k: round(v, 2) for k, v in peor.items()})

print('\n== Barrido de cada tolerancia (las otras en su valor del TP): imágenes con 6 caracteres ==')
for nombre, clave, valores in [('Dif. de alto', 'dh', [0.05, 0.10, 0.15, 0.20, 0.25, 0.35, 0.50, 1.0]),
                               ('Dif. vertical', 'dy', [0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 2.0]),
                               ('Dist. horizontal', 'dx', [2, 3, 4, 5, 6, 8, 10, 15])]:
    for v in valores:
        p = dict(BASE); p[clave] = v
        ok = sum(len(pipeline(g, **p)[1]) == 6 for g in grises.values())
        marca = '  <-- TP' if v == BASE[clave] else ''
        print(f'{nombre:<17} {v:>5} -> {ok:>2}/12{marca}')
