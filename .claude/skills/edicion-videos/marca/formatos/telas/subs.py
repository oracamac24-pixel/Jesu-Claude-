import json,re
W=json.load(open('F/pal.json'));P=json.load(open('F/plan.json'));C=P['cortes']
FIX={'Recordad':'Recordá','Guarda':'Guardá','Top':'Top'}
Q=[]
for a,b,w in W: Q.append([a,FIX.get(w,w)])
for i,q in enumerate(Q):
    if q[1]=='llevarla' and Q[i+1][1].startswith('arruga'): q[1]='llevar la'
for i,q in enumerate(Q):
    if q[1]=='el' and Q[i-1][1]=='pega': q[1]='al'
G=[];cur=[]
def nx(i):return Q[i+1][0] if i+1<len(Q) else P['T']
for i,(a,w) in enumerate(Q):
    c=re.sub(r'[.,]','',w);s=' '.join(x for _,x in cur)
    if cur and (len(s)+1+len(c)>13): G.append([cur[0][0],a,s]);cur=[]
    cur.append((a,c))
    if re.search(r'[.,]$',w) or (len(cur)>=2 and len(c)>3) or len(cur)==3: G.append([cur[0][0],nx(i),' '.join(x for _,x in cur)]);cur=[]
for g in G:
    for c in C:
        if g[0]<c<g[0]+.25: g[0]=c
for a,b in zip(G,G[1:]): a[1]=b[0]
G[0][0]=0;G[-1][1]=P['T'];print([(round(g[0],2),g[2]) for g in G]);open('subs.js','w').write('const SUB='+json.dumps(G,ensure_ascii=False))
