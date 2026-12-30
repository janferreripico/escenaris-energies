"""Potència municipal del PLATER amb la comarca de cada municipi (v4.6, ampliat a la v4.7). Corregeix les files on el full d'origen
no porta una comarca vàlida, afegeix els municipis que hi falten i s'atura si en queda cap: abans es perdien sense avís."""
import pandas as pd
CORR={"les Piles de Gaià":"Conca de Barberà",   # comarca en blanc al full Eolica_Municipal_PLATER
      "Es Bòrdes":"Aran"}                        # «Val d'Aran» en lloc d'«Aran» als dos fulls
# municipis que no surten al full FV_MUN PLATER: valors del full «FV municipals» del mateix llibre (PLATER, annex B1)
FALTEN={"les Piles de Gaià":dict(FV_edificis=2.4,FV_artificial=0.1,FV_no_artificial=69.8)}
def plater(coms):
    out=[]
    for f in ("FV_MUN_PLATER.pkl","Eolica_Municipal_PLATER.pkl"):
        d=pd.read_pickle(f).copy()
        if f.startswith("FV"):
            for m,v in FALTEN.items():
                if m in set(d.Municipi.astype(str).str.strip()): raise ValueError(f"{m} ja surt a {f}: treu-lo de FALTEN")
                d.loc[len(d)]={"Municipi":m,**v}
        mun=d.Municipi.astype(str).str.strip()
        d["com"]=mun.map(CORR).fillna(d.Comarca.astype(str).str.strip())
        bad=d[~d.com.isin(list(coms))]
        if len(bad): raise ValueError(f"{f}: municipis sense comarca vàlida: {bad.Municipi.tolist()}")
        out.append(d)
    return out
