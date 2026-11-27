"""Manifiesto de los recortes de diapositivas.

Cada entrada: (unidad, diapositiva): (x0, y0, x1, y1) como fracción de la página.
Uso:
  python recortes.py comparar            compara el manifiesto con los PNG actuales
  python recortes.py generar [claves]    regenera los PNG (todos o u2:71 ...)
  python recortes.py revisar <carpeta>   hojas con cada recuadro sobre la diapositiva completa
"""
import io, os, sys
import pymupdf
from PIL import Image, ImageChops, ImageDraw

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.dirname(R)
DPI = 170

RECORTES = {
    # U1
    ("u1", 6): (0, 0.3, 1, 0.92), ("u1", 7): (0.15, 0.47, 0.86, 0.97), ("u1", 11): (0, 0.18, 1, 1),
    ("u1", 17): (0.2, 0.2, 0.8, 0.91), ("u1", 18): (0, 0.25, 1, 0.97), ("u1", 19): (0, 0.18, 1, 1),
    ("u1", 21): (0.15, 0.25, 0.9, 0.97),
    # U2
    ("u2", 5): (0.55, 0.15, 1, 1), ("u2", 8): (0.05, 0.17, 0.95, 1), ("u2", 10): (0, 0.15, 1, 0.82),
    ("u2", 12): (0.55, 0.15, 0.95, 1), ("u2", 17): (0.2, 0.15, 0.8, 1), ("u2", 21): (0.18, 0.15, 1, 1),
    ("u2", 24): (0.1, 0.15, 0.95, 1), ("u2", 32): (0.5, 0.15, 1, 1), ("u2", 34): (0.3, 0.69, 0.75, 0.98),
    ("u2", 35): (0, 0.665, 1, 1), ("u2", 42): (0.05, 0.15, 0.95, 0.835), ("u2", 54): (0, 0.15, 1, 0.49),
    ("u2", 56): (0, 0.15, 1, 0.49), ("u2", 67): (0.575, 0.15, 1, 0.84), ("u2", 71): (0.19, 0.17, 0.845, 1),
    # U3
    ("u3", 17): (0, 0.15, 1, 1), ("u3", 21): (0.2, 0.15, 0.8, 0.75), ("u3", 36): (0, 0.15, 1, 1),
    ("u3", 43): (0.5, 0.15, 1, 0.92), ("u3", 45): (0.5, 0.15, 1, 0.89), ("u3", 50): (0.5, 0.15, 1, 0.9),
    ("u3", 53): (0, 0.15, 1, 1),
    # U4
    ("u4", 4): (0.527, 0.2, 0.99, 0.85), ("u4", 5): (0.565, 0.18, 1, 0.85), ("u4", 12): (0.46, 0.25, 1, 0.95),
    ("u4", 13): (0.23, 0.45, 0.8, 0.95), ("u4", 19): (0.15, 0.27, 0.85, 1), ("u4", 23): (0.21, 0.5, 0.835, 0.98),
    ("u4", 25): (0, 0.39, 1, 1), ("u4", 33): (0.1, 0.15, 0.95, 1), ("u4", 35): (0.15, 0.2, 0.85, 0.98),
    ("u4", 37): (0, 0.35, 1, 0.95), ("u4", 41): (0, 0.15, 1, 1), ("u4", 45): (0, 0.15, 1, 1),
    ("u4", 58): (0, 0.2, 1, 0.95), ("u4", 64): (0.25, 0.42, 0.765, 1),
    # U5
    ("u5", 20): (0, 0.15, 1, 1), ("u5", 21): (0, 0.41, 1, 1), ("u5", 24): (0, 0.15, 1, 1),
    ("u5", 25): (0, 0.15, 1, 1), ("u5", 38): (0.28, 0.45, 0.75, 1), ("u5", 44): (0.58, 0.37, 1, 1),
    ("u5", 53): (0, 0.2, 1, 0.745), ("u5", 55): (0, 0.15, 1, 1), ("u5", 64): (0, 0.15, 0.775, 1),
    # U6
    ("u6", 4): (0.13, 0.25, 0.95, 0.85), ("u6", 13): (0.1, 0.2, 1, 1), ("u6", 15): (0.25, 0.15, 0.8, 1),
    ("u6", 17): (0.2, 0.15, 0.8, 1), ("u6", 18): (0.1, 0.65, 0.9, 1), ("u6", 29): (0.2, 0.15, 0.85, 1),
    ("u6", 33): (0, 0.15, 1, 1),
}

# Texto lateral que se superpone con la figura. Se quita solo en memoria.
# El valor es la fracción de ancho: se quitan las líneas que empiezan antes.
QUITAR_TEXTO = {("u4", 4): 0.3}

_docs = {}
_limpias = set()


def pagina(u, n):
    if u not in _docs:
        U = u.upper()
        _docs[u] = pymupdf.open(os.path.join(BASE, U, f"Mineria_Datos_{U}.pdf"))
    pg = _docs[u][n - 1]
    if (u, n) in QUITAR_TEXTO and (u, n) not in _limpias:
        limite = pg.rect.width * QUITAR_TEXTO[(u, n)]
        for b in pg.get_text("dict")["blocks"]:
            for linea in b.get("lines", []):
                caja = pymupdf.Rect(linea["bbox"])
                if caja.x0 < limite and caja.y0 > pg.rect.height * 0.18:
                    pg.add_redact_annot(caja, fill=False)
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                            graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
        _limpias.add((u, n))
    return pg


def ruta(u, n):
    return os.path.join(R, "imagenes", u, f"{u}_p{n:02d}.png")


def recortar(u, n, caja):
    pg = pagina(u, n)
    r = pg.rect
    clip = pymupdf.Rect(r.width * caja[0], r.height * caja[1], r.width * caja[2], r.height * caja[3])
    pix = pg.get_pixmap(dpi=DPI, clip=clip)
    return quitar_franja(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB"))


def quitar_franja(im):
    """Quita del borde superior las filas lisas y no blancas (resto del encabezado).

    Una fila es lisa si su color casi no varía a lo ancho. El contenido nunca lo es.
    """
    W, H = im.size
    y = 0
    while y < H * 0.12:
        ext = im.crop((0, y, W, y + 1)).getextrema()
        lisa = all(alto - bajo <= 12 for bajo, alto in ext)
        blanca = all(bajo >= 252 for bajo, _ in ext)
        # el encabezado de la cátedra es un degradado horizontal lila y claro
        r, g, b = im.crop((0, y, W, y + 1)).resize((1, 1)).getpixel((0, 0))
        lila = b > 200 and b - g >= 20 and all(alto - bajo <= 45 for bajo, alto in ext)
        # las diapositivas de Python usan el mismo degradado en gris
        gris = (150 < g < 240 and max(r, g, b) - min(r, g, b) <= 10
                and all(alto - bajo <= 45 for bajo, alto in ext))
        if blanca or not (lisa or lila or gris):
            break
        y += 1
    return im.crop((0, y, W, H)) if y else im


def comparar():
    distintos = []
    for (u, n), caja in RECORTES.items():
        actual = Image.open(ruta(u, n)).convert("RGB")
        nuevo = recortar(u, n, caja)
        if actual.size != nuevo.size or ImageChops.difference(actual, nuevo).getbbox():
            distintos.append(f"{u}:{n}")
    print(f"{len(RECORTES)} recortes; distintos del PNG actual: {len(distintos)} {distintos}")


def generar(claves):
    n_gen = 0
    for (u, n), caja in RECORTES.items():
        if claves and f"{u}:{n}" not in claves:
            continue
        recortar(u, n, caja).save(ruta(u, n))
        n_gen += 1
    print("regenerados:", n_gen)


def bordes():
    """Informa los recortes con trazos que tocan un borde: señal de figura cortada.

    Compara cada borde del recorte con una franja ampliada de la diapositiva.
    Solo avisa si el trazo continúa fuera del recuadro.
    """
    avisos = []
    for (u, n), c in RECORTES.items():
        pg = pagina(u, n)
        W, H = pg.rect.width, pg.rect.height
        z = 1000 / W
        im = Image.open(io.BytesIO(pg.get_pixmap(matrix=pymupdf.Matrix(z, z)).tobytes("png"))).convert("L")
        iw, ih = im.size
        x0, y0, x1, y1 = int(c[0] * iw), int(c[1] * ih), int(c[2] * iw), int(c[3] * ih)
        lados = {}
        if c[0] > 0.005:
            lados["izq"] = [(im.getpixel((x0 + 1, y)), im.getpixel((x0 - 2, y))) for y in range(y0 + 8, y1 - 2)]
        if c[2] < 0.995:
            lados["der"] = [(im.getpixel((x1 - 2, y)), im.getpixel((x1 + 1, y))) for y in range(y0 + 8, y1 - 2)]
        if c[3] < 0.995:
            lados["abajo"] = [(im.getpixel((x, y1 - 2)), im.getpixel((x, y1 + 1))) for x in range(x0 + 2, x1 - 2)]
        for nombre, pares in lados.items():
            # trazo: salto de tono a lo largo del borde, presente dentro y fuera
            cruces = sum(1 for i in range(1, len(pares))
                         if abs(pares[i][0] - pares[i - 1][0]) > 60 and abs(pares[i][1] - pares[i - 1][1]) > 60)
            if cruces:
                avisos.append(f"{u}:{n} {nombre} ({cruces})")
    print(f"{len(RECORTES)} recortes revisados; avisos de borde: {len(avisos)}")
    for a in avisos:
        print("  ", a)


def revisar(carpeta, claves=None, por_hoja=8, ancho=760):
    items = [(k, v) for k, v in RECORTES.items() if not claves or f"{k[0]}:{k[1]}" in claves]
    for h in range(0, len(items), por_hoja):
        celdas = []
        for (u, n), c in items[h:h + por_hoja]:
            pg = pagina(u, n)
            z = ancho / pg.rect.width
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z))
            im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            W, H = im.size
            # lo que queda fuera del recuadro se ve atenuado
            tenue = Image.blend(im, Image.new("RGB", im.size, (90, 90, 90)), 0.35)
            caja = (int(W * c[0]), int(H * c[1]), int(W * c[2]), int(H * c[3]))
            tenue.paste(im.crop(caja), caja[:2])
            d = ImageDraw.Draw(tenue)
            d.rectangle([caja[0], caja[1], caja[2] - 1, caja[3] - 1], outline=(255, 0, 0), width=3)
            d.rectangle([0, 0, 96, 24], fill=(255, 230, 0))
            d.text((6, 6), f"{u} p{n}", fill=(0, 0, 0))
            celdas.append(tenue)
        W = max(c.width for c in celdas)
        H = max(c.height for c in celdas)
        g = Image.new("RGB", (2 * W + 8, ((len(celdas) + 1) // 2) * (H + 8)), (0, 0, 200))
        for i, c in enumerate(celdas):
            g.paste(c, ((i % 2) * (W + 8), (i // 2) * (H + 8)))
        g.save(os.path.join(carpeta, f"rev_{h // por_hoja + 1:02d}.png"))
    print("hojas:", (len(items) + por_hoja - 1) // por_hoja)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    if cmd == "bordes":
        bordes()
    elif cmd == "comparar":
        comparar()
    elif cmd == "generar":
        generar(set(args))
    elif cmd == "revisar":
        revisar(args[0], set(args[1:]) or None)
