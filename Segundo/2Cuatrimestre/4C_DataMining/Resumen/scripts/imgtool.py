"""Herramientas de imágenes para el resumen.

Uso:
  imgtool.py sheet <pdf> <desde> <hasta> <salida.png>        hoja de contacto de páginas
  imgtool.py crop  <pdf> <pag> <x0> <y0> <x1> <y1> <salida>  recorte (fracciones 0-1 de la página)
  imgtool.py nbsheet <ipynb> <salida.png>                     hoja de contacto de gráficos del notebook
  imgtool.py nbimg <ipynb> <celda> <k> <salida.png>           k-ésimo PNG de la salida de una celda
  imgtool.py zipnb <zip> <ruta_nb_en_zip> <celda> <k> <salida> PNG de un notebook dentro de un zip
Solo lee las fuentes. Solo escribe en la ruta de salida.
"""
import sys, json, base64, io, zipfile
import fitz
from PIL import Image, ImageDraw

BASE = r"D:\Github\TUIA\Segundo\2Cuatrimestre\4C_DataMining"


def ruta(p):
    return p if ":" in p else BASE + "\\" + p


def sheet(pdf, a, b, out, cols=5, w=360):
    doc = fitz.open(ruta(pdf))
    ims = []
    for i in range(int(a), min(int(b), len(doc)) + 1):
        pg = doc[i - 1]
        z = w / pg.rect.width
        pix = pg.get_pixmap(matrix=fitz.Matrix(z, z))
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 46, 22], fill=(255, 230, 0))
        d.text((4, 4), f"p{i}", fill=(0, 0, 0))
        ims.append(im)
    _grid(ims, out, int(cols))


def _grid(ims, out, cols):
    h = max(i.height for i in ims)
    w = max(i.width for i in ims)
    rows = (len(ims) + cols - 1) // cols
    g = Image.new("RGB", (cols * w, rows * h), "white")
    for k, im in enumerate(ims):
        g.paste(im, ((k % cols) * w, (k // cols) * h))
    g.save(out)


def crop(pdf, pag, x0, y0, x1, y1, out, dpi=170):
    doc = fitz.open(ruta(pdf))
    pg = doc[int(pag) - 1]
    r = pg.rect
    clip = fitz.Rect(r.width * float(x0), r.height * float(y0), r.width * float(x1), r.height * float(y1))
    pix = pg.get_pixmap(dpi=dpi, clip=clip)
    pix.save(out)
    print(out, pix.width, pix.height)


def _nb_pngs(nb):
    res = []
    for ci, c in enumerate(nb["cells"]):
        k = 0
        for o in c.get("outputs", []):
            d = o.get("data", {})
            if "image/png" in d:
                b = d["image/png"]
                b = "".join(b) if isinstance(b, list) else b
                res.append((ci, k, base64.b64decode(b)))
                k += 1
    return res


def nbsheet(nbp, out, cols=4, w=420):
    cols, w = int(cols), int(w)
    nb = json.load(open(ruta(nbp), encoding="utf-8"))
    ims = []
    for ci, k, raw in _nb_pngs(nb):
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((w, w))
        c = Image.new("RGB", (w, w), "white")
        c.paste(im, (0, 0))
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, 90, 22], fill=(255, 230, 0))
        d.text((4, 4), f"c{ci}#{k}", fill=(0, 0, 0))
        ims.append(c)
    _grid(ims, out, int(cols))
    print(len(ims), "imagenes")


def _save_nb(nb, cel, k, out):
    for ci, kk, raw in _nb_pngs(nb):
        if ci == int(cel) and kk == int(k):
            open(out, "wb").write(raw)
            im = Image.open(out)
            print(out, im.size)
            return
    raise SystemExit("no encontrada")


def nbimg(nbp, cel, k, out):
    _save_nb(json.load(open(ruta(nbp), encoding="utf-8")), cel, k, out)


def zipnb(zp, inner, cel, k, out):
    z = zipfile.ZipFile(ruta(zp))
    _save_nb(json.loads(z.read(inner).decode("utf-8")), cel, k, out)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"sheet": sheet, "crop": crop, "nbsheet": nbsheet, "nbimg": nbimg, "zipnb": zipnb}[cmd](*args)
