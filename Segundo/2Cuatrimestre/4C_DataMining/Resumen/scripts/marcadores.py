"""Agrega marcadores (índice del PDF) a partir de los destinos con nombre.

Niveles:
  1 = Índice general, Introducción, unidades U1 a U6, Trabajos prácticos, Anexo
  2 = temas de cada unidad, TP1 a TP3, subsecciones del anexo
  3 = secciones de cada TP
"""
import re, os, html
import pymupdf


def _txt(s):
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _nivel(idd):
    if idd in ("indice", "intro", "anexo", "tps") or re.fullmatch(r"u\d", idd):
        return 1
    if re.fullmatch(r"u\d-t\d+", idd) or re.fullmatch(r"tp\d", idd):
        return 2
    if re.match(r"tp\d-", idd):
        return 3
    return None


def aplicar(pdf_path, html_path):
    H = open(html_path, encoding="utf-8").read()
    doc = pymupdf.open(pdf_path)
    destinos = doc.resolve_names()
    # PyMuPDF devuelve la página base 0; el índice impreso usa base 1
    pag = {k: v["page"] + 1 for k, v in destinos.items() if v.get("page", -1) >= 0}

    entradas = [("indice", "Índice general")]
    for m in re.finditer(r'<h([12])\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\1>', H, flags=re.S):
        idd = m.group(2)
        if _nivel(idd) is not None:
            entradas.append((idd, _txt(m.group(3))))

    toc, faltan = [], []
    for idd, titulo in entradas:
        if idd not in pag:
            faltan.append(idd)
            continue
        toc.append([_nivel(idd), titulo, pag[idd]])
    if faltan:
        raise SystemExit(f"Sin destino para: {faltan}")

    doc.set_toc(toc)
    tmp = pdf_path + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, pdf_path)

    # verificación: cada marcador debe caer en una página que contiene su título
    doc = pymupdf.open(pdf_path)
    malos = []
    for nivel, titulo, p in doc.get_toc():
        texto = _norm(doc[p - 1].get_text())
        if _norm(titulo)[:30] not in texto:
            malos.append((p, titulo))
    print(f"Marcadores: {len(doc.get_toc())}; con título verificado: {len(doc.get_toc()) - len(malos)}")
    for p, t in malos:
        print("  REVISAR: p", p, t)
    doc.close()
