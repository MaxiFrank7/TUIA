"""Cinco comparaciones visuales del TP2 sin ejecutar problema1.py ni problema2.py.

Copia las funciones y constantes de los scripts del TP. Solo lee imágenes del TP.
Las figuras se guardan junto a este script (scratchpad).
Uso: python comparar_extra.py [blur] [dil] [barrido] [cascada] [img03]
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
QUE = set(sys.argv[1:]) or {'blur', 'dil', 'barrido', 'cascada', 'img03'}

# ---------------------------------------------------------------- Problema 1 (problema1.py:11-15, 41-55, 72-84)
K_BLUR, CANNY_TH1, CANNY_TH2, K_DIL, K_OPEN, FF_TH = 15, 15, 45, 35, 41, 15.5


def imfillhole_v2(img):
    ff = img.copy()
    h, w = img.shape[:2]
    cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 255)
    return img | cv2.bitwise_not(ff)


def elipse(k):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))


def pipeline_p1(gray, kb=K_BLUR, t1=CANNY_TH1, t2=CANNY_TH2, kd=K_DIL, ko=K_OPEN):
    can = cv2.Canny(cv2.GaussianBlur(gray, (kb, kb), 0), t1, t2)
    relleno = imfillhole_v2(cv2.dilate(can, elipse(kd)))
    seg = cv2.morphologyEx(cv2.erode(relleno, elipse(kd)), cv2.MORPH_OPEN, elipse(ko))
    return can, relleno, seg


def factores_forma(seg):
    n, lab = cv2.connectedComponents(seg, connectivity=8)
    ff = []
    for k in range(1, n):
        cnt, _ = cv2.findContours((lab == k).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        ff.append(cv2.arcLength(cnt[0], True) ** 2 / cv2.contourArea(cnt[0]))
    return np.array(ff)


def resumen_ff(seg):
    ff = factores_forma(seg)
    circ, no_circ = ff[ff < FF_TH], ff[ff >= FF_TH]
    txt = f'{len(ff)} objetos: {len(circ)} circ. + {len(no_circ)} no circ.'
    if len(circ) and len(no_circ):
        txt += f'\n1/Fp circ. máx {circ.max():.2f} · no circ. {", ".join(f"{v:.1f}" for v in sorted(no_circ)[:3])}'
    return txt


def sin_ejes(ax):
    for a in np.ravel(ax):
        a.set_xticks([]); a.set_yticks([])


if QUE & {'blur', 'dil'}:
    gray_m = cv2.cvtColor(cv2.imread(str(TP / 'monedas.jpg')), cv2.COLOR_BGR2GRAY)

if 'blur' in QUE:
    KS = [5, 9, 13, 15, 17, 21]
    fig, ax = plt.subplots(2, len(KS), figsize=(4 * len(KS), 7.8))
    for j, kb in enumerate(KS):
        can, _, seg = pipeline_p1(gray_m, kb=kb)
        txt = resumen_ff(seg)
        print(f'blur {kb:>2} | bordes {np.count_nonzero(can):>7} | {txt.replace(chr(10), " | ")}')
        ax[0, j].imshow(can, cmap='gray'); ax[0, j].set_title(f'Blur {kb}x{kb} → Canny 15/45\n{np.count_nonzero(can)} px de borde', fontsize=10)
        ax[1, j].imshow(seg, cmap='gray'); ax[1, j].set_title(txt, fontsize=9)
    sin_ejes(ax)
    fig.suptitle('P1 · Barrido del kernel Gaussiano (Canny 15/45, dilatación/erosión 35, apertura 41 fijos)')
    fig.tight_layout(); fig.savefig(SALIDA / 'comp_p1_blur.png', dpi=110); plt.close(fig)

if 'dil' in QUE:
    KD = [9, 15, 21, 27, 35, 45]
    fig, ax = plt.subplots(2, len(KD), figsize=(4 * len(KD), 7.8))
    for j, kd in enumerate(KD):
        _, relleno, seg = pipeline_p1(gray_m, kd=kd)
        n_rel = cv2.connectedComponents(relleno, connectivity=8)[0] - 1
        txt = resumen_ff(seg)
        print(f'dil {kd:>2} | tras relleno {n_rel:>4} | {txt.replace(chr(10), " | ")}')
        ax[0, j].imshow(relleno, cmap='gray'); ax[0, j].set_title(f'Dilatación {kd}x{kd} + relleno\n{n_rel} componentes', fontsize=10)
        ax[1, j].imshow(seg, cmap='gray'); ax[1, j].set_title(f'Erosión {kd} + apertura 41\n' + txt, fontsize=9)
    sin_ejes(ax)
    fig.suptitle('P1 · Barrido de la dilatación (blur 15, Canny 15/45, apertura 41 fijos; erosión con el mismo elemento)')
    fig.tight_layout(); fig.savefig(SALIDA / 'comp_p1_dilatacion.png', dpi=110); plt.close(fig)

# ---------------------------------------------------------------- Problema 2 (problema2.py:11-17, 37-58, 80-96)
UMBRALES = range(20, 241, 5)
AREA_MIN, AREA_MAX, RA_MIN, RA_MAX = 15, 300, 1.5, 3.0
DIF_ALTO, DIF_Y, DIF_X, MARGEN_X, MARGEN_Y = 0.25, 0.5, 6, 0.8, 0.6


def candidatos(gray, T, conn=8, se=None):
    _, th = cv2.threshold(gray, T, 255, cv2.THRESH_BINARY)
    if se is not None:                       # solo para la prueba de erosión de img03
        th = cv2.erode(th, se)
    stats = cv2.connectedComponentsWithStats(th, connectivity=conn, ltype=cv2.CV_32S)[2][1:]
    st_area = stats[(stats[:, 4] >= AREA_MIN) & (stats[:, 4] <= AREA_MAX)]
    ra = st_area[:, 3] / st_area[:, 2]
    return th, stats, st_area, st_area[(ra >= RA_MIN) & (ra <= RA_MAX)]


def agrupar(st):
    mejor = []
    for a in st:
        g = [b for b in st if abs(b[3] - a[3]) <= DIF_ALTO * a[3] and abs(b[1] - a[1]) <= DIF_Y * a[3] and abs(b[0] - a[0]) <= DIF_X * a[3]]
        if len(g) > len(mejor):
            mejor = g
    return sorted(mejor, key=lambda s: s[0])


def elegir_T(gray, umbrales=UMBRALES, **kw):
    grupos = {T: agrupar(candidatos(gray, T, **kw)[3]) for T in umbrales}
    validos = [len(g) for g in grupos.values() if len(g) <= 6]
    n_max = max(validos) if validos else 0
    Ts = [T for T, g in grupos.items() if len(g) == n_max]
    return Ts[len(Ts) // 2], n_max, Ts, grupos


def caja_patente(grupo, H, W):
    g = np.array(grupo); alto = g[:, 3].mean()
    return (max(int(g[:, 0].min() - MARGEN_X * alto), 0), max(int(g[:, 1].min() - MARGEN_Y * alto), 0),
            min(int((g[:, 0] + g[:, 2]).max() + MARGEN_X * alto), W), min(int((g[:, 1] + g[:, 3]).max() + MARGEN_Y * alto), H))


def pipeline_p2(gray, umbrales=UMBRALES, **kw):
    T, n_max, Ts, grupos = elegir_T(gray, umbrales, **kw)
    x0, y0, x1, y1 = caja_patente(grupos[T], *gray.shape)
    car = agrupar(candidatos(gray[y0:y1, x0:x1], T, **kw)[3])
    return T, Ts, (x0, y0, x1, y1), car


def cajas(img, st, color, grosor=1):
    for x, y, w, h in [s[:4] for s in st]:
        cv2.rectangle(img, (int(x), int(y)), (int(x + w - 1), int(y + h - 1)), color, grosor)
    return img


def leer(n):
    rgb = cv2.cvtColor(cv2.imread(str(TP / f'{n}.png')), cv2.COLOR_BGR2RGB)
    return rgb, cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)


if 'barrido' in QUE:
    imgs = ['img01', 'img12']
    TV = [70, 95, 120, 145, 165, 190, 215]
    fig = plt.figure(figsize=(3 * len(TV), 9))
    gs = fig.add_gridspec(3, len(TV), height_ratios=[1.4, 1, 1])
    axc = fig.add_subplot(gs[0, :])
    for fila, n in enumerate(imgs, start=1):
        rgb, gray = leer(n)
        T, n_max, Ts, grupos = elegir_T(gray)
        x0, y0, x1, y1 = caja_patente(grupos[T], *gray.shape)
        m = 25
        x0, y0, x1, y1 = max(x0 - m, 0), max(y0 - m, 0), min(x1 + m, gray.shape[1]), min(y1 + m, gray.shape[0])
        cuenta = [len(grupos[t]) for t in UMBRALES]
        print(f'{n}: T con {n_max} caracteres {Ts[0]}-{Ts[-1]} | T usado {T}')
        axc.plot(list(UMBRALES), cuenta, marker='o', ms=3, label=f'{n}: 6 caracteres con T {Ts[0]}–{Ts[-1]} (usa {T})')
        for j, t in enumerate(TV):
            th = cv2.cvtColor(candidatos(gray, t)[0], cv2.COLOR_GRAY2RGB)
            cajas(th, grupos[t], (0, 255, 0))
            a = fig.add_subplot(gs[fila, j])
            a.imshow(th[y0:y1, x0:x1], interpolation='nearest')
            a.set_title(f'{n} · T={t} · {len(grupos[t])} agrupados', fontsize=9, color='green' if len(grupos[t]) == 6 else 'black')
            a.set_xticks([]); a.set_yticks([])
    axc.axhline(6, color='gray', ls='--', lw=1)
    axc.set_xlabel('Umbral T'); axc.set_ylabel('Tamaño del grupo (filtro por cercanía)')
    axc.legend(); axc.grid(alpha=.3)
    axc.set_title('P2 · Barrido de umbral global: los rangos que dan 6 caracteres no se superponen')
    fig.tight_layout(); fig.savefig(SALIDA / 'comp_p2_barrido_umbral.png', dpi=110); plt.close(fig)

if 'cascada' in QUE:
    rgb, gray = leer('img05')
    T, n_max, Ts, grupos = elegir_T(gray)
    th, stats, st_area, st_ra = candidatos(gray, T)
    grupo = grupos[T]
    print(f'img05: T={T} | {len(stats)} -> {len(st_area)} -> {len(st_ra)} -> {len(grupo)}')
    etapas = [(cv2.cvtColor(th, cv2.COLOR_GRAY2RGB), f'Umbral T={T}'),
              (cajas(rgb.copy(), stats, (255, 0, 0)), f'Componentes conectadas: {len(stats)}'),
              (cajas(rgb.copy(), st_area, (255, 140, 0)), f'Área {AREA_MIN}–{AREA_MAX} px: {len(st_area)}'),
              (cajas(rgb.copy(), st_ra, (255, 255, 0)), f'Alto/ancho {RA_MIN}–{RA_MAX}: {len(st_ra)}'),
              (cajas(rgb.copy(), grupo, (0, 255, 0), 2), f'Cercanía: {len(grupo)}')]
    fig, ax = plt.subplots(1, len(etapas), figsize=(5 * len(etapas), 3.6))
    for a, (im, t) in zip(ax, etapas):
        a.imshow(im); a.set_title(t, fontsize=11)
    sin_ejes(ax)
    fig.suptitle('P2 · img05: candidatos que sobreviven a cada filtro')
    fig.tight_layout(); fig.savefig(SALIDA / 'comp_p2_cascada_img05.png', dpi=110); plt.close(fig)

if 'img03' in QUE:
    rgb, gray = leer('img03')
    T, Ts, (x0, y0, x1, y1), car = pipeline_p2(gray)
    m = 6
    zx0, zy0, zx1, zy1 = max(x0 - m, 0), max(y0 - m, 0), x1 + m, y1 + m
    # Componente que contiene a la D con T=120 (md P2:119)
    th120, st120, _, _ = candidatos(gray, 120)
    dentro = st120[(st120[:, 0] >= x0) & (st120[:, 0] < x1) & (st120[:, 1] >= y0) & (st120[:, 1] < y1)]
    d = dentro[(dentro[:, 4] >= AREA_MIN) & (dentro[:, 4] <= AREA_MAX)]
    d = d[np.argmin(d[:, 0])] if len(d) else None
    variantes = [('Base: paso 5, 8-con.', dict()),
                 ('Paso 1', dict(umbrales=range(20, 241, 1))),
                 ('4-conectividad', dict(conn=4)),
                 ('Erosión 2 filas x 1 col.', dict(se=np.ones((2, 1), np.uint8))),
                 ('Erosión 1 fila x 2 col.', dict(se=np.ones((1, 2), np.uint8))),
                 ('Erosión 2x2', dict(se=np.ones((2, 2), np.uint8)))]
    nombres = [f'img{i:02d}' for i in range(1, 13)]
    grises = {n: leer(n)[1] for n in nombres}
    fig, ax = plt.subplots(2, 4, figsize=(18, 7.5))
    ax = ax.ravel()
    zoom = cv2.cvtColor(th120, cv2.COLOR_GRAY2RGB)
    if d is not None:
        cajas(zoom, [d], (255, 0, 0))
        print(f'img03 T=120: componente más a la izquierda del recorte {d[2]}x{d[3]} px (ancho x alto), área {d[4]}')
    ax[0].imshow(rgb[zy0:zy1, zx0:zx1], interpolation='nearest'); ax[0].set_title('img03 · patente original', fontsize=10)
    ax[1].imshow(zoom[zy0:zy1, zx0:zx1], interpolation='nearest')
    ax[1].set_title(f'T=120: D + marco = {d[2]}x{d[3]} px' if d is not None else 'T=120', fontsize=10)
    for k, (titulo, kw) in enumerate(variantes, start=2):
        ok = 0
        for n in nombres:
            ok += len(pipeline_p2(grises[n], **kw)[3]) == 6
        Tv, Tsv, (a0, b0, a1, b1), carv = pipeline_p2(gray, **kw)
        th = cv2.cvtColor(candidatos(gray[b0:b1, a0:a1], Tv, conn=kw.get('conn', 8), se=kw.get('se'))[0], cv2.COLOR_GRAY2RGB)
        cajas(th, carv, (0, 255, 0))
        print(f'{titulo:<26} | img03: {len(carv)}/6 con T={Tv} | imágenes con 6: {ok}/12')
        ax[k].imshow(th, interpolation='nearest')
        ax[k].set_title(f'{titulo}\nimg03: {len(carv)}/6 (T={Tv}) · 12 imágenes: {ok}/12 OK', fontsize=10)
    sin_ejes(ax)
    fig.suptitle('P2 · Alternativas probadas para separar la D del marco en img03 (filtros del TP sin aflojar)')
    fig.tight_layout(); fig.savefig(SALIDA / 'comp_p2_img03_alternativas.png', dpi=110); plt.close(fig)
