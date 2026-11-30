# Verifica enlaces y anclas de Resumen_AA1.html y Resumen_AA1.pdf.
# Uso: python fuente/verificar_enlaces.py   (desde la carpeta Resumen)
import html
import os
import re
import sys

import pymupdf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(BASE, 'Resumen_AA1.html')
PDF = os.path.join(BASE, 'Resumen_AA1.pdf')


def norm(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    return re.sub(r'\s+', ' ', s).strip()


def main():
    txt = open(HTML, encoding='utf-8').read()
    errores = []

    # 1. HTML: cada href interno apunta a un id existente
    ids = set(re.findall(r'\sid="([^"]+)"', txt))
    hrefs = re.findall(r'href="#([^"]+)"', txt)
    for h in sorted(set(hrefs)):
        if h not in ids:
            errores.append(f'HTML: href #{h} sin ancla')
    print(f'[1] HTML: {len(hrefs)} enlaces internos, {len(set(hrefs))} destinos distintos, '
          f'{len(ids)} anclas. Destinos sin ancla: {sum(1 for h in set(hrefs) if h not in ids)}')

    # Títulos de cada sección con ancla
    titulos = {}
    for m in re.finditer(r'<section class="(?:unidad|tema|extra)" id="([\w-]+)">\s*<h[12]>(.*?)</h[12]>', txt, re.S):
        titulos[m.group(1)] = norm(m.group(2))

    # 2. Imágenes y epígrafes
    figs = re.findall(r'<figure[^>]*>(.*?)</figure>', txt, re.S)
    sin_origen = [f for f in figs if 'Origen:' not in f]
    faltan_img = [s for s in re.findall(r'<img src="([^"]+)"', txt)
                  if not os.path.exists(os.path.join(BASE, s))]
    print(f'[2] Figuras: {len(figs)}; sin epígrafe de origen: {len(sin_origen)}; '
          f'archivos de imagen inexistentes: {len(faltan_img)}')
    errores += [f'Figura sin origen: {norm(f)[:60]}' for f in sin_origen]
    errores += [f'Imagen inexistente: {s}' for s in faltan_img]

    # 3. PDF: cada enlace interno apunta a la página donde está el título de la sección
    doc = pymupdf.open(PDF)
    textos = [re.sub(r'\s+', ' ', p.get_text()) for p in doc]
    total = ok = 0
    indice_ok = indice_total = 0
    destinos = {}
    for pno, p in enumerate(doc):
        for ln in p.get_links():
            nd = ln.get('nameddest')
            if not nd:
                continue
            total += 1
            dest = ln.get('page', -1)
            destinos.setdefault(nd, set()).add(dest + 1)
            titulo = titulos.get(nd)
            if titulo is None:
                errores.append(f'PDF pág. {pno + 1}: enlace a #{nd} sin título conocido')
                continue
            if dest < 0 or titulo[:40] not in textos[dest]:
                errores.append(f'PDF pág. {pno + 1}: #{nd} lleva a pág. {dest + 1}, '
                               f'que no contiene "{titulo[:40]}"')
                continue
            ok += 1
            # Número de página impreso en las entradas de índice
            texto_link = re.sub(r'\s+', ' ', p.get_textbox(ln['from'])).strip()
            m = re.search(r'(\d+)$', texto_link)
            if m and 'Volver' not in texto_link:
                indice_total += 1
                if int(m.group(1)) == dest + 1:
                    indice_ok += 1
                else:
                    errores.append(f'PDF pág. {pno + 1}: entrada "{texto_link[:40]}" dice '
                                   f'{m.group(1)} pero lleva a {dest + 1}')
    print(f'[3] PDF: {total} enlaces internos; {ok} llegan a la página con el título correcto.')
    print(f'[4] Índices: {indice_total} entradas con número; {indice_ok} coinciden con la página destino.')
    inconsistentes = {k: v for k, v in destinos.items() if len(v) > 1}
    print(f'[5] Anclas con más de una página destino: {len(inconsistentes)}')
    errores += [f'Ancla {k} con destinos {v}' for k, v in inconsistentes.items()]

    # 6. Cada tema termina con "Volver al índice"
    temas = re.findall(r'<section class="tema" id="([\w-]+)">(.*?)</section>', txt, re.S)
    sin_volver = [t for t, c in temas if 'href="#indice">Volver al índice' not in c]
    print(f'[6] Temas: {len(temas)}; sin enlace "Volver al índice": {len(sin_volver)}')
    errores += [f'Tema sin "Volver al índice": {t}' for t in sin_volver]

    # 7. El índice general lista todas las secciones, en orden
    general = re.search(r'<section class="extra" id="indice">(.*?)</section>', txt, re.S).group(1)
    en_indice = re.findall(r'href="#([\w-]+)"', general)
    esperados = [i for i in titulos if i != 'indice']
    print(f'[7] Índice general: {len(en_indice)} entradas; secciones esperadas: {len(esperados)}; '
          f'mismo orden: {en_indice == esperados}')
    if en_indice != esperados:
        errores.append('El índice general no coincide con las secciones del documento')

    # 8. Marcadores: mismo título, nivel, página y altura que cada sección
    toc = doc.get_toc(simple=False)
    if [t[1] for t in toc] != list(titulos.values()):
        errores.append('Los marcadores no coinciden con los títulos de las secciones')
    bien = 0
    for (nivel, titulo, pg, det), id_ in zip(toc, titulos):
        nivel_ok = nivel == (2 if re.match(r'(?:u|tp)\d-t\d+$', id_) else 1)
        y = det['to'].y
        zona = pymupdf.Rect(0, y, doc[pg - 1].rect.width, y + 60)
        texto = re.sub(r'\s+', ' ', doc[pg - 1].get_textbox(zona))
        pagina_ok = pg in destinos.get(id_, {pg})
        if nivel_ok and pagina_ok and titulo[:25] in texto:
            bien += 1
        else:
            errores.append(f'Marcador "{titulo}": nivel {nivel}, pág. {pg}, y={y:.0f}')
    print(f'[8] Marcadores: {len(toc)} ({sum(t[0] == 1 for t in toc)} de nivel 1, '
          f'{sum(t[0] == 2 for t in toc)} de nivel 2); correctos: {bien}')

    print('\nERRORES:' if errores else '\nSin errores.')
    for e in errores:
        print(' -', e)
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())
