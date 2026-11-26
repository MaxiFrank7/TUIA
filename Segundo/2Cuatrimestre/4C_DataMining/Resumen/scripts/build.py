"""Ensambla el resumen: fragmentos HTML -> HTML final -> PDF (Chrome headless, dos pasadas).

Uso: python build.py
Escribe solo dentro de la carpeta Resumen.
"""
import re, os, html, hashlib, json, sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import mathtext
from matplotlib.font_manager import FontProperties
import pymupdf

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTE = os.path.join(R, "fuente")
FORM = os.path.join(R, "imagenes", "formulas")
HTML_OUT = os.path.join(R, "Resumen_Mineria_de_Datos.html")
PDF_OUT = os.path.join(R, "Resumen_Mineria_de_Datos.pdf")
ORDEN = ["u0_intro", "u1", "u2", "u3", "u4", "u5", "u6", "tp0", "tp1", "tp2", "tp3", "z_anexo"]

matplotlib.rcParams["mathtext.fontset"] = "cm"


# ---------- fórmulas ----------
def svg_formula(tex, size):
    h = hashlib.md5((tex + str(size)).encode()).hexdigest()[:12]
    path = os.path.join(FORM, f"eq_{h}.svg")
    if not os.path.exists(path):
        mathtext.math_to_image(f"${tex}$", path, prop=FontProperties(size=size), dpi=72, format="svg")
    s = open(path, encoding="utf-8").read(600)
    w = float(re.search(r'width="([\d.]+)pt"', s).group(1))
    hh = float(re.search(r'height="([\d.]+)pt"', s).group(1))
    return f"imagenes/formulas/eq_{h}.svg", w, hh


def formulas(t):
    errores = []

    def bloque(m):
        tex = html.unescape(m.group(1)).strip()
        tex = re.sub(r"\\frac(?=\{)", r"\\dfrac", tex)  # fracciones en tamaño de display
        try:
            src, w, h = svg_formula(tex, 13)
        except Exception as e:
            errores.append((tex, repr(e)))
            return f'<div class="eq err">{m.group(1)}</div>'
        return f'<div class="eq"><img src="{src}" style="width:{w:.1f}pt;height:{h:.1f}pt" alt="fórmula"></div>'

    def linea(m):
        tex = html.unescape(m.group(1)).strip()
        try:
            src, w, h = svg_formula(tex, 11.5)
        except Exception as e:
            errores.append((tex, repr(e)))
            return f'<span class="ieq err">{m.group(1)}</span>'
        return f'<img class="ieq" src="{src}" style="width:{w:.1f}pt;height:{h:.1f}pt" alt="fórmula">'

    t = re.sub(r'<div class="eq">(.*?)</div>', bloque, t, flags=re.S)
    t = re.sub(r'<span class="ieq">(.*?)</span>', linea, t, flags=re.S)
    for tex, e in errores:
        print("ERROR FORMULA:", tex, e, file=sys.stderr)
    return t


# ---------- estructura ----------
def limpiar(s):
    return re.sub(r"<[^>]+>", "", s).strip()


def pg(ref):
    return f'<span class="dots"></span><span class="pg" data-ref="{ref}">000</span>'


def volver(unidad):
    sub = f' · <a class="volver" href="#{unidad}-indice">Volver al subíndice</a>' if unidad else ""
    return f'<p class="volver-p"><a class="volver" href="#indice">↑ Volver al índice</a>{sub}</p>'


def procesar_unidad(t):
    m = re.search(r'<section class="unidad" id="(u\d)"', t)
    if not m:
        return t, None
    uid = m.group(1)
    temas = re.findall(r'<section class="tema" id="([^"]+)">\s*<h2>(.*?)</h2>', t, flags=re.S)
    filas = "".join(f'<li><a href="#{i}">{limpiar(h)}</a>{pg(i)}</li>' for i, h in temas)
    nav = f'<nav class="subindice" id="{uid}-indice"><p class="subtit">Temas de la unidad</p><ul>{filas}</ul></nav>'
    t = re.sub(r"(</h1>)", r"\1" + nav, t, count=1)
    t = re.sub(r'(<section class="tema" id="[^"]+">.*?)(</section>)',
               lambda mm: mm.group(1) + volver(uid) + mm.group(2), t, flags=re.S)
    titulo = re.search(r'data-titulo="([^"]+)"', t).group(1)
    return t, (uid, titulo, temas)


def procesar_tp(t):
    m = re.search(r'<section class="tp" id="(tp\d)" data-titulo="([^"]+)"', t)
    if not m:
        return t, None
    tid, titulo = m.group(1), m.group(2)
    subs = re.findall(r'<section class="tpsec" id="([^"]+)">\s*<h2>(.*?)</h2>', t, flags=re.S)
    filas = "".join(f'<li><a href="#{i}">{limpiar(h)}</a>{pg(i)}</li>' for i, h in subs)
    nav = f'<nav class="subindice mini" id="{tid}-indice"><p class="subtit">Secciones del {tid.upper()}</p><ul>{filas}</ul></nav>'
    t = re.sub(r"(</h1>)", r"\1" + nav, t, count=1)
    t = t.replace("<!--VOLVER-->", volver("tps"))
    return t, (tid, titulo, subs)


def armar():
    partes, unidades, tps = [], [], []
    for nombre in ORDEN:
        p = os.path.join(FUENTE, nombre + ".html")
        if not os.path.exists(p):
            continue
        t = open(p, encoding="utf-8").read()
        t, u = procesar_unidad(t)
        if u:
            unidades.append(u)
        t, tp = procesar_tp(t)
        if tp:
            tps.append(tp)
        partes.append(t)
    cuerpo = "\n".join(partes)

    # subíndice de TPs
    if tps:
        filas = "".join(f'<li><a href="#{i}">{tit}</a>{pg(i)}</li>' for i, tit, _ in tps)
        cuerpo = cuerpo.replace("<!--SUBINDICE_TPS-->",
                                f'<nav class="subindice" id="tps-indice"><p class="subtit">Trabajos prácticos</p><ul>{filas}</ul></nav>')

    # índice general
    filas = []
    if 'id="intro"' in cuerpo:
        filas.append(f'<li class="n1"><a href="#intro">Cómo usar este resumen</a>{pg("intro")}</li>')
    for uid, tit, temas in unidades:
        filas.append(f'<li class="n1"><a href="#{uid}">{tit}</a>{pg(uid)}</li>')
        for i, h in temas:
            filas.append(f'<li class="n2"><a href="#{i}">{limpiar(h)}</a>{pg(i)}</li>')
    if 'id="tps"' in cuerpo:
        filas.append(f'<li class="n1"><a href="#tps">Trabajos prácticos</a>{pg("tps")}</li>')
        for i, tit, _ in tps:
            filas.append(f'<li class="n2"><a href="#{i}">{tit}</a>{pg(i)}</li>')
    if 'id="anexo"' in cuerpo:
        filas.append(f'<li class="n1"><a href="#anexo">Anexo. Fuentes, lecturas parciales y contradicciones</a>{pg("anexo")}</li>')
    indice = f'<nav id="indice" class="indice"><h1>Índice general</h1><ul>{"".join(filas)}</ul></nav>'

    # numeración de figuras
    n = [0]

    def fig(m):
        n[0] += 1
        return f'<figcaption><b>Figura {n[0]}.</b> '
    cuerpo = re.sub(r"<figcaption>", fig, cuerpo)
    cuerpo = formulas(cuerpo)
    # el id pasa al título: así el destino del enlace cae en la página del título
    cuerpo = re.sub(r'<section ([^>]*?)\s*id="([^"]+)"([^>]*)>(\s*)<(h[12])([^>]*)>',
                    r'<section \1\3>\4<\5 id="\2"\6>', cuerpo)

    css = open(os.path.join(R, "scripts", "estilo.css"), encoding="utf-8").read()
    portada = ('<section class="portada"><p class="mat">Tecnicatura Universitaria en Inteligencia Artificial</p>'
               '<h1 class="tit">Minería de Datos</h1><p class="sub">Resumen de estudio: teoría (Unidades 1 a 6) y trabajos prácticos</p>'
               '<p class="nota-portada">Elaborado solo con los apuntes de las carpetas U1 a U6 y TPs.</p></section>')
    return (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Resumen Minería de Datos</title>'
            f'<style>{css}</style></head><body>{portada}{indice}{cuerpo}</body></html>')


# ---------- PDF ----------
def render_pdf(html_path, pdf_path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg_ = b.new_page()
        pg_.goto("file:///" + html_path.replace("\\", "/"))
        pg_.wait_for_load_state("networkidle")
        pg_.pdf(path=pdf_path, format="A4", print_background=True, display_header_footer=True,
                header_template="<span></span>",
                footer_template='<div style="font-size:8pt;width:100%;text-align:center;color:#666">'
                                '<span class="pageNumber"></span> / <span class="totalPages"></span></div>',
                margin={"top": "16mm", "bottom": "18mm", "left": "17mm", "right": "17mm"})
        b.close()


def paginas_de_anclas(pdf_path, html_text):
    """Ubica la página de cada ancla con los destinos con nombre que Chrome escribe en el PDF."""
    doc = pymupdf.open(pdf_path)
    res = {}
    for page in doc:
        for l in page.get_links():
            if l.get("nameddest") and l.get("page", -1) >= 0:
                res.setdefault(l["nameddest"], l["page"] + 1)
    return res


def con_marcadores(t):
    # la primera pasada es idéntica a la final salvo los números de página
    return t


def main():
    t = armar()
    tmp_html = os.path.join(R, "_pasada1.html")  # misma carpeta que el final: rutas de imágenes iguales
    tmp_pdf = os.path.join(R, "scripts", "_pasada1.pdf")
    open(tmp_html, "w", encoding="utf-8").write(con_marcadores(t))
    render_pdf(tmp_html, tmp_pdf)
    mapa = paginas_de_anclas(tmp_pdf, t)
    faltan = sorted(set(re.findall(r'data-ref="([^"]+)"', t)) - set(mapa))
    if faltan:
        print("SIN PAGINA:", faltan, file=sys.stderr)
    t = re.sub(r'<span class="pg" data-ref="([^"]+)">000</span>',
               lambda m: f'<span class="pg" data-ref="{m.group(1)}">{mapa.get(m.group(1), "?")}</span>', t)
    open(HTML_OUT, "w", encoding="utf-8").write(t)
    render_pdf(HTML_OUT, PDF_OUT)
    import marcadores
    marcadores.aplicar(PDF_OUT, HTML_OUT)
    json.dump(mapa, open(os.path.join(R, "scripts", "_anclas.json"), "w"), indent=0)
    os.remove(tmp_html)
    os.remove(tmp_pdf)
    print("OK", PDF_OUT, len(pymupdf.open(PDF_OUT)), "páginas;", len(mapa), "anclas")


if __name__ == "__main__":
    main()
