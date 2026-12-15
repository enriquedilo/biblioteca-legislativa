# Biblioteca Legislativa

Acervo consultable de legislación mexicana —**federal**, de **Sinaloa**, de
**Nayarit** y la normatividad del **Instituto Estatal Electoral de Nayarit
(IEEN)**— descargada de los sitios oficiales, convertida a Markdown con
trazabilidad de página, validada e indexada a nivel de artículo.

> **¿Eres un asistente de IA (Claude, ChatGPT, Codex u otro)?** Antes de
> consultar, lee completo [`skill/biblioteca-legislativa/SKILL.md`](skill/biblioteca-legislativa/SKILL.md):
> son las reglas para leer bien este acervo (cómo resolver rutas, citar página,
> no confundir IEEN con Nayarit y qué ordenamientos no tienen texto). Sin ellas
> es fácil concluir que una ley «no está» cuando sí está. Personas: la misma
> skill se puede instalar en su asistente; ver [`skill/LEEME.md`](skill/LEEME.md).

| Acervo | Ordenamientos | Artículos de cuerpo | Transitorios | Secciones | Notas de reforma |
|---|---:|---:|---:|---:|---:|
| Federal | 448 | 58,957 | 18,057 | — | 35,498 |
| Sinaloa | 151 | 18,912 | 3,279 | — | 4,754 |
| Nayarit | 142 | 17,273 | 2,538 | — | 5,477 |
| IEEN | 60 | 2,182 | 88 | 264 | 76 |
| **Total** | **801** | **97,324** | **23,962** | **264** | **45,805** |

Cifras al 15 de diciembre de 2026, tomadas de `<Acervo>/indices/articulado_resumen.json`.

- **Federal**: compilación de leyes federales vigentes de la Cámara de
  Diputados. 448 de los 454 ordenamientos catalogados: la Constitución, 9
  códigos, 302 leyes —ordinarias, generales y orgánicas—, 135 reglamentos y una
  ordenanza. Incluye el ID 376 (Reglamento de la Ley Federal de Armas de Fuego y
  Explosivos de 1972), abrogado y conservado para trabajo histórico; el ID 454
  contiene el reglamento sustituto (DOF 20-11-2026).
- **Sinaloa**: los 151 ordenamientos de la categoría «Leyes Estatales» del
  Congreso del Estado. La categoría «Leyes de Ingreso» no está incluida.
- **Nayarit**: 142 ordenamientos del Congreso del Estado (Códigos,
  Constitución, Leyes, Leyes Orgánicas, Marco Jurídico del Congreso y Marco
  Jurídico Municipal). Incluye los IDs 78 y 121 abrogados para trabajo histórico; los IDs 140 y 143 contienen las leyes sustitutas y sus metadata están relacionadas.
- **IEEN**: 60 de los 64 documentos de normatividad del Instituto: normatividad
  electoral (reglamentos y lineamientos, IDs 9 a 51) e interna (estatuto,
  manuales, procedimientos, protocolos, IDs 101 a 121). Las leyes del Congreso de
  Nayarit que el Instituto también lista se consultan en el acervo de Nayarit.
  Convenciones en [`IEEN/LEEME.md`](IEEN/LEEME.md).

## Lo que no está, y por qué

**Nayarit, 1 ordenamiento.** El ID 133, Reglamento Interior de la Auditoría
Superior, está en el catálogo del Congreso pero el sitio no publica su archivo.

**Federal, 6 ordenamientos.** Son reglamentos antiguos publicados como imagen
escaneada. Su conversión no superó el control de conservación de contenido —o el
PDF no trae capa de texto—, así que **no se promovió ninguna versión**: no
tienen `actual/` ni aparecen en los índices. No se les aplicó OCR. Sus PDF
originales se conservan con su SHA-256 y su URL en
`Federal/reportes/pendientes-finales.json`.

| ID | Ordenamiento |
|---|---|
| 372 | Reglamento de la Ley del Servicio Militar (1942) |
| 413 | Reglamento de la LGS en Materia de Control Sanitario de Actividades, Establecimientos, Productos y Servicios (1988) |
| 414 | Reglamento de la LGS en Materia de Control Sanitario de la Disposición de Órganos, Tejidos y Cadáveres (1985) |
| 416 | Reglamento de la LGS en Materia de Investigación para la Salud (1987) |
| 444 | Reglamento de la Ley Federal de Ganadería (1955) |
| 446 | Reglamento del artículo 5º constitucional (1945) |

**IEEN, 4 documentos.** El 45 (reglas procesales de procedimientos
sancionadores 2025) y el 104 (manual de operación de la Oficialía de Partes) son
escaneos sin texto; el 48 (criterios de validez o nulidad del voto) y el 106
(manual de contabilidad gubernamental) pierden texto normativo en páginas
interiores. Su URL pública está en `IEEN/catalogo/normatividad.json`.

Un ordenamiento ausente es un hueco visible; uno con el texto alterado es una
cita falsa esperando a que alguien la use. Por eso se prefirió dejarlos fuera.

## Cómo está organizado

    <Acervo>/
      INDICE.md                    entrada principal
      catalogo/                    inventario oficial e identidades propias
      ordenamientos/<id>/
        actual.json                declara la versión seleccionada
        actual/ -> versiones/<hash>/
        versiones/<hash>/
          texto.md                 texto de consulta, con <!-- PAGINA_PDF: n -->
          metadata.json            publicación, decreto, reformas, abrogaciones
          validacion.json          controles, incidencias y campos no impresos
      indices/                     capa derivada (ver su README)
      reportes/                    síntesis de validación por lote

La ruta estable de consulta es `<Acervo>/ordenamientos/<id>/actual/texto.md`.
El `<hash>` de cada versión es el SHA-256 del original del que se convirtió: el
versionado es por contenido, no por fecha.

**`actual/` es un enlace simbólico y por HTTP no se resuelve.** En un clon
funciona; pedirlo a `raw.githubusercontent.com` devuelve **404**, y ese 404 no
significa que el ordenamiento falte. Para leer por HTTP, resuelve la ruta real
con `<Acervo>/indices/rutas.json`, que trae por ordenamiento el id, el nombre y
la ruta ya resuelta del texto, la metadata y la validación; o con
`<Acervo>/ordenamientos/<id>/actual.json`, que declara el hash de la versión
vigente. Antes de concluir que una ley no está, compruébala en `rutas.json`:
los únicos sin texto son los seis federales y los cuatro del IEEN de la sección anterior.

Los identificadores son de catálogo, propios de cada acervo, y no son números de
decreto: el ID 70 de Sinaloa, el de Nayarit y el federal son ordenamientos
distintos.

## Búsqueda

Cada acervo tiene su capa de índices en `<Acervo>/indices/`, con el articulado
en JSON, las remisiones nominales internas, las rutas resueltas y una base
SQLite con búsqueda de texto completo insensible a acentos:

```sql
SELECT ley, articulo, pagina, snippet(articulos,6,'>>','<<','…',12)
FROM articulos WHERE articulos MATCH '(arancel OR honorarios) AND (perito OR pericial)';
```

El articulado reconoce las numeraciones que usan las compilaciones oficiales:
`12 Bis`, `3 Bis-A`, series compuestas `5 Bis 1`, ordinales latinos hasta
Novodecies, numeración con coma de millar (`1,000`) y ordinales en letra en
leyes antiguas. En cualquier discrepancia entre un índice y el `texto.md`, manda
el texto.

## Qué NO está en este repositorio

Los **originales PDF y Word** y las **bases de búsqueda SQLite** están excluidos
deliberadamente (ver `.gitignore`):

- Los originales son el respaldo de cotejo: cientos de MB de binarios que Git
  versionaría completos en cada actualización. Se conservan fuera del
  repositorio. `metadata.json` guarda su SHA-256 y su URL de origen, así que
  cualquier copia puede verificarse contra lo declarado aquí.
- Las bases `biblioteca.db` se regeneran en segundos:

      python3 bin/indices.py todo --entidad Federal
      python3 bin/indices.py todo --entidad Sinaloa
      python3 bin/indices.py todo --entidad Nayarit
      python3 bin/indices.py todo --entidad IEEN

## Regla de acervo

Cada acervo es independiente, con su propio índice y su propia base. Una
consulta a uno no toca los otros. Para derecho comparado —incluida la
contrastación de una ley estatal con la ley general o federal que la rige— se
corre la misma pregunta en cada índice por separado y los resultados se
presentan rotulados por orden de gobierno: **las tablas no se fusionan**.

## Vigencia

Los textos provienen de la compilación consolidada que publica cada Congreso y
se toman como fuente de trabajo. Lo que el acervo fija es **qué versión de esa
compilación se está leyendo**: `actual.json` identifica la versión seleccionada
y `metadata.json` la fecha en que se descargó. No refleja reformas posteriores a
esa fecha ni sustituye al decreto publicado cuando alguien necesite el
documento originario.

Las notas de reforma al pie de los artículos son anotaciones impresas por el
compilador: sirven para saber cuándo se intervino un artículo, pero no son una
tabla oficial y pueden faltar en artículos efectivamente reformados. Una
declaratoria de invalidez de la SCJN no es una reforma.

Tres ordenamientos federales exigen advertencia expresa al citarlos:

- **Ley General del Sistema de Medios de Impugnación en Materia Electoral**
  (ID 223): **no está abrogada**. La SCJN invalidó el decreto de 2023 que la
  abrogaba y el texto recuperó vigencia (`vigencia_recuperada`).
- **Código Federal de Procedimientos Civiles** (ID 5): abrogado por el decreto
  que expide el Código Nacional de Procedimientos Civiles y Familiares, con
  vigencia a más tardar al 1 de abril de 2027 (`abrogacion_programada`).
- **Ley de Ingresos** (ID 60) y **LIGIE** (ID 78): `vigencia_anual`. Hay que
  comprobar el ejercicio antes de citarlas.

## Vigilancia de reformas

`bin/vigilancia.py` revisa cada lunes los tres catálogos oficiales —los dos
Congresos y la Cámara de Diputados— y compara contra el SHA-256 archivado de
cada ordenamiento (el IEEN todavía no se vigila); el flujo de GitHub Actions
(`.github/workflows/vigilancia.yml`) abre un issue cuando detecta cambios y
deja constancia de la corrida en `vigilancia/ultima_corrida.json`.

La revisión es barata por diseño: primero pregunta por cabeceras
(`Last-Modified`, `ETag`, tamaño) y solo descarga cuando algo se movió. Si el
servidor no da cabeceras útiles, o el archivo pesa más de 12 MB, compara los
primeros 256 KB en lugar de bajarlo entero y lo reporta como **posible**
modificación. Con `forzar_descarga` baja todo y coteja el SHA-256 completo.

Del catálogo no se compara el HTML sino la lista de documentos enlazados: una
fecha o un banner en la portada no son un alta ni una baja de ordenamiento.

## Fuentes

- Federal: [Leyes Federales Vigentes, Cámara de Diputados](https://www.diputados.gob.mx/LeyesBiblio/index.htm)
- Sinaloa: [Leyes Estatales del Congreso](https://www.congresosinaloa.gob.mx/leyes-estatales/) · [Gaceta](https://gaceta.congresosinaloa.gob.mx/#/leyes)
- Nayarit: [Legislación Estatal del Congreso](https://congresonayarit.gob.mx/legislacion-estatal/)
- IEEN: [Normatividad del Instituto Estatal Electoral de Nayarit](https://ieenayarit.org/)
