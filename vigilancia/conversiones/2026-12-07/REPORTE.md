# Actualización del 7 de diciembre de 2026

Origen: reporte de vigilancia del 24 de noviembre (03:22 UTC), sección «El
catálogo dejó de enlazar el archivo archivado». Las corridas posteriores (25-nov
y 1-dic) se cancelaron por tiempo y no produjeron reporte. Las URL se leyeron
del catálogo vigente del Congreso el 7 de diciembre: ambos ordenamientos ganaron
el sufijo `-1` y pasaron a publicar Word en `.docx`.

Conversión con el pipeline existente (`bin/nayarit/biblioteca.py`, función
`process`, sobre los originales descargados), índices regenerados con
`bin/indices.py todo --entidad Nayarit`. Comparación artículo por artículo
reproducible con `comparar_articulado.py`; salida completa en `comparacion.txt`.
La comparación separa **cambio de contenido** de **desplazamiento** (mismo
multiconjunto de palabras: encabezado de página o nota que cambió de artículo
por el salto de página).

## Nayarit 4 — Código Penal

**Versión nueva con reforma.** Reforma publicada en el **P.O. del 6 de
noviembre de 2026**, «en materia de abandono de personas adultas mayores». La
última enmienda archivada era del 6 de marzo de 2026.

Cambios normativos (revisados uno por uno; el resto de los «modificados» de
`comparacion.txt` son encabezados de página dentro del rango del artículo):

| Artículo | Qué | Página |
|---|---|---:|
| 306 | Primer párrafo reformado (abandono de familiares, obligación alimentaria; lenguaje incluyente: «persona juzgadora», «personas acreedoras alimentarias») | 170 |
| 306 | Desaparece la nota de editor sobre la Acción de Inconstitucionalidad 110/2021, que se refería al párrafo ahora reformado | 169–170 |
| 373 | Reformado (abandono de niñas, niños, adolescentes, personas adultas mayores y personas enfermas que requieran cuidados) | 222 |
| Transitorio | Único del decreto del 6 de noviembre de 2026 | 280 |

293 páginas, igual que antes. Sin bajas.

**Quince «altas» que no son reformas.** 38 Quinquies a 38 Decies, 297 Quinquies
y Sexties, y 328 Quinquies a 328 Decies ya estaban en el texto archivado, pero
la nota de reforma venía en la misma línea que el rótulo (`(ADICIONADO, P.O. …)
ARTÍCULO 38 Quinquies.-`) y el índice los absorbía en el artículo anterior. El
PDF nuevo separa nota y rótulo, y ahora se indexan como artículos propios. Es
una mejora del índice, no un cambio normativo: el cuerpo pasa de 461 a 475
entradas por eso.

Validación: texto conservado en las 293 páginas, ninguna sin texto, sin OCR.
La discrepancia de cifras entre lectores PDF afecta a 274 páginas, **igual que
en la versión de septiembre**: es propia de este PDF. El cotejo Word/PDF marca
13 identificadores «solo en PDF» que son remisiones dentro de párrafos
(«artículo 313», «artículos 164, 165»), no rótulos.

## Nayarit 36 — Ley de Cultura Física y Deporte

**Versión nueva sin reforma.** La última reforma sigue siendo la del 6 de
noviembre de 2026, ya incorporada el 16 de noviembre.

Qué cambió en la fuente:

- **El Word ya está actualizado.** El 16 de noviembre el Congreso solo había
  actualizado el PDF; el Word `.doc` seguía siendo el anterior. Ahora publica un
  `.docx` coherente con el PDF: el cotejo Word/PDF encuentra los mismos
  identificadores de artículo.
- **Transitorios corregidos editorialmente.** Se corrige la errata «presento
  Decreto» → «presente decreto» y se reordenan las fórmulas de entrada en vigor
  de los decretos al final del documento (páginas 40–41).
- Cuerpo: sin cambios de contenido. Los artículos que `comparacion.txt` marca
  como modificados solo difieren por el encabezado de página que quedó dentro
  o fuera de su rango de líneas.

Validación: texto conservado en las 44 páginas. Los dos lectores PDF discrepan
en cifras en las 44 páginas (la versión del 16 de noviembre no tenía ninguna;
la de septiembre, 44): el Congreso regeneró el PDF con otra herramienta.

## Originales

PDF y Word conservados en `versiones/<hash>/` en la Mac, fuera de Git como
siempre. Las versiones anteriores quedan íntegras.

| ID | PDF SHA-256 | Word SHA-256 |
|---|---|---|
| 4 | `b8374f3c1ee517babf0b1da01c2dd0eb03da3f4ba16f8753833c50a2de0039d9` | `e40ee7201a19264abe4139b9f1a4177dccd6cd6250c06a4e11bd828e5308391d` |
| 36 | `24b190376081e3ed8bd2ed052d3a3e77870614ae7bf21781ac02344c3d7d3fee` | `a9d1414d97160dac83b2fbc8a3ea9ef5b949a220c90eec887bfa82475a8f70ec` |

## Índices

Se regeneró todo Nayarit. Fuera de los ordenamientos 4 y 36, los cambios en
`indices/articulos/*.json` son solo la marca `generado`.
