"""Comprova quantes fronteres comarcals creua cada kWh del repartiment del 2050. Ús: python3 comprovacio/02_fronteres.py"""
import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import openpyxl,re,collections
W=openpyxl.load_workbook(ROOT+'/dades/balanc_comarcal_2023.xlsx',data_only=True)
adj={}
for l in open(ROOT+'/dades/adjacencia_comarcal.md'):
    m=re.match(r'- \*\*(.+?)\*\* \(\d+\): (.+)',l.strip())
    if m: adj[m[1]]=m[2].split(', ')
print('adj',len(adj),'sym',all(a in adj[b] for a in adj for b in adj[a]))
def dist(a):
    d={a:0};q=[a]
    for x in q:
        for y in adj[x]:
            if y not in d:d[y]=d[x]+1;q.append(y)
    return d
FX=[list(r) for r in W['Fluxos C2 comarcal mixt'].iter_rows(values_only=True)]
h=next(r for r in FX if 'Barcelonès' in r);n=collections.Counter();lost=0
for r in FX[FX.index(h)+1:]:
    if r[0] in adj:
        d=dist(r[0])
        for c,v in zip(h,r):
            if c in d and isinstance(v,(int,float)) and v: n[min(d[c],4)]+=v
t=sum(n.values());print('flow total %.0f'%t,{k:round(v/t*100,1) for k,v in sorted(n.items())})
