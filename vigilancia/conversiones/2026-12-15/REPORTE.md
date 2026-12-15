# Actualización del 15 de diciembre de 2026

Origen: vigilancia del 15-dic (12:07 UTC, GitHub Actions; issue #36) y, para
Sinaloa, una corrida desde la Mac el mismo día (16:15 UTC; plan B: 12 archivos
de la Gaceta dieron `URLError` desde GitHub). Conversión hecha por la tarea
programada de Claude.

Esta semana no hubo reformas: hubo **dos sustituciones**. En ambos casos el
sitio oficial publicó un ordenamiento nuevo en la URL del anterior y movió el
anterior a su sección de abrogados. Se siguió el precedente de Nayarit 78 → 140
(noviembre): **ID nuevo para el ordenamiento nuevo** y el anterior se conserva,
marcado abrogado, con sus URLs trasladadas.

Originales descargados de nuevo (caché nueva). Los SHA-256 de PDF y Word
coinciden con los que publicó la vigilancia; los archivos trasladados a
«abrogados» son idénticos por SHA-256 a los archivados.

| Entidad | ID | Ordenamiento | Publicación | Versión | Artículos | Abroga | Validación |
|---|---:|---|---|---|---|---|---|
| Nayarit | **143** (nuevo) | Ley del Sistema Estatal de Seguridad Pública del Estado de Nayarit | P.O. Sección Séptima, 6-11-2026 | `581ea2316c46` | 129 + 11 transitorios | ID 121 (2.º transitorio, p. 103) | conservada; 113 p.; sin páginas sin texto |
| Nayarit | 121 | Ley de Sistema Estatal de Seguridad Pública (2009) | P.O. 23-5-2009 | `97e25875ae6c` (sin cambio) | 158 + 20 transitorios | — | **abrogada**; URLs → `ordenamientos_abrogados/` |
| Federal | **454** (nuevo) | Reglamento de la Ley Federal de Armas de Fuego y Explosivos | DOF 20-11-2026 | `efff1df5a5aa` | 129 + 6 transitorios | ID 376 (6.º transitorio, p. 28) | conservada; 28 p.; sin páginas sin texto |
| Federal | 376 | Reglamento de la Ley Federal de Armas de Fuego y Explosivos (1972) | DOF 6-5-1972 | `5f1a8c2456ae` (sin cambio) | 99 | — | **abrogado**; URLs → `Reg_LFAFE_1972.*`; sigla `Reg_LFAFE_1972` |

Detalle en `comparacion.txt`, generado con `comparar_articulado.py` (adaptado
para sustituciones: compara la ley abrogada contra la nueva). Ningún artículo
coincide en número y texto; son ordenamientos reescritos, no repaginaciones.

## Qué cambió, en llano

- **Nayarit — nueva Ley del Sistema Estatal de Seguridad Pública** (6-nov-2026).
  Sustituye a la de 2009. Diez títulos: coordinación y competencias (Consejo
  Estatal, Secretariado Ejecutivo, consejos municipales, **mesas de paz** y
  reglas de **mando único y mando coordinado**); instituciones policiales y
  complementarias; servicio profesional de carrera, profesionalización,
  Instituto Estatal de Estudios Superiores en Seguridad, certificación y
  control de confianza; información de seguridad pública; **C5**; fondos de
  ayuda federal; instalaciones estratégicas; **seguridad privada**; y régimen
  disciplinario y delitos contra el funcionamiento del sistema. Transitorios:
  vigor al día siguiente de su publicación; los reglamentos de la ley abrogada
  siguen aplicando en lo que no se opongan; 120 días hábiles al Congreso y 120
  naturales al Ejecutivo para armonizar; 90 días hábiles a los municipios; los
  procedimientos iniciados siguen con la ley anterior (y en los sancionadores,
  aplica la norma más favorable).
- **Federal — nuevo Reglamento de la Ley Federal de Armas de Fuego y
  Explosivos** (DOF 20-11-2026). Sustituye al de 1972 (99 → 129 artículos, más
  del doble de texto). Doce capítulos: posesión, portación, fabricación,
  reparación, compraventa, importación y exportación, transporte,
  almacenamiento, control y vigilancia. Añade un catálogo de definiciones
  (p. ej., armas asimiladas de más de 140 joules). Transitorios: vigor al día
  siguiente; **180 días** a las secretarías estatales de seguridad para tramitar
  la licencia oficial colectiva de las policías complementarias o auxiliares;
  **60 días hábiles** para retirar de la vista pública las colecciones de armas
  o pedir permiso de museo; **30 días hábiles** para que los trámites en curso
  cumplan los nuevos requisitos; abroga expresamente el reglamento de 1972.

## Validación

- Texto conservado en las dos versiones nuevas (control de caracteres página
  por página); sin páginas sin texto; sin OCR; erratas conservadas.
- `actual/` y `actual.json` coinciden en 121, 143, 376 y 454.
- Contador de artículos Word/PDF: 129 en ambos; el rótulo adicional del PDF es
  una remisión partida por salto de línea («artículo 123» de la Constitución en
  Nayarit; «artículo 29 de…» en Federal). Registrado en `incidencias_resueltas`.
- Federal: los dos lectores PDF discrepan en cifras en varias páginas (control
  pypdf informativo, ya diagnosticado). Cotejo Word/PDF «con incidencias», como
  en el resto del acervo.
- `abroga` se completó a mano con evidencia literal y página en 143 y 454: el
  conversor federal no la captura y el de Nayarit tomó como segunda abrogación
  el párrafo sobre reglamentos de «la Ley que se abroga» (descartada).
- Índices regenerados para Nayarit y Federal. Se descartaron 588 índices por
  artículo cuyo único cambio era la fecha de generación. `rutas.json` lleva
  `estado_vigencia` y `abrogada_por` en 121 y 376.
- Cifras del README, LEEME, llms.txt e INDICE actualizadas con los índices de
  las cuatro entidades (el README traía cifras de Federal y Sinaloa anteriores
  al PR #33).

## Sinaloa (plan B)

Corrida desde la Mac: 151 ordenamientos revisados, **sin cambios**. Los 12
archivos con `URLError` en Actions se leyeron sin problema. Su `estado.json` y
reporte van en un commit aparte.

## Decisiones para revisar

1. **ID nuevo y no versión nueva.** Igual que en Nayarit 78 → 140. La
   alternativa (versión nueva en 121 y 376) haría que `actual` dejara de
   apuntar al texto abrogado, pero mezclaría dos ordenamientos distintos en
   un mismo historial.
2. **Metadata de las versiones abrogadas editada en sitio** (URLs, estado,
   `abrogada_por`, `procedencia_urls`); texto, originales y SHA-256 intactos.
   Mismo criterio que con el ID 78.
3. **Federal 376 cambia de sigla y slug** a `Reg_LFAFE_1972` /
   `reg_lfafe_1972` (nombre del archivo que ahora le da la Cámara), para que el
   ID 454 conserve `Reg_LFAFE`, que es la URL del reglamento vigente. Los
   valores anteriores quedan en `procedencia_urls`.
4. Si se vuelve a correr `bin/federal/piloto.py catalog()`, el 376 no aparece
   en la tabla de vigentes de la Cámara y saldría del catálogo regenerado.
   El `catalogo.json` lo conserva con `estado_vigencia: abrogada`.

## Pendientes

- `Federal/AVANCE.md` (generado por `bin/federal/lotes.py`) sigue diciendo
  447/453; no se regeneró a mano.
- Fecha de entrada en vigor: las dos normas fijan «al día siguiente de su
  publicación», sin fecha calendario impresa; queda `null`, como en el ID 140.
