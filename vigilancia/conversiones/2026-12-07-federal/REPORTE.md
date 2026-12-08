# Conversión federal — 7 de diciembre de 2026

Fuente: reporte de vigilancia del 24-nov-2026 (issue #26). Originales descargados de nuevo el 7-dic; los SHA-256 coinciden con los que detectó la vigilancia.

| ID | Ordenamiento | Última reforma | Versión nueva | Páginas | Artículos nuevos | Artículos con cambio de contenido |
|---:|---|---|---|---:|---:|---:|
| 13 | Ley Aduanera | DOF 23-10-2026 | `7d999963a943` | 222 | 0 (+3 transitorios) | 151, 153, 154, 177, 185 y 144 (2.º) |
| 64 | Ley de Inversión Extranjera | DOF 19-11-2026 | `82da0e4587b2` | 61 | 30 Bis a 30 Sexies (+5 transitorios) | 23, 27, 28, 29, 38; 30 derogado |
| 155 | Ley Federal de Protección a la Propiedad Industrial | DOF 13-11-2026 | `c800895da16f` | 118 | 403 Bis, 406 Bis a 406 Sexies (+6 transitorios) | 5, 402, 404, 406; 405 derogado |
| 219 | Ley General de Turismo | DOF 13-11-2026 | `73904994be6e` | 48 | 0 (+2 transitorios) | 58 (fracciones X Bis y X Ter) |
| 60 | Ley de Ingresos de la Federación 2027 (sustituye a la de 2026) | — | `cdcb742f80f3` | 51 | ley nueva: 40 artículos | — |

Detalle por artículo: `comparacion.txt` (generado con `comparar_articulado.py`, que ignora encabezados y folios de página).

## Validación

- Texto conservado en las cinco (control de caracteres página por página); `actual` y `actual.json` apuntan a la versión nueva.
- Cifras entre los dos lectores PDF discrepan en casi todas las páginas: es el control pypdf informativo ya diagnosticado (fragmenta números); no afecta al Markdown, que sale de Poppler.
- Cotejo Word/PDF «con incidencias», igual que las versiones anteriores.
- Ley Aduanera, art. 185: el texto nuevo incluye también la reforma DOF 27-12-2025, que no estaba en la versión archivada (última reforma 19-11-2025).
- LIF 2027: el ID 60 conserva su identidad; se actualizó el catálogo (sigla, URLs, nombre) y la versión de 2026 queda íntegra en `versiones/8c02ac2aa422…`.

## Índices

`bin/indices.py todo --entidad Federal`. Los otros 442 índices de artículos solo cambian por formato (campo `secciones` y fecha de generación) porque el generador se actualizó después de la última regeneración federal (27-oct); sin cambios de contenido, verificado.

Originales: fuera de Git; respaldo local en `~/Documents/Respaldo_Biblioteca_Originales/2026-12-07-federal/`.
