"""Agrega marcadores al PDF: portada, índice general y todos los títulos h1 y h2.

Niveles:
  1 = Portada, Índice general, Introducción, U1 a U6, Trabajos prácticos, Anexo
  2 = temas de cada unidad, TP1 a TP3, subtítulos de Introducción y Anexo
  3 = secciones de cada TP

Cada marcador salta a la altura del título, no solo a la página.
"""
import re, os, html
import pymupdf

TAM_MIN_TITULO = 12.5  # h2 = 14 pt, h1 = 20 pt; el índice y el texto usan 11 pt o menos


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _titulos(H):
    """Lista (nivel, título) de los h1 y h2 del HTML, en orden."""
    res = []
    for m in re.finditer(r"<h([12])\b([^>]*)>(.*?)</h\1>", H, flags=re.S):
        etiqueta, atributos = int(m.group(1)), m.group(2)
        if 'class="tit"' in atributos:  # título de la portada
            continue
        texto = _norm(html.unescape(re.sub(r"<[^>]+>", "", m.group(3))))
        idd = re.search(r'\bid="([^"]+)"', atributos)
        idd = idd.group(1) if idd else ""
        if re.fullmatch(r"tp\d", idd):
            nivel = 2
        elif re.match(r"tp\d-", idd):
            nivel = 3
        else:
            nivel = etiqueta
        res.append((nivel, texto, idd))
    return res


def _lineas_grandes(doc):
    """(página base 0, y superior, texto) de cada línea con tamaño de título."""
    res = []
    for n, pagina in enumerate(doc):
        if n == 0:
            continue
        for b in pagina.get_text("dict")["blocks"]:
            for linea in b.get("lines", []):
                if max(s["size"] for s in linea["spans"]) >= TAM_MIN_TITULO:
                    res.append((n, linea["bbox"][1], _norm("".join(s["text"] for s in linea["spans"]))))
    return res


def aplicar(pdf_path, html_path):
    H = open(html_path, encoding="utf-8").read()
    doc = pymupdf.open(pdf_path)
    destinos = doc.resolve_names()
    lineas = _lineas_grandes(doc)

    toc = [[1, "Portada", 1]]
    cursor, faltan, distintos = 0, [], []
    for nivel, titulo, idd in _titulos(H):
        for i in range(cursor, len(lineas)):
            n, y, texto = lineas[i]
            # un título largo ocupa varias líneas: la primera es su prefijo
            if titulo.startswith(texto) and len(texto) >= min(12, len(titulo)):
                toc.append([nivel, titulo, n + 1,
                            {"kind": pymupdf.LINK_GOTO, "to": pymupdf.Point(0, max(y - 8, 0))}])
                cursor = i + 1
                # control independiente contra el destino que escribió Chrome
                if idd in destinos and destinos[idd]["page"] != n:
                    distintos.append((titulo, n + 1, destinos[idd]["page"] + 1))
                break
        else:
            faltan.append(titulo)
    if faltan:
        raise SystemExit(f"Títulos no ubicados en el PDF: {faltan}")
    if distintos:
        raise SystemExit(f"Páginas distintas a las de los enlaces: {distintos}")

    doc.set_toc(toc)
    tmp = pdf_path + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, pdf_path)

    # verificación sobre el archivo guardado
    doc = pymupdf.open(pdf_path)
    guardado = doc.get_toc()
    malos = [(p, t) for _, t, p in guardado[1:] if _norm(t)[:30] not in _norm(doc[p - 1].get_text())]
    print(f"Marcadores: {len(guardado)} (esperados {len(_titulos(H)) + 1}); "
          f"con título verificado: {len(guardado) - 1 - len(malos)} de {len(guardado) - 1}")
    for p, t in malos:
        print("  REVISAR: p", p, t)
    doc.close()
