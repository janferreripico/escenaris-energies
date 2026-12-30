# Exporta totes les variants (escenari x eòlica marina x bossa no territorial x mètode) per al mapa web v4.1
import sys, os, json
V4=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,V4); os.chdir(os.path.join(V4,'cache'))
src=open(os.path.join(V4,'05_alloc.py')).read().split('SC={')[0]
exec(src)
import numpy as np, pandas as pd
T=pd.read_pickle('balanc_v4.pkl'); P='Bossa no territorial'
pop=T.loc[coms,'pop']; sh=pop/pop.sum()
COL={('A','com'):'A_elec_actual',('A','bossa'):'A_elec_actual',('B','com'):'B_final_actual',('B','bossa'):'B_final_actual',
('A','imp'):'A_elec_actual_ren',('B','imp'):'B_final_actual_ren',('B','tr'):'B_final_actual_transf',('C1','com'):'C1_final_2050_off_comarcal',('C1','bossa'):'C1_final_2050_off_pool',('C2','com'):'C2_elec_2050_off_comarcal',('C2','bossa'):'C2_elec_2050_off_pool'}
r=lambda x: None if x is None or (isinstance(x,float) and np.isnan(x)) else round(float(x),1)
out={'variants':{}}
for (sc,mar),col in COL.items():
  for nt in ['unit','percap']:
    bal=T[col].copy()
    if nt=='percap':
        pool=bal[P]; bal[coms]=bal[coms]+sh*pool; bal[P]=0.0
    key=f'{sc}|{mar}|{nt}'
    V={'bal':{c:r(bal[c]) for c in coms+[P]},'m':{}}
    for m in ['proper','mixt','proporcional']:
        Fl,o,s=run(bal,m)
        fl=[[a,b,r(Fl.loc[a,b])] for a in Fl.index for b in Fl.columns if Fl.loc[a,b]>=1]
        per={c:{k:r(o.loc[c,k]) for k in ['rebut_comarques','importat','nivell_mitja_rebut','%cobert_fins_nivell_1','%cobert_fins_nivell_2','%cobert_fins_nivell_3','cedit_comarques','cedit_bossa','exportat','nivell_mitja_cedit']} for c in coms}
        V['m'][m]={'flows':fl,'per':per,'sum':{k:r(v) for k,v in s.items()}}
    out['variants'][key]=V
cols=[c for c in T.columns]
out['data']={c:{k:r(T.loc[c,k]) for k in cols} for c in coms+[P]}
L=pd.read_excel(os.path.join(ROOT,'dades')+os.sep+'nivells_connexio_comarques.xlsx',sheet_name='Nivells',index_col=0).loc[coms,coms]
out['levels']={a:{b:int(L.loc[a,b]) if not pd.isna(L.loc[a,b]) else 0 for b in coms} for a in coms}
K=11.63/1000
b=pd.read_pickle('bal2023.pkl'); cols=b.iloc[5].tolist()
def bv(r,c):
    x=pd.to_numeric(b.iloc[r,cols.index(c)],errors='coerce'); return 0.0 if pd.isna(x) else float(x)*K
nuc=T.loc[coms,'gen_nuclear']; nuc=nuc[nuc>0]
out['ref_credit']=float(T.loc['Tarragonès','gen_refineria'])
out['loss']=float(T.elec_losses.sum()/T.elec_total.sum())
out['imports']=dict(cru=bv(7,'Petroli cru i productes intermedis'),nafta=bv(7,'Naftes'),
  productes=bv(7,'Petroli i productes petroliers')-bv(7,'Petroli cru i productes intermedis')-bv(7,'Naftes'),
  gas=bv(7,'Gas natural'),elec=bv(7,'Energia elèctrica'),urani_primari=bv(6,'Energia nuclear'),
  nuclear_elec={k:float(v) for k,v in nuc.items()},gas_elec=bv(17,'Gas natural'),refineria_entrada=bv(19,'TOTAL'),refineria_sortida=bv(25,'TOTAL'),
  no_energetic=bv(38,'TOTAL'),total_net=bv(7,'TOTAL'),primaria=bv(6,'TOTAL'),primaria_ren=bv(6,'Energies renovables'),final=bv(39,'TOTAL'))
json.dump(out,open(os.path.join(ROOT,'mapa','intermedis','balanc_web.json'),'w'),ensure_ascii=False)
for k,V in out['variants'].items(): print(k, V['m']['mixt']['sum'])
