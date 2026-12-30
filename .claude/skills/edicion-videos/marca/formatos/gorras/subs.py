import json,re
W=json.load(open('F/pal.json'));P=json.load(open('F/plan.json'));C=P['cortes']
FIX={'gorruzar.':['gorra','usar'],'comprendas':['con','prendas'],'envíáselo':['enviáselo'],'Recordad':['Recordá'],'des':['dé']}
Q=[]
for a,b,w in W:
    f=FIX.get(w,[w]);n=len(f)
    for i,x in enumerate(f): Q.append([a+(b-a)*i/n,x])
G=[];cur=[];ini=0
CL=[c for c in C]
def nx(i):return Q[i+1][0] if i+1<len(Q) else P['T']
for i,(a,w) in enumerate(Q):
    s=' '.join(x for _,x in cur)
    if cur and len(s)+1+len(re.sub(r'[.,]','',w))>13: G.append([cur[0][0],a,s]);cur=[]
    cur.append((a,re.sub(r'[.,]','',w)))
    if re.search(r'[.,]$',w) or w=='usar' and 72<a<73 or (len(cur)>=2 and len(cur[-1][1])>3) or len(cur)==3: G.append([cur[0][0],nx(i),' '.join(x for _,x in cur)]);cur=[]
# primera palabra de cada toma: no antes del corte
for g in G:
    for c in C:
        if g[0]<c<g[0]+.25: g[0]=c
for a,b in zip(G,G[1:]): a[1]=b[0]
G[0][0]=0;G[-1][1]=P['T'];print([(round(g[0],2),g[2]) for g in G]);json.dump(G,open('subs.json','w'),ensure_ascii=False);open('subs.js','w').write('const SUB='+json.dumps(G,ensure_ascii=False))
