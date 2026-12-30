from _paths import *
"""Extreu les fonts originals a cache/*.pkl. Lent (el llibre PLATER triga minuts). Salta el que ja existeix; --force ho refà."""
import pandas as pd, json, sys
FORCE="--force" in sys.argv
def need(f): return FORCE or not os.path.exists(f)
big=DATA+"Balanç PLATER demanda Total E municipis.xlsx"
for s,h in {"ELECTRICITAT":0,"GAS":0,"corrMpisComsAtps":3,"FV_MUN PLATER":0,"Eolica_Municipal_PLATER":0,"Pob_ETCA Com":0,"Carburants":5}.items():
    f=s.replace(" ","_")+".pkl"
    if need(f): pd.read_excel(big,sheet_name=s,header=h).to_pickle(f); print("ok",f,flush=True)
if need("roura.pkl"): pd.to_pickle(pd.read_excel(DATA+"ConsumCombustiblesComarques (1).xlsx",sheet_name=None,header=None),"roura.pkl")
if need("bal2023.pkl"): pd.read_excel(DATA+"BALANC-ANUAL-1990-2023.xlsx",sheet_name="2023",header=None).to_pickle("bal2023.pkl")
if need("gen_panel.pkl"):
    d=pd.read_csv(DATA+"export.cvs",dtype=str)
    num=lambda s: pd.to_numeric(s.str.replace(".","",regex=False).str.replace(",",".",regex=False),errors="coerce")
    d=d.rename(columns={"ANY":"y","Codi municipi":"mun","Nom municipi":"nom","Comarca":"com","Núm instal·lacions":"n","Potència (kW)":"kw","Producció bruta (kWh)":"pb","Consums propis (kWh)":"cp","Producció neta (kWh)":"pn","Autoconsum (kWh)":"ac","Energia tèrmica recuperada (kcal)":"q","Consums bombament (kWh)":"bomb"})
    for c in ["n","kw","pb","cp","pn","ac","q","bomb"]: d[c]=num(d[c])
    d["y"]=d.y.astype(int); d["mun"]=d.mun.astype(int); d["MW"]=d.kw/1e3; d["GWh"]=d.pb/1e6
    d["Qgwh"]=d.q*1.163e-6   # NOTA: unitat històrica (x1000); 01_gen.py la divideix per 1000 -> GWh tèrmics
    d.to_pickle("gen_panel.pkl")
if need("wind_mun.pkl"):
    w=pd.DataFrame(json.load(open(DATA+"windfarmsincatalonia.json"))); w=w[w.estat=="En servei"].copy()
    w["mw"]=pd.to_numeric(w.pot_ncia_mw); w["nm"]=pd.to_numeric(w.aerogeneradors_al_municipi); w["mun"]=w.codi_municipi.astype(int)//10
    w["mw_m"]=w.groupby("nom").mw.transform("sum")*w.nm/w.groupby("nom").nm.transform("sum")
    w.groupby("mun").mw_m.sum().to_pickle("wind_mun.pkl")
print("extracció feta")
