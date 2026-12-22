"""Comparación artículo por artículo, versión anterior vs. actual.
Uso: python3 comparar_articulado.py <raiz_worktree> Entidad:ID:version_anterior ...
El índice anterior se lee de origin/main (git show). Ignora encabezados y folios
de página; separa cambio de contenido de desplazamiento (mismas palabras)."""
import json,re,sys,collections,difflib,subprocess
W=sys.argv[1]
# Los encabezados corridos se retiran como texto, no descartando el renglón: el conversor los
# une a veces con el cuerpo, y descartar todo renglón con «Secretaría General» (así era hasta
# 2026-12-15) ocultaba texto normativo.
TIT=r'(?:LEY DE ATENCI[ÓO]N Y PROTECCI[ÓO]N A MIGRANTES Y SUS FAMILIAS DEL ESTADO DE NAYARIT|LEY PARA PREVENIR Y ERRADICAR LA DISCRIMINACI[ÓO]N EN EL ESTADO DE NAYARIT|REGLAMENTO PARA EL GOBIERNO INTERIOR DEL CONGRESO|LEY ORG[ÁA]NICA DEL PODER LEGISLATIVO DEL ESTADO DE NAYARIT)'
HDR=[r'(?:LEY FEDERAL DEL DERECHO DE AUTOR )?CÁMARA DE DIPUTADOS DEL H\. CONGRESO DE LA UNIÓN(?: Última Reforma DOF \d\d-\d\d-\d{4})?(?: Secretaría General)?(?: Secretaría de Servicios Parlamentarios)?',
     r'Poder Legislativo del Estado de Nayarit\s+Secretaría General',TIT,
     r'(?m)^\s*Última [Rr]eforma (?:DOF|publicada).*$',r'(?m)^\s*\d+ de \d+\s*$',r'P[áa]gina \d+ de \d+',
     r'(?m)^\s*\d+\s*$',r'(?m)^.*\.{8,}\s*\d+\s*$']
def words(t):
    t=re.sub(r'<!-- PAGINA_PDF: \d+ -->','',t)
    for h in HDR: t=re.sub(h,'',t)
    t=re.sub(r'[#*>\\]','',t); return t.split()
def arts(idx,lines):
    out={}; occ=collections.Counter()
    for a in idx['articulos']:
        k=(a['tipo'],a['articulo']); occ[k]+=1
        out[(a['tipo'],a['articulo'],occ[k])]=(a,words('\n'.join(lines[a['linea_inicio']-1:a['linea_fin']])))
    return out
for spec in sys.argv[2:]:
    ent,i,vold=spec.split(':')
    old_idx=json.loads(subprocess.check_output(['git','-C',W,'show',f'origin/main:{ent}/indices/articulos/{i}.json']))
    A=arts(old_idx,open(f'{W}/{ent}/ordenamientos/{i}/versiones/{vold}/texto.md',encoding='utf-8').read().splitlines())
    N=arts(json.load(open(f'{W}/{ent}/indices/articulos/{i}.json')),open(f'{W}/{ent}/ordenamientos/{i}/actual/texto.md',encoding='utf-8').read().splitlines())
    alta=[k for k in N if k not in A]; baja=[k for k in A if k not in N]
    mod=[k for k in N if k in A and N[k][1]!=A[k][1]]
    real=[k for k in mod if collections.Counter(N[k][1])!=collections.Counter(A[k][1])]
    print(f'== {ent} {i}: altas {len(alta)}, bajas {len(baja)}, con cambio de contenido {len(real)}, solo desplazamiento {len(mod)-len(real)}')
    for k in alta: print('  ALTA',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0].get('pagina_pdf'),'|',' '.join(N[k][1])[:900])
    for k in baja: print('  BAJA',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','|',' '.join(A[k][1])[:160])
    for k in real:
        a,n=A[k][1],N[k][1]; ch=[]
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,n,autojunk=False).get_opcodes():
            if op!='equal': ch.append(f'{op}:[{" ".join(a[i1:i2])[:500]}]->[{" ".join(n[j1:j2])[:900]}]')
        print('  MOD',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0].get('pagina_pdf'),'|',' || '.join(ch)[:3500])
