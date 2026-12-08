# Instrucciones para asistentes de IA

Este repositorio es una biblioteca de legislación mexicana: Federal, Sinaloa,
Nayarit y la normatividad del IEEN (Instituto Estatal Electoral de Nayarit).

## Antes de consultar

Lee completo `skill/biblioteca-legislativa/SKILL.md` y síguelo. Es la skill de
consulta del acervo; si ya la tienes instalada, es la misma.

Lo mínimo, por si no puedes leerla todavía:

- **Fija la entidad** (Federal, Sinaloa, Nayarit o IEEN) y dila en la respuesta.
  Los IDs son propios de cada entidad: el ID 70 de Sinaloa no es el de Nayarit.
  IEEN no es Nayarit.
- **Entra por `<Entidad>/indices/rutas.json`**: trae la ruta ya resuelta del
  texto vigente de cada ordenamiento.
- **`actual/` es un enlace simbólico.** En un clon funciona; por HTTP
  (`raw.githubusercontent.com`) devuelve 404. Ese 404 no significa que la ley
  falte: usa `rutas.json` o el hash de `actual.json`.
- **Cita página**: el comentario `<!-- PAGINA_PDF: n -->` anterior al pasaje.
- Para buscar por tema en todo un acervo, regenera la base:
  `python3 bin/indices.py fts --entidad <Entidad>` (no se versiona).
- Los únicos ordenamientos sin texto son seis federales y cuatro del IEEN
  (lista en `README.md`). Cualquier otro «no lo encuentro» es una ruta mal
  resuelta.

## Consultar no es mantener

Las consultas son de solo lectura: no conviertas, regeneres ni hagas commit o
push por una consulta. El mantenimiento (conversión de reformas, índices,
vigilancia) se hace solo cuando el usuario lo pide, en una rama
`actualizacion/AAAA-MM-DD` con pull request; nunca directo en `main`, nunca
merge ni force push. Herramientas en `bin/`.

## Si cambias la skill

La fuente única es `skill/fuente/SKILL.md`. No edites las copias generadas;
corre `skill/build.sh` (ver `skill/LEEME.md`).
