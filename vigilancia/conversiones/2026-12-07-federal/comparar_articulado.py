import json,re,sys,collections,difflib
W,S=sys.argv[1],sys.argv[2]
def words(t):
    # Fuera encabezados y folios de página (cambian en cada reforma: «N de M», fecha de última reforma)
    t='\n'.join(l for l in t.splitlines() if 'CÁMARA DE DIPUTADOS DEL H. CONGRESO DE LA UNIÓN' not in l and not re.fullmatch(r'\s*\d+ de \d+\s*',l))
    t=re.sub(r'<!-- PAGINA_PDF: \d+ -->','',t); t=re.sub(r'[#*>]','',t); return t.split()
def arts(idx, texto):
    L=open(texto,encoding='utf-8').read().splitlines(); out={}; occ=collections.Counter()
    for a in idx['articulos']:
        k=(a['tipo'],a['articulo']); occ[k]+=1
        out[(a['tipo'],a['articulo'],occ[k])]=(a,words('\n'.join(L[a['linea_inicio']-1:a['linea_fin']])))
    return out
for i,vold in [(int(x.split(":")[0]),x.split(":")[1]) for x in sys.argv[3:]]:
    A=arts(json.load(open(f'{S}/fart{i}_antes.json')),f'{W}/Federal/ordenamientos/{i}/versiones/{vold}/texto.md')
    N=arts(json.load(open(f'{W}/Federal/indices/articulos/{i}.json')),f'{W}/Federal/ordenamientos/{i}/actual/texto.md')
    alta=[k for k in N if k not in A]; baja=[k for k in A if k not in N]
    mod=[k for k in N if k in A and N[k][1]!=A[k][1]]
    real=[k for k in mod if collections.Counter(N[k][1])!=collections.Counter(A[k][1])]
    print(f'== Federal {i}: altas {len(alta)}, bajas {len(baja)}, con cambio de contenido {len(real)}, solo desplazamiento {len(mod)-len(real)}')
    for k in alta: print('  ALTA',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0]['pagina_pdf'],'|',' '.join(N[k][1])[:160])
    for k in baja: print('  BAJA',k)
    for k in real:
        a,n=A[k][1],N[k][1]; ch=[]
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,n,autojunk=False).get_opcodes():
            if op!='equal': ch.append(f'{op}:[{" ".join(a[i1:i2])[:90]}]->[{" ".join(n[j1:j2])[:140]}]')
        print('  MOD',k[0],k[1],f'#{k[2]}' if k[2]>1 else '','p.',N[k][0]['pagina_pdf'],'|',' || '.join(ch)[:420])
