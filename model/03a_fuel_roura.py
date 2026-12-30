from _paths import *
import pandas as pd, numpy as np
K=11.63
x=pd.read_pickle("roura.pkl")
corr=pd.read_pickle("corrMpisComsAtps.pkl"); coms=set(corr["Nom comarca"])
rows=[]
for prov in ["Barcelona","Girona","Lleida","Tarragona"]:
    s=x[prov]; occ={}
    for i in range(len(s)):
        n=str(s.iloc[i,0]).strip()
        if n in coms and pd.notna(pd.to_numeric(s.iloc[i,9],errors='coerce')): occ.setdefault(n,[]).append(i)
    for n,ix in occ.items():
        f,l=s.iloc[ix[0]],s.iloc[ix[-1]]
        pop=float(l[9]); cars=float(l[8]); tr=float(l[12])
        trucks=tr*pop/1000 if prov=="Barcelona" else tr
        rows.append(dict(comarca=n,prov=prov,pop=pop,turismes=float(l[1]),cars24=cars,trucks24=trucks,gB=float(f[13]),gC=float(f[14]),fuel=float(f[15]),nocc=len(ix)))
r=pd.DataFrame(rows).set_index("comarca")
print(len(r), r.nocc.value_counts().to_dict()); print(r.groupby("prov")[["pop","cars24","trucks24","gB","gC"]].sum().round(0))
# remove Roura's per-capita redistribution of transit excess (pool)
r["cars_loc24"]=r.cars24-0.077163*r["pop"]/1000
r["trucks_loc24"]=r.trucks24-1.315269*r["pop"]/1000
print("pool implied 2024 GWh", round((r.cars24+r.trucks24-r.cars_loc24-r.trucks_loc24).sum()))
# CORES 2023 vs 2024 by province
c=pd.read_pickle("Carburants.pkl"); c.columns=[str(v).strip() for v in c.columns]
c=c[c.CCAA.astype(str).str.contains("Catal",na=False)]
num=lambda v: pd.to_numeric(v,errors='coerce')
for k in ['Gasolina 95 I.O.','Gasolina 98 I.O.','Gasolina 97 I.O.','Gasóleo A','Gasóleo B','Gasóleo C','Fuelóleo BIA']: c[k]=num(c[k])
c["prov"]=c.Provincia.astype(str).str.lower().str[:4]
t=c[c["Año"].isin([2023,2024])].groupby(["Año","prov"])[['Gasolina 95 I.O.','Gasolina 98 I.O.','Gasóleo A','Gasóleo B','Gasóleo C']].sum()
print((t*0.012).round(0))
t.to_pickle("cores.pkl"); r.to_pickle("roura_com.pkl")
