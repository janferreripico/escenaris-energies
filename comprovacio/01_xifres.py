"""Recalcula les xifres principals de la pàgina a partir de l'Excel i del balanç anual de l'ICAEN, sense fer servir el codi de la pàgina.
Ús: python3 comprovacio/01_xifres.py"""
import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
ICAEN=ROOT+'/dades/originals/BALANC-ANUAL-1990-2023.xlsx'
import openpyxl, json, re, collections
W=openpyxl.load_workbook(ROOT+'/dades/balanc_comarcal_2023.xlsx',data_only=True)
def tab(n):
    R=[list(r) for r in W[n].iter_rows(values_only=True)]
    for i,r in enumerate(R):
        if sum(isinstance(x,str) for x in r)>5 and any(isinstance(x,str) and x.startswith(('Pobl','pop','gen_','g50','bal')) for x in r): h=r;break
    return {r[0]:dict(zip(h,r)) for r in R[i+1:] if r[0]}
B=tab('Balanços');D=tab('Consum detall');G=tab('Generació actual');G5=tab('Generació 2050')
com=[c for c in B if c in D and c not in('CATALUNYA','Bossa no territorial') and B[c].get('Població 2024') and c!='TOTAL']
print(len(com)); P='Població 2024';F='Consum energia final (GWh)';C2='C2 · Electrificat vs 2050 (marina comarcal)';E='Consum equivalent electrificat, amb pèrdues (GWh)'
s=lambda f,L=com:sum(f(c) or 0 for c in L); pop=s(lambda c:B[c][P]); mean=s(lambda c:B[c][F])/pop*1000
pc=lambda c:B[c][F]/B[c][P]*1000
print('pc Bcn %.2f Tgn %.2f mean %.2f min %s'%(pc('Barcelonès'),pc('Tarragonès'),mean,min(com,key=pc)))
print('even',{c:round((B[c][F]-mean*B[c][P]/1000)/1000,2) for c in('Barcelonès','Tarragonès')})
ind=lambda c:sum(D[c][k] or 0 for k in('elec_ind','gas_ind','fos_ind','dren_ind','refgas_ind'))
ni=lambda c:(B[c][F]-ind(c))/B[c][P]*1000
print('no ind Bcn %.2f mean %.2f'%(ni('Barcelonès'),(s(lambda c:B[c][F])-s(ind))/pop*1000), 'lower:',[c for c in com if ni(c)<ni('Barcelonès')])
dom=lambda c:sum(D[c][k] or 0 for k in D[c] if k and k.endswith('_dom'))/B[c][P]*1000
dd=sorted(com,key=dom);print('dom pc min %s %.2f max %s %.2f Bcn %.2f'%(dd[0],dom(dd[0]),dd[-1],dom(dd[-1]),dom('Barcelonès')))
import csv
et=list(csv.reader(open(ROOT+'/dades/etca_2024.csv')));e={r[0]:r for r in et};print(et[0],e.get('Barcelonès'))
j=json.load(open(ROOT+'/mapa/intermedis/data.json'));ET=j['N']['etca'];q=lambda c:B[c][F]/ET[c]*1000;print('etca Bcn %.2f min %s'%(q('Barcelonès'),min(com,key=q)))
dfc=[c for c in com if B[c][C2]<0];sur=[c for c in com if B[c][C2]>=0]
gen=lambda c:(B[c]['Gen. 2050 neta sense eòlica marina'] or 0)+(B[c]['Eòlica marina 2050 – versió comarcal'] or 0)
print('def',len(dfc),'sur',len(sur),'pop def %.3f'%(s(lambda c:B[c][P],dfc)/pop),'gen def %.3f'%(s(gen,dfc)/s(gen)),'cons def %.3f'%(s(lambda c:B[c][E],dfc)/s(lambda c:B[c][E])),dfc)
T=-s(lambda c:B[c][C2],dfc)/1000;print('transfer %.2f'%T,{k:round(-s(lambda c:B[c][C2],v)/1000/T,3) for k,v in dict(bcn=['Barcelonès'],met=['Vallès Occidental','Baix Llobregat','Vallès Oriental','Maresme'],tgn=['Tarragonès']).items()})
self_=s(lambda c:min(gen(c),B[c][E]));print('self %.3f'%(self_/s(lambda c:B[c][E])))
print('TA %.1f Bcn %.2f'%(B['Terra Alta'][C2]/B['Terra Alta'][P]*1000,B['Barcelonès'][C2]/B['Barcelonès'][P]*1000))
print('teulades',{c:round(G5[c]['g50_fv_edificis']/B[c][E],3) for c in('Barcelonès','Vallès Occidental','Baix Llobregat')})
FX=[list(r) for r in W['Fluxos C2 comarcal mixt'].iter_rows(values_only=True)]
h=next(r for r in FX if 'Barcelonès' in r);ex={r[0]:sum(x for x in r[1:] if isinstance(x,(int,float))) for r in FX[FX.index(h)+1:] if r[0] in com};top=sorted(ex.items(),key=lambda x:-x[1])[:6];print('top6',top,sum(v for _,v in top)/sum(ex.values()))
c2t=s(lambda c:B[c][E])/1000+14.4716;gt=s(gen)/1000;dr=s(lambda c:B[c]["Renovables tèrmiques d'ús directe (GWh)"])/1000
print('C2 cons %.2f gen %.2f heat %.2f ratio %.3f surplus %.2f'%(c2t,gt,dr,(gt+dr)/(c2t+dr),gt-c2t))
b=openpyxl.load_workbook(ICAEN,data_only=True)['2023'];R=[list(r) for r in b.iter_rows(values_only=True)];H=next(r for r in R if 'TOTAL' in r);H=[' '.join(str(x).split()) for x in H]
K=.01163
def row(l,k=0): return [r for r in R if any(isinstance(x,str) and x.strip().startswith(l) for x in r[:4])][k]
r=row('Energia bruta disponible');print({H[i]:round((r[i] or 0)*K,2) for i in range(5,len(H)) if isinstance(r[i],(int,float)) and abs(r[i]*K)>.05})
r=row("Producció d'energia primària");print({H[i]:round((r[i] or 0)*K,2) for i in range(5,len(H)) if isinstance(r[i],(int,float)) and abs(r[i]*K)>.05})
tot=25119.4*K;print('tot %.1f loss %.1f grid %.1f'%(tot,tot-161.1-35.15-14.85-10.91-(278.9+535.3)*K,(278.9+535.3)*K))
S=open(ROOT+'/docs/index.html').read();d=re.search(r'const DAYS4=(\[.*?\]);',S).group(1);d=json.loads(re.sub(r"(\w+):(?=[\d'])",r'"\1":',d).replace("'",'"')) 
g=collections.defaultdict(lambda:[0,0,0,0]) 
for x in d:
    y=x['sol']+x['wind']+x['oth']-x['dem'];z=g[x['k']+' '+x['dia']];z[0]+=max(y,0);z[1]+=max(-y,0);z[2]+=y>0;z[3]+=x['dem']
for k,v in g.items(): print(k,[round(a,1) for a in v])
print('--- tres llocs')
fu=lambda c:sum(D[c][k] or 0 for k in('fos_dom','fos_serv','fos_ind','fos_prim','road_cars','road_trucks','rail_other_transp','refgas_ind'))
pk=[k for k in D['Tarragonès'] if k and k.startswith('pool_')];bs=next(c for c in D if 'ossa' in c);pool=sum(D[bs][k] or 0 for k in pk)
RG=D['Tarragonès']['refgas_ind'];REF=B['Tarragonès']['Refineria: productes consumits a Catalunya (GWh)'];fsh=(REF-RG)/(s(fu)+pool-RG);print('FSH %.3f pool %.0f'%(fsh,pool))
el=lambda c:B[c]['Consum electricitat final (GWh)']+B[c]['Pèrdues xarxa assignades (GWh)'];nu={c:G[c]['gen_nuclear'] for c in("Ribera d'Ebre",'Baix Camp')};print(nu,'share nuc/sankey elec %.3f'%(22.546/46.3))
V=lambda c:(0 if c=='Tarragonès' else fsh*fu(c))+sum(n*el(c)/s(el) for k,n in nu.items() if k!=c)
met=['Barcelonès','Vallès Occidental','Baix Llobregat','Vallès Oriental','Maresme'];pr={}
og=json.loads(re.search(r'"prov": ?(\{.*?\})',S).group(1));rg=collections.Counter()
for c in com: rg['metro' if c in met else og[c]]+=V(c)/1000
print({k:round(v,1) for k,v in rg.items()})
o=json.load(open(ROOT+'/mapa/intermedis/refineria.json'))
x=o['surt'];i=o['imp'];a=x['Petroli i productes petroliers']-x['Gasos de refineria']-x['Naftes'];m=i['Petroli i productes petroliers']-i['Petroli cru i productes intermedis']-i['Naftes'];print('REF_SHARE %.3f'%(a/(a+m)))
