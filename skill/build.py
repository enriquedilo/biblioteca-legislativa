#!/usr/bin/env python3
"""Genera las copias de la skill de consulta desde la fuente única.

Fuente: skill/fuente/SKILL.md (con marcadores {{...}}).
Salidas:
  publica  -> skill/biblioteca-legislativa/SKILL.md      (se versiona; sin rutas locales)
  claude   -> skill/dist/claude/biblioteca-legislativa/  + .zip para subir en claude.ai
  codex    -> ~/.codex/skills/biblioteca-legislativa-local/SKILL.md (se instala directo)

Las rutas de la Mac no se versionan: salen de la ubicación del propio repo y
de skill/local.env (ignorado por Git), con FED_WORK=<carpeta de trabajo federal>.
"""
import json, os, re, sys, zipfile
from pathlib import Path

SK = Path(__file__).resolve().parent
ROOT = SK.parent
FUENTE = (SK / 'fuente/SKILL.md').read_text(encoding='utf-8')
GEN = 'Generada con skill/build.sh desde skill/fuente/SKILL.md. No se edita a mano: los cambios se hacen en la fuente y se vuelve a generar.'

DESC_BASE = ('Consulta las bibliotecas legislativas {quien}(Sinaloa, Nayarit, Federal y la normatividad del IEEN de Nayarit), '
             '{donde}: localiza leyes, reglamentos, lineamientos, artículos, transitorios, aranceles, fórmulas e historial '
             'de reformas por artículo, y responde qué ordenamientos regulan una materia, con entidad, fuente, vigencia y fecha.')

PUBLICA = {
    'NOMBRE': 'biblioteca-legislativa',
    'DESCRIPCION': DESC_BASE.format(quien='', donde='desde el repositorio público de GitHub o desde un clon local'),
    'AVISO': 'COPIA PUBLICADA. ' + GEN + ' Esta versión no contiene rutas de ningún equipo.',
    'RAIZ': 'la carpeta `Biblioteca_Legislativa` del equipo del usuario (su ruta absoluta varía según el equipo y la carpeta que se haya autorizado).',
    'CARPETA_COMPARTIDA': ('La carpeta compartida puede aparecer montada con otra ruta. Búscala por `Sinaloa/INDICE.md`, `Nayarit/INDICE.md`, '
                           '`Federal/INDICE.md` o `IEEN/INDICE.md` dentro de la carpeta que el usuario haya autorizado. No busques en tareas '
                           'ajenas. Este skill no concede permisos ni transporta los documentos.'),
    'ORIGINALES': ('Los originales PDF y Word **no están en Git** (ni en GitHub). Cada `metadata.json` guarda la URL oficial y el SHA-256 de '
                   'cada original, así que cualquier cotejo se puede hacer descargando de la fuente y comprobando el hash. Hay además un '
                   'respaldo histórico de originales como *Release* del repositorio (`originales-2026-12-06`). Si una respuesta exige '
                   'el original y no puedes obtenerlo, dilo; no respondas sin él.'),
    'HERRAMIENTAS': 'Las herramientas de mantenimiento están en `bin/`. En el equipo local puede haber además `pruebas/PRUEBA_01`: no es la biblioteca.',
}

def local(nombre, quien):
    env = {}
    f = SK / 'local.env'
    if f.exists():
        for l in f.read_text().splitlines():
            if '=' in l and not l.strip().startswith('#'):
                k, v = l.split('=', 1); env[k.strip()] = v.strip().strip('"')
    raiz = os.environ.get('BIBLIOTECA_RAIZ', str(ROOT))
    fed = env.get('FED_WORK')
    tramo = raiz.split('/Codex/', 1)[1] if '/Codex/' in raiz else None
    d = dict(PUBLICA)
    d.update({
        'NOMBRE': nombre,
        'DESCRIPCION': DESC_BASE.format(quien=quien, donde='en su Mac o desde el repositorio de GitHub cuando la Mac no esté disponible'),
        'AVISO': GEN + ' Copia local con rutas de la Mac.',
        'RAIZ': '`%s`' % raiz,
        'CARPETA_COMPARTIDA': ('En Cowork la carpeta compartida puede aparecer montada con otra ruta. Busca `Sinaloa/INDICE.md`, `Nayarit/INDICE.md`, '
                               '`Federal/INDICE.md` o `IEEN/INDICE.md` dentro de la carpeta que el usuario haya autorizado'
                               + ('; si compartió `Codex`, utiliza el tramo `%s`' % tramo if tramo else '')
                               + '. No busques en tareas ajenas. Este skill no concede permisos ni transporta los documentos.'),
        'ORIGINALES': ('Los originales PDF y Word de **Sinaloa y Nayarit** están en esa misma carpeta, dentro de cada versión. **Federales**: '
                       'las versiones convertidas desde diciembre de 2026 también tienen su original en la carpeta de la versión, en esta '
                       'biblioteca; las anteriores lo tienen en la carpeta de trabajo de la conversión federal'
                       + (', `%s/Federal/ordenamientos/<id>/versiones/<hash>/original.pdf`' % fed if fed else '')
                       + '. Toma siempre el `<hash>` del `actual.json` de esta biblioteca (no el `actual/` de la carpeta de trabajo, que puede '
                       'apuntar a una versión anterior) y busca primero aquí. Si necesitas un original y la carpeta no está autorizada, dilo y '
                       'pídela; no respondas sin él. Los originales del **IEEN** también quedan fuera de Git, pero su PDF es público: '
                       '`metadata.json` guarda la URL del Instituto y el SHA-256, así que un cotejo se puede hacer descargando de la fuente. '
                       'Respaldo general: `~/Documents/Respaldo_Biblioteca_Originales/` y el Release `originales-2026-12-06` del repositorio.'),
        'HERRAMIENTAS': 'Las herramientas de mantenimiento están en `bin/`. En la Mac hay además `pruebas/PRUEBA_01`: no es la biblioteca.',
    })
    if not fed:
        print('aviso: skill/local.env sin FED_WORK; la copia local no nombra la carpeta de trabajo federal', file=sys.stderr)
    return d

def render(v):
    out = FUENTE
    for k, val in v.items():
        out = out.replace('{{%s}}' % k, val)
    rest = re.findall(r'\{\{[A-Z_]+\}\}', out)
    assert not rest, 'marcadores sin reemplazar: %s' % rest
    return out

def verificar_conteos(texto):
    """Avisa si las cifras de la skill ya no coinciden con rutas.json."""
    ok = True
    for ent, patron in [('Sinaloa', r'`Sinaloa/` — (\d+)'), ('Nayarit', r'`Nayarit/` — (\d+)'),
                        ('Federal', r'\*\*(\d+) ordenamientos de los \d+ catalogados\*\*\. Constitución'),
                        ('IEEN', r'\*\*(\d+) ordenamientos promovidos')]:
        m = re.search(patron, texto)
        rutas = json.loads((ROOT / ent / 'indices/rutas.json').read_text(encoding='utf-8'))
        n = len(rutas if isinstance(rutas, list) else rutas.get('ordenamientos', rutas))
        if not m or int(m[1]) != n:
            ok = False
            print('AVISO: la skill dice %s para %s y rutas.json tiene %d: actualiza skill/fuente/SKILL.md'
                  % (m[1] if m else '¿?', ent, n), file=sys.stderr)
    return ok

def escribir(path, texto):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(texto, encoding='utf-8')
    print('escrito', path)

def main(destinos):
    pub = render(PUBLICA)
    verificar_conteos(pub)
    if 'publica' in destinos:
        escribir(SK / 'biblioteca-legislativa/SKILL.md', pub)
    if 'claude' in destinos:
        d = SK / 'dist/claude/biblioteca-legislativa'
        escribir(d / 'SKILL.md', render(local('biblioteca-legislativa', 'del usuario ')))
        z = SK / 'dist/biblioteca-legislativa-claude.zip'
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
            f.write(d / 'SKILL.md', 'biblioteca-legislativa/SKILL.md')
        print('escrito', z)
    if 'codex' in destinos:
        d = Path.home() / '.codex/skills/biblioteca-legislativa-local'
        if d.parent.exists():
            texto = render(local('biblioteca-legislativa-local', 'del usuario '))
            escribir(d / 'SKILL.md', texto)
        else:
            print('Codex no está instalado; se omite', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:] or ['publica', 'claude', 'codex'])
