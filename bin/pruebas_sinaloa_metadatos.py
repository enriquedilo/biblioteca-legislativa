#!/usr/bin/env python3
"""Regresión del extractor de metadatos de Sinaloa contra las versiones vigentes.

Necesita los extraccion.txt locales (no se versionan). Uso:
    /usr/bin/python3 bin/pruebas_sinaloa_metadatos.py
Falla si baja la coincidencia de publicación original o última reforma."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sinaloa_metadatos import extraer
ok = {'po_publicacion': [0, 0], 'ultima_reforma': [0, 0]}
raiz = os.path.join(os.environ.get('BIBLIOTECA_RAIZ') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'Sinaloa', 'ordenamientos')
for f in sorted(glob.glob(os.path.join(raiz, '*', 'actual', 'extraccion.txt'))):
    d = os.path.dirname(f); m = json.load(open(os.path.join(d, 'metadata.json'), encoding='utf-8'))
    c, _ = extraer(open(f, encoding='utf-8').read(), m['nombre_catalogo'])
    for k in ok:
        a, b = m.get(k), c[k]
        if not isinstance(a, dict) or not a.get('fecha') or (k == 'ultima_reforma' and not b):
            continue
        n = lambda x: {y: ((x or {}).get(y) or '').lstrip('0').upper() for y in ('numero', 'fecha')}
        ok[k][1] += 1; ok[k][0] += n(a) == n(b)
if not ok['po_publicacion'][1]:
    print('sin extraccion.txt locales; prueba omitida'); sys.exit(0)
for k, (a, t) in ok.items():
    print('%s: %d/%d' % (k, a, t))
assert ok['po_publicacion'][0] >= 0.95 * ok['po_publicacion'][1]
assert ok['ultima_reforma'][0] >= 0.95 * ok['ultima_reforma'][1]
print('OK')
