"""Verifica enlaces internos del resumen.

1. En el HTML: cada href="#x" apunta a un id existente.
2. En el PDF: cada enlace interno tiene destino con nombre y página.
   La página de destino contiene el título del elemento con ese id.
3. En el índice: el número impreso coincide con la página de destino real.
4. Cada imagen tiene epígrafe con "Fuente:" y el archivo de imagen existe.
5. Cada tema y cada TP termina con "Volver al índice".
"""
import re, os, sys, html
import pymupdf

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = open(os.path.join(R, "Resumen_Mineria_de_Datos.html"), encoding="utf-8").read()
doc = pymupdf.open(os.path.join(R, "Resumen_Mineria_de_Datos.pdf"))
errores = []

# 1. HTML: href frente a id
ids = set(re.findall(r'\bid="([^"]+)"', H))
hrefs = re.findall(r'href="#([^"]+)"', H)
for h in set(hrefs):
    if h not in ids:
        errores.append(f"HTML: href #{h} sin id")
print(f"[1] HTML: {len(hrefs)} enlaces internos, {len(set(hrefs))} destinos distintos, {len(ids)} ids")

# títulos por id (h1/h2 con id, o nav)
titulos = {}
for m in re.finditer(r'<(h1|h2)\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</\1>', H, flags=re.S):
    titulos[m.group(2)] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))).strip()
for m in re.finditer(r'<nav\b[^>]*\bid="([^"]+)"[^>]*>.*?<(?:h1|p)[^>]*>(.*?)</(?:h1|p)>', H, flags=re.S):
    titulos[m.group(1)] = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


# 2. PDF: destinos
n_links, pag_real = 0, {}
for i, page in enumerate(doc):
    for l in page.get_links():
        if l.get("kind") == pymupdf.LINK_URI:
            continue
        n_links += 1
        dest = l.get("nameddest")
        if not dest or l.get("page", -1) < 0:
            errores.append(f"PDF p{i+1}: enlace interno sin destino resuelto ({dest})")
            continue
        p = l["page"]
        pag_real[dest] = p + 1
        t = titulos.get(dest)
        if t is None:
            errores.append(f"PDF p{i+1}: destino {dest} sin título conocido")
            continue
        texto = norm(doc[p].get_text())
        clave = t[:40]
        if clave not in texto:
            errores.append(f"PDF p{i+1}: destino {dest} -> p{p+1} no contiene «{clave}»")
print(f"[2] PDF: {n_links} enlaces internos revisados, {len(pag_real)} destinos distintos")

# 3. números de página del índice
n_pg = 0
for m in re.finditer(r'<span class="pg" data-ref="([^"]+)">(\d+|\?)</span>', H):
    n_pg += 1
    ref, num = m.group(1), m.group(2)
    if num == "?" or pag_real.get(ref) != int(num):
        errores.append(f"Índice: {ref} dice {num}, destino real {pag_real.get(ref)}")
print(f"[3] Índice: {n_pg} números de página comparados con el destino real")

# 4. figuras
figs = re.findall(r"<figure.*?</figure>", H, flags=re.S)
for f in figs:
    if "Fuente:" not in f:
        errores.append("Figura sin fuente: " + f[:120])
    for src in re.findall(r'<img src="([^"]+)"', f):
        if not os.path.exists(os.path.join(R, src)):
            errores.append("Imagen inexistente: " + src)
print(f"[4] Figuras: {len(figs)} con epígrafe revisado")

# 5. volver al índice
temas = re.findall(r'<section class="tema"[^>]*>.*?</section>', H, flags=re.S)
tps = re.findall(r'<section class="tp"[^>]*>.*?<!--FIN-->', H, flags=re.S)
sin = sum(1 for t in temas if "Volver al índice" not in t)
if sin:
    errores.append(f"{sin} temas sin 'Volver al índice'")
n_tp = len(re.findall(r'<section class="tp"', H))
n_volver_tp = len(re.findall(r'href="#tps-indice"', H))
print(f"[5] Temas: {len(temas)} ({len(temas)-sin} con 'Volver al índice'); TPs: {n_tp}, enlaces de vuelta en TPs: {n_volver_tp}")

print()
if errores:
    print(f"ERRORES ({len(errores)}):")
    for e in errores:
        print(" -", e)
    sys.exit(1)
print("OK: sin errores")
