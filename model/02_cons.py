from _paths import *
import pandas as pd, numpy as np
K=11.63  # GWh per ktep
corr=pd.read_pickle("corrMpisComsAtps.pkl")
corr["mun5"]=corr["Codi municipi"]//10
m2c=corr.set_index("mun5")["Nom comarca"]
m2name=corr.set_index("mun5")["Nom municipi"]
b=pd.read_pickle("bal2023.pkl")
cols=b.iloc[5].tolist()
def bal(row,col): return float(pd.to_numeric(b.iloc[row,cols.index(col)],errors='coerce') or 0)*K
R=dict(ind=40,transp=58,rail=59,road=60,avia=61,nav=62,serv=63,dom=64,prim=65,quim=48,noen=38,esec=28,refin=33,regas=34,altres_es=35)

REPS=[]
def impute(d,yc,vc,sc,secmap,targets,keyfn):
    """d: municipal panel; returns 2023 muni x sector table calibrated to targets (GWh)."""
    d=d.copy(); d["mun"]=d.CDMUN.astype(int); d["sec"]=d[sc].map(secmap); d=d[d.sec.notna()]
    d["v"]=d[vc]/1e6  # GWh (PCS for gas)
    piv=d.pivot_table(index=["mun","sec"],columns=yc,values="v",aggfunc="sum",dropna=False)
    cur=d[d[yc]==2023].groupby(["mun","sec"])["v"].sum(min_count=1)
    sec23=d[(d[yc]==2023)].groupby(["mun","sec"])["v"].apply(lambda s:s.isna().any())
    out=cur.copy(); src=pd.Series("declarat",index=out.index)
    hist=piv.reindex(columns=[2020,2021,2022,2024]).mean(axis=1)
    for idx in out.index:
        if sec23.get(idx,False) and pd.isna(out[idx]) or (sec23.get(idx,False)):
            pass
    miss=out.index[sec23.reindex(out.index).fillna(False).values]
    for idx in miss:
        h=hist.get(idx,np.nan)
        if pd.notna(h) and h>0: out[idx]=(0 if pd.isna(out[idx]) else out[idx])+h; src[idx]="historic"
        else: out[idx]=np.nan; src[idx]="residual"
    out=out.unstack("sec"); src=src.unstack("sec")
    rep=[]
    for s,tgt in targets.items():
        if s not in out: continue
        decl=out[s].sum(skipna=True); res=max(tgt-decl,0)
        holes=out[s].isna() & (src[s]=="residual")
        key=keyfn(s).reindex(out.index).fillna(0)[holes]
        if key.sum()>0: out.loc[holes,s]=res*key/key.sum()
        out[s]=out[s].fillna(0)
        rep.append(dict(sector=s,declarat=out[s][src[s]=="declarat"].sum(),imputat_historic=out[s][src[s]=="historic"].sum(),imputat_residu=out[s][src[s]=="residual"].sum(),
                        cel_les_declarades=int((src[s]=="declarat").sum()),cel_les_historic=int((src[s]=="historic").sum()),cel_les_residu=int((src[s]=="residual").sum()),
                        total_previ=out[s].sum(),objectiu_balanc=tgt,factor_calibracio=tgt/out[s].sum()))
        out[s]*=tgt/out[s].sum()
    REPS.append(pd.DataFrame(rep))
    return out.fillna(0),src

# ---------- electricity
e=pd.read_pickle("ELECTRICITAT.pkl")
esec={"USOS DOMESTICS":"dom","SERVEIS":"serv","INDUSTRIAL":"ind","CONSTRUCCIO I OBRES PUBLIQUES":"ind","PRIMARI":"prim","TRANSPORT":"transp"}
etg={s:bal(R[s],"Energia elèctrica") for s in ["dom","serv","ind","prim","transp"]}
e23=e[e.Any==2023].copy(); e23["mun"]=e23.CDMUN.astype(int)
domkey=e23[e23.Descripcio_Sector=="USOS DOMESTICS"].groupby("mun")["Consum [kWh]"].sum()
def ekey(s):
    return domkey
E,Esrc=impute(e,"Any","Consum [kWh]","Descripcio_Sector",esec,etg,ekey)
# ---- transport electricity (v4.1): declared cells stay; the confidential remainder is split into
#      road EV charging (Balance: road electricity) by population, and rail traction over comarques with electrified railway, by population
RAIL_COM=["Alt Camp","Alt Empordà","Alt Penedès","Anoia","Bages","Baix Camp","Baix Ebre","Baix Llobregat","Baix Penedès","Barcelonès","Cerdanya","Conca de Barberà","Garraf","Garrigues","Gironès","Maresme","Montsià","Osona","Pla d'Urgell","Priorat","Ribera d'Ebre","Ripollès","Segarra","Segrià","Selva","Tarragonès","Urgell","Vallès Occidental","Vallès Oriental"]
_p=pd.read_pickle("Pob_ETCA_Com.pkl"); _p=_p[_p.Població=="Població resident"]; popc=pd.Series(_p.Valor.astype(float).values,index=_p.Comarca.str[3:].str.strip())
assert set(RAIL_COM)<=set(popc.index)
tdec=e23[e23.Descripcio_Sector=="TRANSPORT"].groupby("mun")["Consum [kWh]"].sum().div(1e6).reindex(E.index).fillna(0)
EV=bal(R["road"],"Energia elèctrica"); RAILRES=etg["transp"]-tdec.sum()-EV
ev_c=EV*popc/popc.sum(); rail_c=RAILRES*popc[RAIL_COM]/popc[RAIL_COM].sum()
comm=pd.Series(E.index.map(m2c),index=E.index); dk=domkey.reindex(E.index).fillna(0); dshare=dk/dk.groupby(comm).transform("sum")
E["transp"]=tdec+dshare*(comm.map(ev_c).fillna(0)+comm.map(rail_c).fillna(0))
TR=dict(transport_objectiu_balanc=etg["transp"],transport_declarat_municipal=tdec.sum(),vehicle_electric_per_poblacio=EV,ferrocarril_secret_comarques_electrificades=RAILRES,comarques_amb_ferrocarril_electrificat=len(RAIL_COM))
print("transport electricity:",{k:round(v,1) for k,v in TR.items()},"check",round(E["transp"].sum(),1))
# ---------- gas (PCS->PCI x0.901 then calibrated to balance PCI)
g=pd.read_pickle("GAS.pkl")
gsec={"DOMÈSTIC":"dom","SERVEIS":"serv","INDUSTRIAL":"ind","PRIMARI":"prim"}
gtg={s:bal(R[s],"Gas natural") for s in ["dom","serv","ind","prim"]}
def gkey(s):
    m={"dom":"dom","serv":"serv","ind":"ind","prim":"prim"}[s]
    return E[m] if m in E else domkey
# refinery gas: remove 254 ktep from Tarragonès industrial before calibration
g2=g.copy()
gm=pd.read_pickle("gen_mun.pkl"); ETA=0.42
cogfuel=(gm.cogE/ETA/0.901*1e6)   # kWh PCS of gas attributable to electricity (Eurostat CHP convention: fuel x E/(E+Q) = E/eta_total)
g2["mun_"]=g2.CDMUN.astype(int)
mi=(g2.ANY==2023)&(g2.SECTOR=="INDUSTRIAL")&g2["CONSUM [kWh PCS]"].notna()
before=g2.loc[mi,"CONSUM [kWh PCS]"].copy()
sub=g2.loc[mi,"mun_"].map(cogfuel).fillna(0)
g2.loc[mi,"CONSUM [kWh PCS]"]=np.maximum(before-sub,0.3*before)
COG=dict(gas_ind_declarat_PCS=before.sum()/1e6,cogeneracio_restada_PCS=(before-g2.loc[mi,"CONSUM [kWh PCS]"]).sum()/1e6,municipis_afectats=int((sub>0).sum()),municipis_amb_terra_30pct=int(((before-sub)<0.3*before).sum()))
print("cogeneration gas correction:",{k:round(v,1) for k,v in COG.items()})
# ---- S29 (v4.5): Juneda (25119). The «SERVEIS» gas is the fuel of two slurry-treatment CHP plants (Tracjusa, VAG).
#      Their electricity is already in generation (fos = cogE + nr_unid; ICAEN puts slurry drying in «altres no renovables»).
#      Gas attributable to electricity (fos/ETA, as S5) leaves final consumption; the remainder is process heat -> industrial.
JUN=25119
ms=(g2.ANY==2023)&(g2.SECTOR=="SERVEIS")&(g2.mun_==JUN)
jserv=g2.loc[ms,"CONSUM [kWh PCS]"].sum()
jcog=float(gm.loc[JUN,"fos"])/ETA/0.901*1e6
jheat=max(jserv-jcog,0.0)
g2.loc[ms,"CONSUM [kWh PCS]"]=0.0
mj=(g2.ANY==2023)&(g2.SECTOR=="INDUSTRIAL")&(g2.mun_==JUN)
if mj.any(): g2.loc[mj,"CONSUM [kWh PCS]"]=g2.loc[mj,"CONSUM [kWh PCS]"].fillna(0)+jheat
else:
    row=g2.loc[ms].iloc[0].copy(); row["SECTOR"]="INDUSTRIAL"; row["CONSUM [kWh PCS]"]=jheat
    g2=pd.concat([g2,row.to_frame().T],ignore_index=True); g2["mun_"]=g2.mun_.astype(int); g2["ANY"]=g2.ANY.astype(int)
S29=dict(juneda_serveis_declarat_PCS=jserv/1e6,juneda_gas_electricitat_PCS=min(jcog,jserv)/1e6,juneda_calor_industrial_PCS=jheat/1e6)
COG.update(S29)
print("S29 Juneda:",{k:round(v,1) for k,v in S29.items()})
G,Gsrc=impute(g2,"ANY","CONSUM [kWh PCS]","SECTOR",gsec,{k:v/0.901 for k,v in gtg.items()},gkey)
G=G*0.901
tarr=[m for m in G.index if m2c.get(m)=="Tarragonès"]
ref=254*K; ti=G.loc[tarr,"ind"]; G.loc[tarr,"ind"]=ti-ref*ti/ti.sum()
G["ind"]*=gtg["ind"]/G["ind"].sum()
R=pd.concat([REPS[0].assign(vector="electricitat (GWh)"),REPS[1].assign(vector="gas (GWh PCS abans de x0,901)")]); R.to_pickle("calib.pkl"); pd.Series({**COG,**TR}).to_pickle("cog_corr.pkl")
pd.set_option("display.width",250); print(R.round(2).to_string())
E.to_pickle("E_mun.pkl"); G.to_pickle("G_mun.pkl"); Esrc.to_pickle("Esrc.pkl"); Gsrc.to_pickle("Gsrc.pkl")
print("ELEC GWh by sector", E.sum().round(0).to_dict(), "total",round(E.values.sum()))
print("ELEC sources", Esrc.stack().value_counts().to_dict())
print("GAS GWh by sector", G.sum().round(0).to_dict(), "total",round(G.values.sum()))
print("GAS sources", Gsrc.stack().value_counts().to_dict())
Ec=E.groupby(E.index.map(m2c)).sum(); Gc=G.groupby(G.index.map(m2c)).sum()
print("unmapped", set(E.index[E.index.map(m2c).isna()]), set(G.index[G.index.map(m2c).isna()]))
Ec.to_pickle("E_com.pkl"); Gc.to_pickle("G_com.pkl")
print((Ec.sum(axis=1)).sort_values().round(0).to_string())
