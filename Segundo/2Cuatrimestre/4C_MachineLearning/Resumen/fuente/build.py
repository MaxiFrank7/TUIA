# Arma Resumen_AA1.html a partir de las partes y lo convierte a PDF con Chrome headless.
# Uso: python fuente/build.py   (desde la carpeta Resumen)
import html
import json
import os
import re
import subprocess
import sys

import pymupdf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTE = os.path.join(BASE, 'fuente')
HTML = os.path.join(BASE, 'Resumen_AA1.html')
PDF_TMP = os.path.join(FUENTE, '_tmp.pdf')
PDF = os.path.join(BASE, 'Resumen_AA1.pdf')
PAGINAS = os.path.join(FUENTE, 'paginas.json')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PARTES = ['00_inicio.html', 'u0.html', 'u1.html', 'u2.html', 'u3.html',
          'u4.html', 'u5.html', 'u6.html', '99_fin.html']


def leer_partes():
    txt = ''
    for p in PARTES:
        ruta = os.path.join(FUENTE, p)
        if os.path.exists(ruta):
            txt += open(ruta, encoding='utf-8').read() + '\n'
    # Las secciones de los TP van después de la Unidad 6, antes del resumen de contradicciones
    tps = open(os.path.join(FUENTE, 'tp.html'), encoding='utf-8').read()
    marca = '<section class="extra" id="contradicciones">'
    assert txt.count(marca) == 1
    return txt.replace(marca, tps + '\n' + marca)


def estructura(txt):
    unidades = []
    for m in re.finditer(r'<section class="unidad" id="((?:u|tp)\d)">\s*<h1>(.*?)</h1>', txt, re.S):
        unidades.append({'id': m.group(1), 'titulo': m.group(2), 'temas': []})
    for m in re.finditer(r'<section class="tema" id="(((?:u|tp)\d)-t\d+)">\s*<h2>(.*?)</h2>', txt, re.S):
        for u in unidades:
            if u['id'] == m.group(2):
                u['temas'].append({'id': m.group(1), 'titulo': m.group(3)})
    extras = []
    for m in re.finditer(r'<section class="extra" id="([\w-]+)">\s*<h1>(.*?)</h1>', txt, re.S):
        extras.append({'id': m.group(1), 'titulo': m.group(2)})
    return unidades, extras


def entrada(id_, titulo, pags, clase):
    pg = pags.get(id_, '··')
    return (f'<li class="{clase}"><a href="#{id_}"><span class="t">{titulo}</span>'
            f'<span class="pg">{pg}</span></a></li>')


def armar(txt, pags):
    unidades, extras = estructura(txt)
    idx = ['<ul class="indice">']
    tope = sorted([(txt.find(f'id="{x["id"]}"'), x, 'ix-extra') for x in extras if x['id'] != 'indice'] +
                  [(txt.find(f'id="{x["id"]}"'), x, 'ix-unidad') for x in unidades],
                  key=lambda z: z[0])
    for _, x, clase in tope:
        item = entrada(x['id'], x['titulo'], pags, clase)
        if x.get('temas'):
            hijos = ''.join(entrada(t['id'], t['titulo'], pags, 'ix-tema') for t in x['temas'])
            item = f'<li class="grupo"><ul class="indice">{item}</ul><ul class="indice temas">{hijos}</ul></li>'
        idx.append(item)
    idx.append('</ul>')
    txt = txt.replace('<!--INDICE-->', '\n'.join(idx))
    for u in unidades:
        sub = ['<nav class="subindice"><p class="subt">Temas de esta unidad</p><ul class="indice">']
        for t in u['temas']:
            sub.append(entrada(t['id'], t['titulo'], pags, 'ix-tema'))
        sub.append('</ul></nav>')
        txt = txt.replace(f'<!--SUBINDICE:{u["id"]}-->', '\n'.join(sub))
    # Enlace "Volver al índice" al final de cada tema
    partes = re.split(r'(<section class="tema" id="((?:u|tp)\d)-t\d+">)', txt)
    out = partes[0]
    i = 1
    while i < len(partes):
        cab, uid, cuerpo = partes[i], partes[i + 1], partes[i + 2]
        destino = 'del TP' if uid.startswith('tp') else 'de la unidad'
        cuerpo = cuerpo.replace(
            '<!--VOLVER-->',
            f'<p class="volver"><a href="#indice">Volver al índice</a>'
            f' · <a href="#{uid}">Volver al inicio {destino}</a></p>', 1)
        out += cab + cuerpo
        i += 3
    return out, unidades, extras


def render(html_txt, destino):
    open(HTML, 'w', encoding='utf-8').write(html_txt)
    url = 'file:///' + HTML.replace('\\', '/')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=30000', '--run-all-compositor-stages-before-draw',
                    f'--print-to-pdf={destino}', url],
                   check=True, capture_output=True)


def paginas_de_enlaces(pdf):
    doc = pymupdf.open(pdf)
    pags = {}
    for p in doc:
        for ln in p.get_links():
            nd = ln.get('nameddest')
            if nd and ln.get('page', -1) >= 0:
                pags[nd] = ln['page'] + 1
    doc.close()
    return pags


def limpio(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def altura_titulo(pagina, titulo):
    # Primera línea con letra grande (h1 o h2) que abre el título buscado
    for bloque in pagina.get_text('dict')['blocks']:
        for linea in bloque.get('lines', []):
            texto = limpio(''.join(s['text'] for s in linea['spans']))
            if texto and linea['spans'][0]['size'] >= 12.5 and titulo.startswith(texto):
                return max(linea['bbox'][1] - 8, 0)
    raise ValueError(f'No encuentro el título "{titulo}" en la página {pagina.number + 1}')


def marcadores(doc, unidades, extras, pags):
    txt_orden = leer_partes()
    nivel1 = sorted(extras + unidades, key=lambda x: txt_orden.find(f'id="{x["id"]}"'))
    toc = []
    for x in nivel1:
        for nivel, s in [(1, x)] + [(2, t) for t in x.get('temas', [])]:
            titulo, pg = limpio(s['titulo']), pags[s['id']]
            y = altura_titulo(doc[pg - 1], titulo)
            toc.append([nivel, titulo, pg, {'kind': pymupdf.LINK_GOTO, 'to': pymupdf.Point(0, y)}])
    doc.set_toc(toc)
    doc.set_pagemode('UseOutlines')  # abre el panel de marcadores
    return len(toc)


def numerar(pdf_in, pdf_out, unidades, extras, pags):
    doc = pymupdf.open(pdf_in)
    n = len(doc)
    for i, p in enumerate(doc):
        if i == 0:
            continue
        r = p.rect
        p.insert_textbox(pymupdf.Rect(0, r.height - 28, r.width, r.height - 12),
                         f'Página {i + 1} de {n}', fontsize=8, fontname='helv',
                         color=(0.35, 0.35, 0.35), align=1)
    print('marcadores:', marcadores(doc, unidades, extras, pags))
    doc.save(pdf_out, garbage=3, deflate=True)
    doc.close()


def main():
    txt = leer_partes()
    pags = json.load(open(PAGINAS, encoding='utf-8')) if os.path.exists(PAGINAS) else {}
    for vuelta in range(4):
        html_txt, unidades, extras = armar(txt, pags)
        render(html_txt, PDF_TMP)
        nuevas = paginas_de_enlaces(PDF_TMP)
        ids = [e['id'] for e in extras] + [u['id'] for u in unidades] + \
              [t['id'] for u in unidades for t in u['temas']]
        nuevas = {k: nuevas[k] for k in ids if k in nuevas}
        faltan = [k for k in ids if k not in nuevas]
        estable = nuevas == {k: pags.get(k) for k in nuevas}
        print(f'vuelta {vuelta + 1}: {len(nuevas)} anclas con página, faltan {faltan}, estable={estable}')
        pags = nuevas
        json.dump(pags, open(PAGINAS, 'w', encoding='utf-8'), indent=1)
        if estable and not faltan:
            break
    numerar(PDF_TMP, PDF, unidades, extras, pags)
    os.remove(PDF_TMP)
    print('PDF:', PDF, 'páginas:', len(pymupdf.open(PDF)))


if __name__ == '__main__':
    sys.exit(main())
