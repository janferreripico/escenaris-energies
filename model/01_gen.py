from _paths import *
import pandas as pd, numpy as np
d=pd.read_pickle("gen_panel.pkl"); d["Qgwh"]=d["Qgwh"]/1000
y=d[d.y==2023].set_index("mun").copy()
wm=pd.read_pickle("wind_mun.pkl")
# ICAEN electricity balance 2023 (Balanc-2010-2024.xlsx), GWh gross
T=dict(nuc=23385.9,ccgt=6106.4,cog=3379.5,altnr=864.0,hyd=2235.0,wind=3142.2,oth=1259.9+174.1+194.5+8.8+79.6,total=40830.0,own=1531.4)
HAVG=np.mean([5317.8,4473.5,4014.5,3759.0,5449.7,3504.2,5144.4,3418.0,2712.5,2235.0])
nm=lambda s: y.index[y.nom==s][0]
ASCO,VAND,BESOS,BCN,TGN,MOR,POB,CAB,LLA=[nm(s) for s in ["Ascó","Vandellòs i l'Hospitalet de l'Infant","Sant Adrià de Besòs","Barcelona","Tarragona","Morell, el","Pobla de Mafumet, la","Torre de Cabdella, la","Lladorre"]]
special=[ASCO,VAND,BESOS,BCN,TGN,MOR,POB]
y["windMW"]=wm.reindex(y.index).fillna(0)
y["mwr"]=(y.MW-y.windMW).clip(lower=0)
y["mw_eff"]=y.mwr; y.loc[CAB,"mw_eff"]-=446; y.loc[LLA,"mw_eff"]-=88      # pumped storage (534 MW) is not conventional hydro
cog_e=(0.64*y.Qgwh.fillna(0))
cogheavy=cog_e>0.5*y.GWh.fillna(np.inf)
EXCL={"Miralcamp","Beuda"}
y["hydro"]=(y.mwr>=3)&(y.mwr/y.n>0.3)&(y.windMW==0)&~y.index.isin(special)&~cogheavy&~y.nom.isin(EXCL)
y["windlike"]=~y.hydro&~y.index.isin(special)&(((y.windMW>0)&(y.MW>=1))|((y.MW/y.n>1)&~cogheavy&~y.nom.isin(EXCL)))
print("hydro munis",int(y.hydro.sum()),"MW conventional",round(y.loc[y.hydro,"mw_eff"].sum()),"(ICAEN 1.821) | windlike munis",int(y.windlike.sum()),"MW",round(y.loc[y.windlike,"MW"].sum()),"(ICAEN wind 1.376)")
for c in ["nuc","fos","hyd","oth","regwind"]: y[c]=0.0
dec=y.GWh.notna()
# nuclear
asco_wind=y.loc[ASCO,"windMW"]*T["wind"]/wm.sum()
y.loc[ASCO,"nuc"]=y.loc[ASCO,"GWh"]-asco_wind; y.loc[VAND,"nuc"]=T["nuc"]-y.loc[ASCO,"nuc"]
# fossil: known sites
y["cogE"]=0.0; y["nr_unid"]=0.0
y.loc[BESOS,"fos"]=y.loc[BESOS,"GWh"]
pv_bcn=(y.loc[BCN,"MW"]-850)*1.2; y.loc[BCN,"fos"]=y.loc[BCN,"GWh"]-pv_bcn; y.loc[BCN,"oth"]=pv_bcn
y.loc[TGN,"fos"]=0.9*y.loc[TGN,"GWh"]; y.loc[TGN,"oth"]=0.1*y.loc[TGN,"GWh"]; y.loc[TGN,"cogE"]=min(y.loc[TGN,"fos"],cog_e[TGN])
y.loc[MOR,"fos"]=y.loc[MOR,"GWh"]; y.loc[MOR,"cogE"]=y.loc[MOR,"GWh"]
y.loc[POB,"fos"]=y.loc[POB,"MW"]*8.76*0.7; y.loc[POB,"cogE"]=y.loc[POB,"fos"]
rest=~y.index.isin(special)
dd=rest&dec
y.loc[dd,"cogE"]=np.minimum(y.loc[dd,"GWh"],cog_e[dd]); y.loc[dd,"fos"]=y.loc[dd,"cogE"]
rem=(y.GWh-y.fos).where(dd,0.0)
y.loc[dd&y.hydro,"hyd"]=rem[dd&y.hydro]
y.loc[dd&y.windlike,"regwind"]=rem[dd&y.windlike]
plain=dd&~y.hydro&~y.windlike
# secret municipalities
ss=rest&~dec
hs=ss&y.hydro
y.loc[hs,"hyd"]=(T["hyd"]-y.hyd.sum())*y.loc[hs,"mw_eff"]/y.loc[hs,"mw_eff"].sum()
os_=ss&~y.hydro&~y.windlike
y.loc[os_,"oth"]=y.loc[os_,"MW"]*8.76*0.15
# declared remainder of ordinary municipalities: split so that 'other renewables' match ICAEN; the rest is
# non-renewable generation without heat data (waste, non-identified CHP) and STAYS in its municipality
rho=(T["oth"]-y.oth.sum())/rem[plain].sum()
y.loc[plain,"oth"]=rho*rem[plain]; y.loc[plain,"nr_unid"]=(1-rho)*rem[plain]; y.loc[plain,"fos"]+=y.loc[plain,"nr_unid"]
y["wind"]=T["wind"]*y.windMW/wm.sum()
FOS=T["ccgt"]+T["cog"]+T["altnr"]
plana=FOS-y.fos.sum(); y.loc[VAND,"fos"]+=plana
B=dict(icaen_total=T["total"],declarat_dataset=y.GWh.sum(),secret_implicit=T["total"]-y.GWh.sum(),
 vandellos_nuclear=y.loc[VAND,"nuc"],hidraulica_secreta=y.loc[hs,"hyd"].sum(),hidraulica_declarada=y.loc[dd,"hyd"].sum(),
 eolica_registre_declarada=y.regwind.sum(),eolica_icaen=T["wind"],eolica_secreta_implicita=T["wind"]-y.regwind.sum()-asco_wind,
 altres_ren_secrets=y.loc[os_,"oth"].sum(),pobla_mafumet_supost=y.loc[POB,"fos"],plana_del_vent_residu=plana,plana_del_vent_FC=plana/(836*8.76),
 rho_renovable_del_romanent=rho,no_renovable_sense_calor_in_situ=y.nr_unid.sum(),cogeneracio_identificada=y.cogE.sum(),
 fossil_objectiu=FOS,hidro_MW_identificats=y.loc[y.hydro,"mw_eff"].sum(),hidro_secret_FC=y.loc[hs,"hyd"].sum()/y.loc[hs,"mw_eff"].sum()/8.76,
 asco_FC=y.loc[ASCO,"nuc"]/(2060*8.76),vandellos_FC=y.loc[VAND,"nuc"]/(1087*8.76),besos_FC=y.loc[BESOS,"fos"]/(y.loc[BESOS,"MW"]*8.76))
B["secret_assignat"]=B["vandellos_nuclear"]+B["hidraulica_secreta"]+B["eolica_secreta_implicita"]+B["altres_ren_secrets"]+B["pobla_mafumet_supost"]+B["plana_del_vent_residu"]
pd.Series(B).to_pickle("gen_budget.pkl")
for k,v_ in B.items(): print(f"  {k:38s} {v_:10.3f}" if abs(v_)<5 else f"  {k:38s} {v_:10.0f}")
y["hydN"]=y.hyd*HAVG/T["hyd"]
y["ren"]=y.hyd+y.wind+y.oth; y["ren_norm"]=y.hydN+y.wind+y.oth
print("check gross:",round((y.nuc+y.fos+y.ren).sum()),"ICAEN",T["total"]-0, "| hydro normalised",round(y.hydN.sum()))
y.to_pickle("gen_mun.pkl"); pd.Series(T).to_pickle("icaen23.pkl")
c=y.groupby("com")[["nuc","fos","hyd","hydN","wind","oth","ren_norm"]].sum()
old=None
c["brut"]=c.nuc+c.fos+c.ren_norm
print(c.round(0).sort_values("ren_norm",ascending=False).to_string())
