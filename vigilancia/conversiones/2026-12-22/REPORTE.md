# Actualización del 22 de diciembre de 2026

Origen: vigilancia del 21-dic (22:45 UTC, GitHub Actions; issue #40) y, para
Sinaloa, una corrida desde la Mac el 22-dic (16:14 UTC; plan B: 12 archivos de
la Gaceta dieron `URLError` desde GitHub). Conversión hecha por la tarea
programada de Claude: el workflow de conversión en Actions (PR #39) aún no está
fusionado, así que GitHub no convirtió.

Originales descargados de nuevo (caché nueva). Los SHA-256 de PDF y Word de los
once ordenamientos coinciden con los que publicó la vigilancia.

| Entidad | ID | Ordenamiento | Última reforma | Versión | Artículos nuevos | Derogados | Modificados | Validación |
|---|---:|---|---|---|---|---|---|---|
| Sinaloa | 7 | Código Penal | P.O. 143, 30-11-2026 (sin cambio) | `91c2bbc69db8` | — | — | — (solo se corrige una nota: ver abajo) | conservada; 189 p.; Word/PDF 465 = 465 |
| Sinaloa | 18 | Ley de Bibliotecas | P.O. 151, 16-12-2026 (Decreto 574) | `c529c40f3d43` | — (+2 transitorios) | — | 1 Bis, 2, 7, 17 | conservada; 10 p.; 19 = 19 |
| Sinaloa | 25 | Ley de Cultura | P.O. 151, 16-12-2026 (Decreto 575) | `1de7c898f4a4` | 6 Bis (+1 transitorio) | — | 1, 6 y rótulo del capítulo previo al 3 | conservada; 22 p.; 65 = 65 |
| Sinaloa | 31 | Ley de Educación | P.O. 151, 16-12-2026 (Decreto 565) y P.O. 109, 14-9-2026 (Decreto 529) | `d9adc6628c19` | 98 Bis (529), 116 Bis (565) (+6 transitorios) | — | 98 (529); 97, 107, 111, 116, 145, 151 (565) | conservada; 120 p.; 203 = 203 |
| Sinaloa | 55 | Ley de los Derechos de Niñas, Niños y Adolescentes | P.O. 151, 16-12-2026 (Decreto 565) | `347e2bad66e4` | — (+4 transitorios) | — | 45 | conservada; 94 p.; 155 = 155 |
| Sinaloa | 101 | Ley Orgánica del Congreso | P.O. 148, 11-12-2026 (Decreto 590) | `4b47a12e01ef` | — (+3 transitorios) | 161 | 146 | conservada; 91 p.; 276 = 276 |
| Nayarit | 16 | Ley de Atención y Protección a Migrantes y sus Familias | P.O. 27-11-2026 | `edf0bc5a9305` | — (+3 transitorios) | — | 6 | conservada; 36 p. |
| Nayarit | 96 | Ley para Prevenir y Erradicar la Discriminación | P.O. 13-11-2026 | `4bad64cd1cc3` | — (+2 transitorios) | — | 18 | conservada; 39 p. |
| Nayarit | 134 | Reglamento para el Gobierno Interior del Congreso | P.O. 27-11-2026 | `b5ef21a2642e` | — (+1 transitorio) | — | 56 (nueva fracción VI) | conservada; 140 p. |
| Nayarit | 137 | Ley Orgánica del Poder Legislativo | P.O. 27-11-2026 | `f6de74e1a744` | — (+5 transitorios) | — | 72 | conservada; 53 p. |
| Federal | 169 | Ley Federal del Derecho de Autor | DOF 18-12-2026 | `ceeb0975737e` | 114 Nonies, 232 Septies (+transitorios) | — | 114 Octies | conservada; 89 p. |

Detalle por artículo: `comparacion.txt`, generado con `comparar_articulado.py`.
**Diez reformas reales y una corrección editorial** (Sinaloa 7).

## Qué cambió, en llano

- **Sinaloa, Código Penal**: sin cambio normativo. El Congreso corrigió la nota
  al pie del 364 Bis A, que citaba «Decreto No. 562» y ahora dice «564» (la
  errata señalada en el reporte del 8 de diciembre).
- **Sinaloa, Ley de Bibliotecas**: crea las **bibliotecas humanas** (personas
  voluntarias que comparten oralmente sus experiencias), pide priorizar
  materiales en lenguas indígenas y obliga a los patronatos que manejen fondos a
  rendir informes anuales a la Secretaría por medio del ISIC. Lineamientos en no
  más de 90 días.
- **Sinaloa, Ley de Cultura**: pasa del «acceso a la cultura» a los **derechos
  culturales**, con catálogo en el artículo 6 (identidad cultural, lengua,
  propiedad intelectual, etc.) y acciones que Estado y municipios podrán
  emprender (6 Bis).
- **Sinaloa, Ley de Educación**: dos decretos. El 529 (14-sep-2026), que el
  acervo no tenía, limita el **uso de celulares en horario de clases** en
  educación básica y media superior (98 y 98 Bis), con 120 días naturales para
  emitir protocolos. El 565 (16-dic-2026) incorpora la **gestión menstrual**:
  productos gratuitos en escuelas según suficiencia presupuestal y justificación
  de inasistencias por salud menstrual.
- **Sinaloa, Ley de los Derechos de Niñas, Niños y Adolescentes**: el mismo
  Decreto 565 añade la educación menstrual al artículo 45.
- **Sinaloa, Ley Orgánica del Congreso**: las iniciativas de ley o decreto que
  el Pleno no resuelva en la legislatura en que se presentaron **se tendrán por
  desechadas**, aun con dictamen aprobado en comisión; se exceptúan las de
  pensiones y pueden volver a presentarse (146). Antes no caducaban. Se deroga
  el 161, que dejaba los dictámenes pendientes a la legislatura siguiente. Por
  transitorio, las pendientes de esta y anteriores legislaturas concluyen al
  terminar la LXV. Vigor: día siguiente a su aprobación por el Pleno.
- **Nayarit, Ley de Migrantes**: nueva atribución (art. 6, fr. IV) de fomentar
  inclusión social, infraestructura en comunidades de origen, vivienda y
  créditos productivos, según capacidad presupuestal.
- **Nayarit, Ley contra la Discriminación**: nueva fracción VII del 18:
  programas de atención adecuada y oportuna para niñas, niños, adolescentes,
  mujeres y grupos en situación de discriminación y vulnerabilidad.
- **Nayarit, Ley Orgánica del Poder Legislativo y Reglamento del Congreso**:
  crean la **Comisión para la Atención, Prevención y Erradicación en materia de
  Feminicidio** (72, fr. VI de la Ley; 56, fr. VI del Reglamento). Cuando se
  instale, queda abrogado el acuerdo de la comisión especial de 2024.
- **Federal, Ley Federal del Derecho de Autor**: responsabilidad secundaria de
  los **proveedores de servicios de Internet**: deben tener y publicar una
  política para dar de baja a infractores reincidentes (114 Octies), responden
  por infracciones de usuarios en ciertos supuestos (114 Nonies) y enfrentan
  multas de hasta 40 mil UMA (232 Septies). **Aún no está en vigor**: entra a
  los 180 días naturales de su publicación.

## Validación

- Texto conservado en los once (control de caracteres página por página); sin
  OCR; erratas conservadas. `actual/` y `actual.json` coinciden en los once.
- Sinaloa 55 marca la página 94 como «sin texto»: solo trae el adorno final
  («-OoOoOoOo-»), que sí está en el Markdown. No falta contenido.
- Nayarit y Federal: cotejo Word/PDF «con incidencias» y discrepancia de cifras
  entre los dos lectores PDF en casi todas las páginas, como en el resto del
  acervo (control informativo ya diagnosticado).
- Pruebas de `bin/`: `pruebas_vigilancia`, `pruebas_catalogo_ieen` y
  `pruebas_sinaloa_metadatos` (con las extracciones de las 151 leyes) pasan.
- Cifras del README actualizadas. Se descartaron los índices cuyo único cambio
  era la fecha de generación.

## Incidencias

1. **Dos metadatos de Sinaloa completados a mano** con evidencia de la página 1,
   registrados en `validacion.json` → `incidencias_de_proceso`: `decreto_numero`
   407 en el ID 55 (el PDF imprime «DECRETO NO. 407» y el extractor solo
   reconoce «DECRETO NÚMERO») y `ultima_reforma.numero` 151 en el ID 25 (el PDF
   imprime «No. 151del»). `bin/sinaloa_metadatos.py` no se modificó.
2. **El comparador ocultaba texto.** Hasta el 15 de diciembre,
   `comparar_articulado.py` descartaba todo renglón que contuviera «Secretaría
   General», también dentro de artículos (p. ej. «Secretaría General de
   Gobierno»). La copia de esta carpeta retira solo el encabezado. Las
   comparaciones anteriores pudieron omitir algún cambio en esos renglones; los
   textos del acervo no están afectados. No se repitieron.
3. **Sinaloa 101: 92 Bis H, I y J** salen como «altas» y «bajas»: el índice
   anterior los rotulaba «92 Bis» y ahora llevan su letra. No es reforma.
4. **Errata conservada en Sinaloa 18**, art. 7: el PDF numera XXI, XXIII y
   XXIII (falta la XXII y se repite la XXIII).
5. **Nayarit 137, `abroga`**: el conversor capturó la abrogación condicionada
   del acuerdo de la comisión especial (5.º transitorio) sin nombre. Se deja,
   con su evidencia literal: no afecta a ninguna ley.
6. En Nayarit, el último transitorio arrastra en la comparación restos del
   índice de contenido impreso al final del PDF; no son cambios.

Originales: fuera de Git; respaldo local en
`~/Documents/Respaldo_Biblioteca_Originales/2026-12-22/`.
