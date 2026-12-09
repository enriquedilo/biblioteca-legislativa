"""Comparación artículo por artículo, versión anterior vs. actual.
Uso: python3 comparar_articulado.py <raiz_worktree> Entidad:ID:version_anterior ...
El índice anterior se lee de origin/main (git show). Ignora encabezados y folios
de página; separa cambio de contenido de desplazamiento (mismas palabras)."""
import json,re,sys,collections,difflib,subprocess
W=sys.argv[1]
HDR=[r'CÁMARA DE DIPUTADOS DEL H\. CONGRESO DE LA UNIÓN',r'Secretaría General',r'Secretaría de Servicios Parlamentarios',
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
    ent,i,vold=spec.split(':')
    old_idx=json.loads(subprocess.check_output(['git','-C',W,'show',f'origin/main:{ent}/indices/articulos/{i}.json']))
    A=arts(old_idx,open(f'{W}/{ent}/ordenamientos/{i}/versiones/{vold}/texto.md',encoding='utf-8').read().splitlines())
    N=arts(json.load(open(f'{W}/{ent}/indices/articulos/{i}.json')),open(f'{W}/{ent}/ordenamientos/{i}/actual/texto.md',encoding='utf-8').read().splitlines())
    alta=[k for k in N if k not in A]; baja=[k for k in A if k not in N]
    mod=[k for k in N if k in A and N[k][1]!=A[k][1]]
    real=[k for k in mod if collections.Counter(N[k][1])!=collections.Counter(A[k][1])]
    print(f'== {ent} {i}: altas {len(alta)}, bajas {len(baja)}, con cambio de contenido {len(real)}, solo desplazamiento {len(mod)-len(real)}')
    for k in alta: print('  ALTA',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0].get('pagina_pdf'),'|',' '.join(N[k][1])[:200])
    for k in baja: print('  BAJA',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','|',' '.join(A[k][1])[:160])
    for k in real:
        a,n=A[k][1],N[k][1]; ch=[]
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,n,autojunk=False).get_opcodes():
            if op!='equal': ch.append(f'{op}:[{" ".join(a[i1:i2])[:120]}]->[{" ".join(n[j1:j2])[:200]}]')
        print('  MOD',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0].get('pagina_pdf'),'|',' || '.join(ch)[:700])
