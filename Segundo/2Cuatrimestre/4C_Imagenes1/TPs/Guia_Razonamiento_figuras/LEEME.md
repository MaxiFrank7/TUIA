# Figuras de comparación de la guía de razonamiento del TP2

Estas figuras **no salen de los scripts del TP** ni están en el informe.
Se generaron con réplicas que copian las funciones de `problema1.py` y `problema2.py`
y cambian un parámetro por vez. Los scripts están en `scripts/`.
No se ejecutó `problema1.py` ni `problema2.py` para generarlas.

| Archivo | Figura en la guía | Qué muestra | Script |
|---|---|---|---|
| `Figura_02_barrido_blur.png` | 2 | Kernel Gaussiano de 5 a 21, con Canny 15/45, dilatación 35 y apertura 41 fijos | `scripts/comparar_extra.py blur` |
| `Figura_04_barrido_canny.png` | 4 | Umbrales de Canny 8/24 a 50/150 (alto = 3 × bajo), con blur 15 fijo | `scripts/comparar_canny.py` |
| `Figura_05_barrido_dilatacion.png` | 5 | Dilatación y erosión de 9 a 45, con blur 15 y Canny 15/45 fijos | `scripts/comparar_extra.py dil` |
| `Figura_13_barrido_umbral_img01_img12.png` | 13 | Caracteres agrupados según T en img01 e img12 | `scripts/comparar_extra.py barrido` |
| `Figura_18_alternativas_img03.png` | 18 | Alternativas para separar la D del marco en img03 (paso 1, 4-conectividad, erosiones) | `scripts/comparar_extra.py img03` |
| `Extra_cascada_filtros_img05.png` | no está en la guía de razonamiento | Candidatos que sobreviven a cada filtro en img05 (188 → 32 → 9 → 6) | `scripts/comparar_extra.py cascada` |

`scripts/medir_cercania.py` no genera figuras. Imprime las medidas y los barridos de las tres tolerancias
del filtro por cercanía (`DIF_ALTO`, `DIF_Y`, `DIF_X`) que aparecen en la sección 5 del Problema 2.

## Notas

- Las figuras 1, 3, 6 a 12 y 14 a 17 de la guía son capturas de `capturas/` del TP y ya están en el informe.
- Con 15/45 la réplica reproduce las cifras del informe: 135953 px de borde y 3716 trozos.
- En la figura 18, la réplica de la erosión da 9, 7 y 6 de 12 para 2×1, 1×2 y 2×2.
  El `Problema2_explicacion.md` da 8 y 6 para 1×2 y 2×2, y dice que 2×1 rompió img01 e img11.
  No coincide del todo: el md no dice cuánto aflojaron los filtros ni si "2×1" son 2 filas o 2 columnas.
- Al correr un script, la figura se guarda junto al script, en `scripts/`.
- Para regenerar las figuras, editá la ruta `TP` al inicio de cada script si cambia la carpeta del TP.
  Hace falta un Python con OpenCV, NumPy y matplotlib (el `venvPDI` de la materia sirve).
