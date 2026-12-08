# Actualización del 8 de diciembre de 2026

Origen: vigilancia del 8-dic (03:50 UTC, GitHub Actions) y, para Sinaloa, una
corrida desde la Mac el mismo día (16:14 UTC; plan B: el servidor de la Gaceta
no respondió a GitHub). Conversión hecha por la tarea programada de Claude.

Del reporte de Actions ya estaban atendidos en `main` (PR #30): Federal 13, 60
(LIF 2027), 64, 155 y 219. Quedaban Federal 10, 114 y 144 y Sinaloa 7 y 9. La
corrida desde la Mac añadió Sinaloa 42.

Originales descargados de nuevo (caché nueva). Los SHA-256 de PDF y Word
coinciden en los seis con los que publicó la vigilancia.

| Entidad | ID | Ordenamiento | Última reforma | Versión | Artículos nuevos | Derogados | Modificados | Validación |
|---|---:|---|---|---|---|---|---|---|
| Federal | 10 | Código Penal Federal | DOF 13-11-2026 | `d4372bc424f7` | 424 Quáter, 428 Bis, 430 a 434 (+6 transitorios) | — | 11 Bis, 423 (capítulo nuevo), 424 a 427 Quinquies, 428, 429 | conservada; 356 p. |
| Federal | 114 | Ley del Impuesto sobre la Renta | DOF 13-11-2026 (vigor 1-1-2027) | `bee0796d7154` | 78-A a 78-F (+4 transitorios) | 59 a 71 (régimen de integración); párrafos de 36 y 74 | 22, 25, 27, 28, 77, 78, 113-E, 113-F, 113-H, 147, 153, 206, 209, 214 | conservada; 343 p. |
| Federal | 144 | Ley Federal de Derechos | DOF 13-11-2026 (vigor 1-1-2027) | `f2db04cd850a` | 174-M-2 y 174-M-3 (+4 transitorios) | — | ~50 artículos: cuotas actualizadas (8, 25, 29-B, 29-F, 31-B, 194-x, 195-x, 244-x, 289…) y cambios de fondo en 18-A, 86-A, 184, 198, 225, 232-B, 232-C, 239, 288-A | conservada; 566 p. |
| Sinaloa | 7 | Código Penal | P.O. 143, 30-11-2026 (Decreto 564) | `249123320a52` | — (+2 transitorios) | — | 363 (rubro), 364 Bis A | conservada; 189 p.; Word/PDF 465 = 465 |
| Sinaloa | 9 | Constitución Política | P.O. 143, 30-11-2026 (Decreto 562) | `ef5803294dd9` | — (+2 transitorios) | — | 4 Bis B | conservada; 196 p.; Word 183 / PDF 185 marcadores, mismos identificadores (igual que en octubre) |
| Sinaloa | 42 | Ley de Gobierno Municipal | P.O. 143, 30-11-2026 (Decreto 563) y P.O. 106, 4-9-2026 (Decreto 447) | `4ce1387c9dd2` | — (+7 transitorios) | — | 17, 69 (Decreto 447); 67 Bis I y 67 Bis J (Decreto 563) | conservada; 71 p.; Word/PDF 141 = 141 |

Detalle por artículo: `comparacion.txt`, generado con `comparar_articulado.py`
(ignora encabezados y folios de página; separa cambio de contenido de
desplazamiento). Las seis son **reformas reales**; ninguna es solo un PDF
regenerado.

## Qué cambió, en llano

- **Código Penal Federal**: se endurecen los delitos en materia de derechos de
  autor y piratería (penas de 3 a 7 años y de mil a diez mil días multa), se
  sustituye «con fines de lucro» por «a escala comercial», y se añaden la
  difusión no autorizada (424 Quáter), la cantidad resarcitoria (428 Bis) y
  reglas sobre escala comercial, equipaje, mercancías en tránsito y medidas
  tecnológicas (430 a 434). Mismo decreto que reformó la Ley Federal de
  Protección a la Propiedad Industrial (ya incorporada en el PR #30).
- **ISR (paquete 2027)**: se deroga el régimen opcional de grupos de sociedades
  (59 a 71), se crea un capítulo de límites a deducciones y pérdidas para
  grandes contribuyentes (78-A a 78-F), baja de 30 % a 20 % el umbral del art.
  28 para presumir pagos a regímenes fiscales preferentes, sube el tope del
  RESICO de 3.5 a 5 millones (113-E, 113-F, 113-H) y se duplican los
  porcentajes máximos de deducción del art. 209. Disposiciones transitorias de vigencia temporal.
- **Ley Federal de Derechos (paquete 2027)**: actualización de cuotas en buena
  parte de la ley, nuevos derechos por espectro (174-M-2 y 174-M-3), cambios en
  el reparto del derecho migratorio (18-A, 57 %/28 % y 15 % al INM) y en el
  derecho por bienes ferroviarios concesionados (232-B, del año 16 en adelante,
  de 1.25 % a 3 %).
- **Código Penal de Sinaloa**: reforma en materia de maltrato animal: rubro del
  363 y 364 Bis A, que ahora dispone que esos delitos se persiguen de oficio
  (antes, por querella salvo excepciones).
- **Constitución de Sinaloa**: art. 4 Bis B, derecho a la vivienda: de
  «vivienda digna y decorosa» de la familia a «vivienda adecuada en condiciones
  de igualdad y no discriminación» de toda persona.
- **Ley de Gobierno Municipal de Sinaloa**: dos decretos. El 447 (4-sep-2026),
  que el acervo **no tenía**, cambia la referencia al Registro Nacional de
  Obligaciones Alimentarias (17) y fija requisitos para postularse (69: no estar
  inscrito en ese registro ni tener acreditada violencia política de género).
  El 563 (30-nov) da plazo de 30 días hábiles a los informes del órgano interno
  de control y le añade responsabilidad por violar la reserva (67 Bis I y J).

## Validación

- Texto conservado en las seis (control de caracteres página por página); sin
  páginas sin texto; sin OCR.
- `actual/` y `actual.json` coinciden en los seis. El conversor de Sinaloa no
  movió el enlace (PENDIENTES 7.6, sigue latente): se corrigió con symlink
  relativo + `os.replace`.
- Federal: los dos lectores PDF discrepan en cifras en casi todas las páginas
  (control pypdf informativo ya diagnosticado). Cotejo Word/PDF «con
  incidencias», como en versiones anteriores.

## Incidencias

1. **Metadatos de Sinaloa más pobres que la versión anterior.** `bin/biblioteca.py`
   no genera `ultima_reforma` estructurada, `decreto_numero`, `po_publicacion`,
   `reformas` ni `abroga`; las versiones de octubre de 7 y 9 sí los tenían
   (pase de metadatos aparte que no está en `bin/`). Queda registrado en
   `validacion.json` → `incidencias_de_proceso`. `nombre_oficial` se repuso en
   7 y 9 tras comprobar que aparece literal en la página 1; en 42 queda `null`
   porque el valor anterior no es literal (el PDF lo imprime en mayúsculas).
2. **Sinaloa 42: 67 Bis H, I y J** aparecen como «altas» y «bajas» en la
   comparación: el índice anterior los absorbía dentro de 67 Bis y ahora se
   indexan con su rótulo. El cotejo directo está al final de `comparacion.txt`.
3. **Errata conservada en Sinaloa 7**: la nota al pie del 364 Bis A cita el
   «Decreto No. 562», pero el transitorio del Código lo identifica como
   Decreto 564 (el 562 es el de la Constitución). Se conserva lo impreso.
4. **Sinaloa 42 estuvo desactualizada desde septiembre** (Decreto 447, P.O.
   106 del 4-sep-2026), sin que la vigilancia lo marcara antes.

## Índices

`bin/indices.py todo` para Federal y Sinaloa. Solo se versionan los archivos
con cambio real (articulado de los seis IDs, resumen, remisiones y rutas); los
demás solo cambiaban la fecha de generación y se dejaron como estaban.

Originales: fuera de Git; respaldo local en
`~/Documents/Respaldo_Biblioteca_Originales/2026-12-08/`.
