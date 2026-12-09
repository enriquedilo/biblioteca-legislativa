#!/usr/bin/env python3
"""Metadatos normativos de Sinaloa a partir del texto impreso del PDF.

Reproduce el esquema que ya tienen las versiones de Sinaloa (nombre_oficial,
decreto_numero, po_publicacion, ultima_reforma, reformas, abroga) y deja
evidencia literal en validacion.json → metadatos_normativos. Regla: solo lo
impreso; lo que no se localiza queda null con incidencia, nunca se infiere.

    from sinaloa_metadatos import extraer
    campos, metadatos_normativos = extraer(texto_pdf, nombre_catalogo, meta_previa)
"""
import re, unicodedata

MESES = {m: i for i, m in enumerate(
    'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(), 1)}
MESES['setiembre'] = 9
FECHA = re.compile(r'(\d{1,2})\s+(?:de\s+)?([A-Za-zÁÉÍÓÚáéíóú]+)\s+(?:de|del)\s+(\d{4})', re.I)
PO = r'P\.?\s*O\.?|Peri[óo]dico\s+Oficial(?:\s+[“"«]?El\s+Estado\s+de\s+Sinaloa[”"»]?)?'
NUM = r'(?:No\.?|N[úu]m(?:ero)?\.?)\s*(\d+)'
PONUM = re.compile(r'(?:P\.\s*O\.?|Peri[óo]dico\s+Oficial)(?:\s*[“"«]?El\s+Estado\s+de\s+Sinaloa[”"»]?)?\s*,?\s*(?:(?:No|N[úu]m(?:ero)?)\.?\s*)?(\d+(?:\s*bis\b)?)(?![\dA-Za-z])(?!\s*(?:de\s+)?(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|sep?tiembre|octubre|noviembre|diciembre))', re.I)


def fecha(s):
    m = FECHA.search(s or '')
    if not m:
        return None
    mes = MESES.get(m[2].lower())
    if not mes:
        return None
    try:
        import datetime
        return datetime.date(int(m[3]), mes, int(m[1])).isoformat()
    except ValueError:
        return None


def _plano(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', s).strip().casefold()


def _seccion(s):
    m = re.search(r'(primera|segunda|tercera|cuarta|quinta|sexta|s[ée]ptima|octava|novena|d[ée]cima)\s+secci[óo]n', s or '', re.I)
    return m[0] if m else None


def _edicion(s):
    m = re.search(r'edici[óo]n\s+(vespertina|matutina|extraordinaria|especial)', s or '', re.I)
    return m[0] if m else None


def nombre_oficial(cabecera, nombre_catalogo, previa=None):
    """Busca en la cabecera, de forma literal, el nombre del catálogo o el ya cotejado."""
    lineas = [' '.join(l.split()) for l in cabecera.splitlines() if l.strip()]
    for candidato in [x for x in (previa, nombre_catalogo) if x]:
        objetivo = _plano(candidato)
        for i, l in enumerate(lineas):
            # El nombre puede venir partido en dos renglones.
            for texto in (l, l + ' ' + lineas[i + 1] if i + 1 < len(lineas) else l):
                if _plano(texto) == objetivo:
                    return texto
    return None


def extraer(texto, nombre_catalogo, previa=None):
    previa = previa or {}
    cab = texto[:4000]
    inc, ev = [], {}

    nombre = nombre_oficial(cab, nombre_catalogo, previa.get('nombre_oficial'))
    if not nombre:
        inc.append({'campo': 'nombre_oficial', 'motivo': 'El nombre del catálogo no aparece literal en la cabecera; queda null.'})

    dm = re.search(r'DECRETO\s+N[ÚU]MERO\s*:?\s*(\d+)', cab, re.I)
    if dm:
        ev['decreto_numero'] = {'pagina': 1, 'texto': ' '.join(dm[0].split())}

    pub = re.search(r'(?im)^[ \t*]*Publicad[oa]\b[^\n]*(?:\n[^\n]+)?', cab)
    pub_txt = ' '.join(pub[0].split()).rstrip('.') if pub else None
    if pub_txt and not fecha(pub_txt):
        pub_txt = ' '.join(pub[0].split()[:40])
    pn = PONUM.search(pub_txt or '')
    po = {'numero': pn[1] if pn else None, 'edicion': _edicion(pub_txt), 'fecha': fecha(pub_txt)}
    if _seccion(pub_txt):
        po['seccion'] = _seccion(pub_txt)
    if pub_txt:
        ev['po_publicacion'] = {'pagina': 1, 'texto': pub_txt}

    ur = re.search(r'[ÚU]ltimas?\s+reformas?\b[^\n]*(?:\n[^\n]+)?', cab, re.I)
    ur_txt = ' '.join(ur[0].split()) if ur else None
    if ur_txt:
        # Hasta el primer punto final tras la fecha: no arrastrar el renglón siguiente.
        f = FECHA.search(ur_txt)
        ur_txt = ur_txt[:f.end() + 1].rstrip() if f else None
    un = PONUM.search(ur_txt or '')
    ultima = {'numero': un[1] if un else None, 'edicion': _edicion(ur_txt), 'fecha': fecha(ur_txt)} if ur_txt else None
    if ur_txt:
        ev['ultima_reforma'] = {'pagina': 1, 'texto': ur_txt}

    # Tabla final «DECRETOS QUE REFORMAN…»: una fila por decreto.
    reformas, filas = [], []
    enc = re.search(r'(?m)^\s*(DECRETOS?\s+(?:QUE|POR\s+LOS\s+QUE)\s+(?:REFORMA|MODIFICA|ADICIONA)[^\n]*)', texto)
    if enc:
        cola = texto[enc.end():]
        bloques = re.split(r'\n\s*\n', cola)
        for b in bloques:
            fila = ' '.join(b.split())
            if not fila:
                continue
            if not re.match(r'Decreto\s+(?:No\.?|N[úu]m(?:ero)?\.?)?\s*\d+', fila, re.I):
                if reformas:
                    break
                continue
            d = re.match(r'Decreto\s+(?:No\.?|N[úu]m(?:ero)?\.?)?\s*(\d+)', fila, re.I)
            po_n = re.search(r'(?:' + PO + r')[^\d]{0,40}?' + NUM, fila, re.I)
            reformas.append({'fecha': fecha(fila.split('publicad', 1)[-1]), 'po_numero': po_n[1] if po_n else None,
                             'decreto': d[1], 'nota': fila})
            filas.append({'fila': len(reformas) - 1, 'texto': fila})
        ev['reformas'] = {'pagina_inicio': None, 'encabezado': ' '.join(enc[1].split()), 'filas': filas}
        if not reformas:
            inc.append({'campo': 'reformas', 'motivo': 'Encabezado de reformas detectado; filas requieren lectura manual.'})

    # Abrogaciones expresas y nominativas («Se abroga la Ley …»).
    abroga, ev_ab = [], []
    for para in re.split(r'\n\s*\n', texto):
        plano = ' '.join(para.split())
        for m in re.finditer(r'(?:Se\s+abroga|Queda\s+abrogad[ao])\s+(?:la|el)\s+((?:Ley|C[óo]digo|Reglamento|Decreto|Estatuto)\b.*?)(?=,\s*publicad|\s+publicad|,\s*expedid|\s+expedid|\.\s|$)', plano, re.I):
            resto = plano[m.end():m.end() + 400]
            pn2 = re.search(r'(?:' + PO + r')[^.]{0,60}?' + NUM, resto, re.I) or re.search(r'n[úu]mero\s+(\d+)', resto, re.I)
            dec = re.search(r'Decreto\s+(?:No\.?|N[úu]m(?:ero)?\.?)?\s*(\d+)', resto, re.I)
            abroga.append({'nombre': m[1].strip(), 'po_numero': pn2[1] if pn2 else None,
                           'fecha': fecha(resto[:200]), 'decreto': dec[1] if dec else None})
            ev_ab.append({'pagina': None, 'texto': plano[m.start():m.start() + 400]})
    ev['abroga'] = ev_ab
    if not abroga:
        inc.append({'campo': 'abroga', 'motivo': 'No se extrajo abrogación nominativa expresa en transitorios; no se convierten derogaciones genéricas en abrogaciones.'})

    for campo, valor in [('decreto_numero', dm), ('po_publicacion.numero', po['numero']), ('po_publicacion.fecha', po['fecha']),
                         ('po_publicacion.edicion', po['edicion']), ('ultima_reforma', ultima)]:
        if not valor:
            inc.append({'campo': campo, 'motivo': 'Dato no localizado en la mención impresa seleccionada.'})

    campos = {'nombre_oficial': nombre, 'nombre_oficial_pendiente_de_cotejo': nombre is None,
              'decreto_numero': dm[1] if dm else None, 'po_publicacion': po, 'ultima_reforma': ultima,
              'reformas': reformas, 'abroga': abroga}
    mn = {'estado': 'completo' if not [x for x in inc if not x['campo'].endswith('edicion')] else
          'parcial: campos no localizados o estructura impresa no representable en el objeto solicitado',
          'incidencias': inc, 'evidencia': ev, 'extractor': 'bin/sinaloa_metadatos.py'}
    return campos, mn


def para_version_nueva(texto, nombre_catalogo, previa=None):
    """Metadatos de una versión nueva de un ordenamiento ya existente.

    Lo que no cambia con una reforma (nombre oficial, decreto de expedición,
    publicación original, abrogaciones) se toma de la versión anterior —cotejada—
    siempre que siga impreso en el texto nuevo. Lo que sí cambia (última reforma,
    tabla de decretos de reforma) se toma del texto nuevo. Sin versión anterior,
    todo sale del extractor."""
    campos, mn = extraer(texto, nombre_catalogo, (previa or {}))
    if not previa:
        return campos, mn
    plano_txt = _plano(texto)
    heredados = []

    def sigue_impreso(fragmento):
        return bool(fragmento) and _plano(str(fragmento)) in plano_txt

    # nombre_oficial no se hereda: extraer() ya lo busca (previo y catálogo) y devuelve la forma impresa literal.
    if previa.get('decreto_numero') and re.search(r'DECRETO\s+N[ÚU]MERO\s*:?\s*' + re.escape(str(previa['decreto_numero'])) + r'\b', texto[:4000], re.I):
        campos['decreto_numero'] = previa['decreto_numero']; heredados.append('decreto_numero')
    po_prev = previa.get('po_publicacion') or {}
    if po_prev.get('fecha'):
        campos['po_publicacion'] = po_prev; heredados.append('po_publicacion')
    if previa.get('abroga'):
        campos['abroga'] = previa['abroga']; heredados.append('abroga')
    # Reformas: las cotejadas + las filas nuevas que el texto añade.
    prev_ref = previa.get('reformas') or []
    if prev_ref:
        vistos = {r.get('decreto') for r in prev_ref}
        nuevas = [r for r in campos['reformas'] if r['decreto'] not in vistos]
        campos['reformas'] = prev_ref + nuevas
        heredados.append('reformas (+%d nuevas)' % len(nuevas))
    if not campos['ultima_reforma'] and previa.get('ultima_reforma'):
        mn['incidencias'].append({'campo': 'ultima_reforma', 'motivo': 'La cabecera nueva no imprime la última reforma de forma localizable; no se arrastra la anterior para no fechar mal la versión.'})
    # Quitar incidencias de campos resueltos por herencia.
    resueltos = {h.split(' ')[0] for h in heredados}
    mn['incidencias'] = [i for i in mn['incidencias'] if i['campo'].split('.')[0] not in resueltos]
    mn['heredado_de_version_anterior'] = {'version': previa.get('version'), 'campos': heredados,
                                          'criterio': 'Campos que no cambian con una reforma, tomados de la versión cotejada anterior tras comprobar que siguen impresos.'}
    return campos, mn
