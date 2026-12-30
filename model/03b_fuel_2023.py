from _paths import *
import pandas as pd, numpy as np, os
EFF=float(os.environ.get('DIESEL_EFF','1.25'))
K=11.63
r=pd.read_pickle("roura_com.pkl")
c=pd.read_pickle("Carburants.pkl"); c.columns=[str(v).strip() for v in c.columns]
c=c[c.CCAA.astype(str).str.contains("Catal",na=False)].copy()
FU=['Gasolina 95 I.O.','Gasolina 98 I.O.','Gasóleo A','Gasóleo B','Gasóleo C']
for k in FU: c[k]=pd.to_numeric(c[k],errors='coerce')
c["prov"]=c.Provincia.astype(str).str.lower().str[:4]
c=c[c.prov.isin(["barc","gero","léri","tarr"])]
yr=c.groupby(["Año","prov"])[FU].sum()*0.012
avg=yr.loc[2021:2025].groupby("prov").mean(); share=avg/avg.sum()
t23=share*yr.loc[2023].sum()
t=pd.concat({2023:t23,2024:yr.loc[2024]},names=["Año","prov"])
print("gasoil A 2023 raw",yr.loc[2023]["Gasóleo A"].round(0).to_dict(),"-> smoothed",t23["Gasóleo A"].round(0).to_dict())
P=["barc","gero","léri","tarr"]; PN=dict(zip(P,["Barcelona","Girona","Lleida","Tarragona"]))
NG=dict(barc=1403000,gero=235000,léri=99000,tarr=221000); ND=dict(barc=957000,gero=188000,léri=136000,tarr=211000)
POP=dict(barc=5877672,gero=821108,léri=451707,tarr=861744)
def prov(y):
    o={}
    for p in P:
        EG=t.loc[(y,p),'Gasolina 95 I.O.']+t.loc[(y,p),'Gasolina 98 I.O.']; EA=t.loc[(y,p),'Gasóleo A']
        ED=ND[p]*1.08*(EG/NG[p])/EFF; o[p]=dict(EG=EG,ED=ED,EC=EA-ED,cars=EG+ED)
    o=pd.DataFrame(o).T
    ref=o.loc["tarr","EC"]/POP["tarr"]
    exc_tr={p:max(o.loc[p,"EC"]-ref*POP[p],0) for p in ["gero","léri"]}
    gpc=(o.loc["tarr","EG"]/NG["tarr"]+o.loc["léri","EG"]/NG["léri"])/2  # GWh per petrol car
    exc_car=max(o.loc["gero","EG"]-gpc*NG["gero"],0)*(1+ (o.loc["gero","ED"]/o.loc["gero","EG"]))
    o["trucks_loc"]=o.EC-pd.Series(exc_tr).reindex(o.index).fillna(0)
    o["cars_loc"]=o.cars-pd.Series({"gero":exc_car}).reindex(o.index).fillna(0)
    pool=sum(exc_tr.values())+exc_car
    return o,pool,exc_tr,exc_car
o24,pool24,et24,ec24=prov(2024); o23,pool23,et23,ec23=prov(2023)
print("pool 2024 recomputed",round(pool24),et24,round(ec24)); print("pool 2023",round(pool23),{k:round(v) for k,v in et23.items()},round(ec23))
print(o23.round(0)); print(o24.round(0))
# comarcal keys
r["pk"]=r.prov.map({v:k for k,v in PN.items()})
r["cars23"]=r.cars_loc24*r.pk.map(o23.cars_loc/r.groupby("pk").cars_loc24.sum())
r["trucks23"]=r.trucks_loc24*r.pk.map(o23.trucks_loc/r.groupby("pk").trucks_loc24.sum())
cores_road23=(o23.EG.sum()+t.xs(2023).loc[P,"Gasóleo A"].sum())
# Balanç 2023 road fuels (excl. electricity, counted in electricity)
b=pd.read_pickle("bal2023.pkl"); cols=b.iloc[5].tolist(); v=lambda r_,c: float(pd.to_numeric(b.iloc[r_,cols.index(c)],errors='coerce'))*K
road=v(60,"TOTAL")-v(60,"Energia elèctrica")
f=road/cores_road23
r["cars23"]*=f; r["trucks23"]*=f; pool_road=pool23*f
print("balance road fuels GWh",round(road),"CORES road",round(cores_road23),"factor",round(f,3),"pool road",round(pool_road))
# gasoil B -> primary + industry gasoil? use key gB scaled by province 2023; gasoil C key gC
for k,col in [("gB","Gasóleo B"),("gC","Gasóleo C")]:
    r[k+"23"]=r[k]*r.pk.map(t.xs(2023).loc[P,col]/r.groupby("pk")[k].sum())
SUF="" if EFF==1.25 else "_sens"
r.to_pickle(f"fuel_com{SUF}.pkl"); pd.Series(dict(pool_road=pool_road,pool_trucks=sum(et23.values())*f,pool_cars=ec23*f)).to_pickle(f"pool{SUF}.pkl")
o23.assign(pool_camions=pd.Series(et23),pool_turismes=pd.Series({"gero":ec23})).fillna(0).mul(f).to_pickle(f"fuel_prov{SUF}.pkl")
print("AUDIT eff",EFF,"cars GWh",round(r.cars23.sum()),"trucks",round(r.trucks23.sum()),"pool",round(pool_road),"cars share of road",round((r.cars23.sum()+ec23*f)/road,3),"MWh/car gasoline",round(o23.EG.sum()/sum(NG.values())*1e3,2),"diesel",round(o23.ED.sum()/sum(ND.values())*1e3,2))
print(r[["cars23","trucks23","gB23","gC23"]].sum().round(0).to_dict())
print((r[["cars23","trucks23"]].sum(axis=1)/r["pop"]*1000).sort_values().round(1).to_string())
