"""Comparación artículo por artículo para SUSTITUCIONES: ley abrogada (ID anterior) vs. ley nueva (ID nuevo).
Adaptado de 2026-12-08/comparar_articulado.py. Uso:
  python3 comparar_articulado.py <raiz_worktree> Entidad:ID_abrogado:ID_nuevo ...
El índice del ID abrogado se lee de origin/main (git show). Ignora encabezados y folios
de página. Al ser leyes distintas, el número de artículo no implica correspondencia de
materia: la similitud se informa solo como orientación (proporción de palabras comunes)."""
import json,re,sys,collections,difflib,subprocess
W=sys.argv[1]
HDR=[r'CÁMARA DE DIPUTADOS DEL H\. CONGRESO DE LA UNIÓN',r'Secretaría General',r'Secretaría de Servicios Parlamentarios',
     r'Poder Legislativo del Estado de Nayarit',r'^\s*LEY DEL? SISTEMA ESTATAL DE SEGURIDAD PÚBLICA',r'^\s*REGLAMENTO DE LA LEY FEDERAL DE ARMAS DE FUEGO Y EXPLOSIVOS\s*(Nuevo Reglamento DOF.*)?$',
     r'Última [Rr]eforma (DOF|publicada)',r'^\s*\d+ de \d+\s*$',r'^\s*P[áa]gina \d+',r'^\s*\d+\s*$']
def words(t):
    t='\n'.join(l for l in t.splitlines() if not any(re.search(h,l) for h in HDR))
    t=re.sub(r'<!-- PAGINA_PDF: \d+ -->','',t); t=re.sub(r'[#*>\\]','',t); return t.split()
def arts(idx,lines):
    out={}; occ=collections.Counter()
    for a in idx['articulos']:
        k=(a['tipo'],a['articulo']); occ[k]+=1
        out[(a['tipo'],a['articulo'],occ[k])]=(a,words('\n'.join(lines[a['linea_inicio']-1:a['linea_fin']])))
    return out
for spec in sys.argv[2:]:
    ent,old,new=spec.split(':')
    oi=json.loads(subprocess.check_output(['git','-C',W,'show',f'origin/main:{ent}/indices/articulos/{old}.json']))
    A=arts(oi,open(f'{W}/{ent}/ordenamientos/{old}/versiones/{oi["version"]}/texto.md',encoding='utf-8').read().splitlines())
    ni=json.load(open(f'{W}/{ent}/indices/articulos/{new}.json'))
    N=arts(ni,open(f'{W}/{ent}/ordenamientos/{new}/versiones/{ni["version"]}/texto.md',encoding='utf-8').read().splitlines())
    cA=collections.Counter(k[0] for k in A); cN=collections.Counter(k[0] for k in N)
    print(f'== {ent} {old} (abrogado) -> {new} (nuevo): anterior {dict(cA)}; nuevo {dict(cN)}; palabras {sum(len(v[1]) for v in A.values())} -> {sum(len(v[1]) for v in N.values())}')
    iguales=[];casi=[];distintos=[]
    for k in N:
        if k[0]!='cuerpo':continue
        if k not in A: distintos.append((k[1],None));continue
        r=difflib.SequenceMatcher(None,A[k][1],N[k][1],autojunk=False).ratio()
        (iguales if r==1 else casi if r>=0.8 else distintos).append((k[1],round(r,2)))
    print(f'  mismo número y texto idéntico: {len(iguales)}; similar (>=0.8): {len(casi)}; distinto o nuevo: {len(distintos)}')
    if iguales: print('  idénticos:',', '.join(x for x,_ in iguales))
    if casi: print('  similares:',', '.join(f'{x} ({r})' for x,r in casi))
    sin=[k[1] for k in A if k[0]=='cuerpo' and k not in N]
    print('  números del anterior sin equivalente en el nuevo:',', '.join(sin) if sin else '—')
