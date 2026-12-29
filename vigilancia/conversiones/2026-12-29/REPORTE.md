# Actualización del 29 de diciembre de 2026

Origen: vigilancia del 29-dic (00:26 UTC, GitHub Actions; comentario en el issue
#40) y, para Sinaloa, una corrida desde la Mac el mismo día (16:14 UTC, plan B).
Conversión hecha por la tarea programada de Claude: el workflow de conversión en
Actions (PR #39) sigue sin fusionar, así que GitHub no convirtió.

De los 12 ordenamientos del reporte, 11 ya están convertidos en el PR #41 (sus
SHA-256 de PDF y Word coinciden con los publicados hoy). Aquí va solo el nuevo.

| Entidad | ID | Ordenamiento | Última reforma | Versión | Artículos nuevos | Derogados | Modificados | Validación |
|---|---:|---|---|---|---|---|---|---|
| Nayarit | 43 | Ley de Derechos y Cultura Indígena | P.O. 7-12-2026 | `e3c1195aceec` | — (+2 transitorios) | — | 5 (dos párrafos adicionados) | conservada; 21 p.; Word/PDF 88 = 88 |

## Qué cambió, en llano

Reforma en materia de derechos lingüísticos. El artículo 5 ahora obliga al Estado
a reconocer, proteger y promover las lenguas indígenas; reconoce el derecho a
comunicarse en la propia lengua, oral o por escrito, en lo público y lo privado,
sin discriminación; y pide a las autoridades facilitar servicios, trámites e
información pública en esas lenguas, de forma progresiva y según el presupuesto
disponible. En vigor al día siguiente de su publicación.

## Validación

- SHA-256 de PDF y Word iguales a los de la vigilancia; descarga nueva.
- Texto conservado en las 21 páginas; ninguna sin texto; sin OCR.
- `actual/` = `actual.json`. Los dos lectores PDF coinciden en cifras.
- El cotejo Word/PDF queda «con incidencias», como el resto del acervo: campos
  del índice del Word y encabezados repetidos del PDF.
- El comparador lista además el transitorio ÚNICO (2025) como modificado: es la
  tabla de contenido y el rótulo del decreto nuevo, que caen en ese tramo del
  índice. El ÚNICO no cambió.
- Se descartaron los índices por artículo cuyo único cambio era la fecha.

## Sinaloa (plan B)

151 leyes revisadas desde la Mac. Los 5 archivos que GitHub no pudo leer (33, 40,
50, 62 y 73) se leyeron bien. Sin cambios fuera de los seis del PR #41.

## Pendiente

- El PR #41 choca con `main` en `vigilancia/estado.json` y `reporte.md`, y chocará
  con este en índices de Nayarit (fecha de generación).
- Las cifras del README no se tocaron, para no sumar otro choque con el PR #41.
  Solo con este PR, Nayarit queda en 2,540 transitorios y 5,478 notas de reforma;
  con los dos, los transitorios serían 2,551 y las notas 5,483.
