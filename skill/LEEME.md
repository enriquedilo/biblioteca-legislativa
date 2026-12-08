# Skill de consulta

`biblioteca-legislativa/SKILL.md` contiene las reglas de consulta de este
acervo —Sinaloa, Nayarit, Federal e IEEN—, listas para usarse en cualquier
asistente que soporte skills (Claude, ChatGPT/Codex u otro).

## Para usar la biblioteca

Basta con dos cosas:

1. Un asistente que pueda leer GitHub (el repositorio es público).
2. Esta skill: descarga `biblioteca-legislativa/SKILL.md` y guárdala como skill
   en tu asistente. El nombre y la descripción salen del propio archivo.

Conectar el repositorio sin la skill no basta: la skill explica cómo resolver
las rutas (`rutas.json`), cómo citar página, y las trampas del acervo (IEEN no
es Nayarit, entradas que no son artículos, ordenamientos sin texto).

La skill **no** necesita actualizarse cuando se reforma una ley: lee la versión
vigente directamente del repositorio. Solo cambia cuando cambia la estructura
del acervo.

## Qué esperar

Localiza disposiciones, investiga qué ordenamientos regulan una materia y
compara entre acervos, siempre con cita de acervo, artículo y página.

No incluye los PDF y Word originales: quedaron fuera del repositorio para
mantenerlo ligero. Cada `metadata.json` conserva el SHA-256 y la URL de origen,
así que cualquiera puede descargar el archivo oficial y verificarlo. Seis
reglamentos federales antiguos y cuatro documentos del IEEN no tienen texto
(escaneos o conversiones que no superaron el control de conservación); la skill
lo dice en vez de responder por ellos.

El acervo refleja la compilación oficial a la fecha de descarga que registra
cada `metadata.json`, no el estado del día.

## Mantenimiento de la skill (fuente única)

- La **única** que se edita es `fuente/SKILL.md` (lleva marcadores `{{...}}`).
- `./skill/build.sh` genera:
  - `biblioteca-legislativa/SKILL.md`, la copia pública (se versiona);
  - `dist/biblioteca-legislativa-claude.zip`, con rutas de la Mac, para subirla
    en claude.ai → Ajustes → Skills (reemplaza la anterior);
  - la copia de Codex, instalada en `~/.codex/skills/biblioteca-legislativa-local/`.
- Las rutas locales salen de la ubicación del repo y de `skill/local.env`
  (`FED_WORK=<carpeta de trabajo federal>`), que Git ignora.
- `build.sh` avisa si las cifras de la skill ya no coinciden con `rutas.json`.
