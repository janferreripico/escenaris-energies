from _paths import *
import pandas as pd, numpy as np
K=11.63
b=pd.read_pickle("bal2023.pkl"); cols=b.iloc[5].tolist()
def v(r,c):
    x=pd.to_numeric(b.iloc[r,cols.index(c)],errors='coerce'); return 0.0 if pd.isna(x) else float(x)*K
pob=pd.read_pickle("Pob_ETCA_Com.pkl"); pob=pob[pob.Població=="Població resident"].copy()
pob["com"]=pob.Comarca.str[3:].str.strip(); pop=pob.set_index("com").Valor.astype(float)
E=pd.read_pickle("E_com.pkl"); G=pd.read_pickle("G_com.pkl"); F=pd.read_pickle("fuel_com.pkl"); pool=pd.read_pickle("pool.pkl")
gen=pd.read_pickle("gen_mun.pkl")
coms=sorted(E.index)
C=pd.DataFrame(index=coms); C["pop"]=pop
sh=lambda s: s.reindex(coms).fillna(0)/s.reindex(coms).fillna(0).sum()
indkey=sh(E["ind"]+G["ind"]); popkey=sh(pop); gC=sh(F.gC23); gB=sh(F.gB23)
for s in ["dom","serv","ind","prim"]:
    C["elec_"+s]=E[s]; C["gas_"+s]=G[s]
C["elec_transp"]=E["transp"]; C=C.fillna(0)
row=dict(ind=40,serv=63,dom=64,prim=65)
DR=['Biomassa agrícola, animal i forestal','Biogàs','Residus renovables','Energia solar tèrmica','Calor ambient (bombes de calor)']
dren={s:sum(v(row[s],c) for c in DR) for s in row}
bio_dom=v(64,DR[0])
fos={s: v(row[s],"TOTAL")-v(row[s],"Energia elèctrica")-v(row[s],"Gas natural")-dren[s] for s in row}
refgas=v(40,"Gasos de refineria"); fos["ind"]-=refgas
# domestic non-network heat (LPG, heating oil, biomass): where piped gas does not cover a uniform per-capita heat demand
h=(C.gas_dom.sum()+fos["dom"]+bio_dom)/pop.sum()
unmet=(h*C["pop"]-C.gas_dom).clip(lower=0); uk=unmet/unmet.sum()
C["fos_dom"]=fos["dom"]*uk
C["dren_dom"]=bio_dom*uk+(dren["dom"]-bio_dom)*popkey
C["fos_serv"]=fos["serv"]*gC;  C["dren_serv"]=dren["serv"]*sh(E["serv"])
C["fos_prim"]=fos["prim"]*gB;  C["dren_prim"]=dren["prim"]*gB
C["fos_ind"]=fos["ind"]*indkey; C["dren_ind"]=dren["ind"]*indkey
C["refgas_ind"]=0.0; C.loc["Tarragonès","refgas_ind"]=refgas
C["road_cars"]=F.cars23; C["road_trucks"]=F.trucks23
C["rail_other_transp"]=(v(58,"TOTAL")-v(58,"Energia elèctrica")-v(60,"TOTAL")+v(60,"Energia elèctrica")-v(61,"TOTAL")-v(62,"TOTAL"))*popkey
P=dict(pool_trucks_transit=pool.pool_trucks, pool_cars_fuel_tourism=pool.pool_cars, pool_aviation_dom=v(61,"TOTAL"), pool_navigation_dom=v(62,"TOTAL"))
C=C.fillna(0)
parts=[c for c in C if c.startswith(("elec_","gas_","fos_","dren_","refgas","road_","rail_"))]
C["final_total"]=C[parts].sum(axis=1)
C["dren_total"]=C.filter(like="dren_").sum(axis=1)
C["final_net"]=C.final_total-C.dren_total
tot=C.final_total.sum()+sum(P.values()); print("final: model",round(tot),"balance",round(v(39,"TOTAL")),"| direct renewables",round(C.dren_total.sum()))
C["elec_total"]=C.filter(like="elec_").sum(axis=1)
C["no_energetic"]=0.0; C.loc["Tarragonès","no_energetic"]=v(38,"TOTAL")
C["sector_energetic"]=0.0; C.loc["Tarragonès","sector_energetic"]=v(33,"TOTAL"); C.loc["Barcelonès","sector_energetic"]+=v(34,"TOTAL")
LOSS=v(36,"Energia elèctrica")/C.elec_total.sum(); print("loss rate",round(LOSS,4))
C["elec_losses"]=LOSS*C.elec_total
g=gen.groupby("com")[["nuc","fos","ren_norm","hydN","wind","oth"]].sum().reindex(coms).fillna(0)
netf=1-1531.4/(g.nuc+g.fos+g.ren_norm).sum()
C["gen_nuclear"]=g.nuc*netf; C["gen_fossil"]=g.fos*netf; C["gen_renov"]=g.ren_norm*netf; C["gen_hidro_norm"]=g.hydN*netf
C["gen_eolica"]=g.wind*netf; C["gen_fv_altres"]=g.oth*netf
C["gen_actual"]=C.gen_nuclear+C.gen_fossil+C.gen_renov
# ---- 2050: PLATER municipal MW x PROENCAT 2050 output per technology (Taula 5.8), net of own use (1.525,8/117.472,9)
from _plater import plater
fv,w=plater(coms)  # v4.6: tots els municipis tenen comarca
f50=fv.groupby("com")[["FV_edificis","FV_artificial","FV_no_artificial"]].sum().reindex(coms).fillna(0)
w50=w.groupby("com").Potencia_MW.sum().reindex(coms).fillna(0)
PRO=dict(teul=15599.3,altres=3674.5,terra=32690.9,eol=46710.6,marina=13357.8,cogren=685.4,biogas=350.9,csp=187.4)
N50=1-1525.8/117472.9
C["g50_fv_edificis"]=PRO["teul"]*sh(f50.FV_edificis)*N50; C["g50_fv_artif"]=PRO["altres"]*sh(f50.FV_artificial)*N50; C["g50_fv_noartif"]=PRO["terra"]*sh(f50.FV_no_artificial)*N50
C["g50_eolica"]=PRO["eol"]*sh(w50)*N50
C["g50_hidro"]=g.hydN*N50
C["g50_altres_ren"]=(PRO["cogren"]+PRO["biogas"]+PRO["csp"])*popkey*N50
OFF=PRO["marina"]*N50
C["g50_offshore_comarcal"]=0.0; C.loc["Alt Empordà","g50_offshore_comarcal"]=OFF
C["gen_2050_sense_offshore"]=C.filter(regex="^g50_(fv|eol|hid|altres)").sum(axis=1)
print("hours implied: roofs",round(PRO['teul']/f50.FV_edificis.sum()*1000),"ground",round(PRO['terra']/f50.FV_no_artificial.sum()*1000),"wind",round(PRO['eol']/w50.sum()*1000),"offshore",round(PRO['marina']/3.5))
# v4.4: el 2050 electrificat la refineria tanca: desapareixen els gasos de refineria que crema la química (refgas_ind = 0)
FAC=dict(gas_dom=0.30,gas_serv=0.30,fos_dom=0.30,fos_serv=0.30,gas_ind=0.75,fos_ind=0.75,refgas_ind=0.0,gas_prim=0.40,fos_prim=0.40,road_cars=0.30,road_trucks=0.45,rail_other_transp=0.45)
eq=C[["elec_dom","elec_serv","elec_ind","elec_prim","elec_transp"]].sum(axis=1)
for k,f in FAC.items(): eq=eq+C[k]*f
C["C2_equiv_electric"]=eq*(1+LOSS)
pool_fac=dict(pool_trucks_transit=0.45,pool_cars_fuel_tourism=0.30,pool_aviation_dom=2.0,pool_navigation_dom=2.0)
Prow=pd.Series(0.0,index=C.columns); Prow["pop"]=C["pop"].sum()
for k,x in P.items(): Prow[k]=x; C[k]=0.0
Prow["final_total"]=Prow["final_net"]=sum(P.values()); Prow["C2_equiv_electric"]=sum(P[k]*pool_fac[k] for k in P)*(1+LOSS)
C["g50_offshore_pool"]=0.0; Prow["g50_offshore_pool"]=OFF
T=pd.concat([C,Prow.to_frame("Bossa no territorial").T]).fillna(0)
T["A_elec_actual"]=T.gen_actual-(T.elec_total+T.elec_losses)
# v4.2: B i C1 amb pèrdues de xarxa, com A i C2
T["B_final_actual"]=T.gen_actual-(T.final_net+T.elec_losses)
# v4.2: lectura «combustible importat»: només compta la generació renovable (urani i gas són importats)
T["A_elec_actual_ren"]=T.gen_renov-(T.elec_total+T.elec_losses)
T["B_final_actual_ren"]=T.gen_renov-(T.final_net+T.elec_losses)
# v4.3: lectura «on es transforma»: també compta la refineria de Tarragona (Tarragonès) per la part dels productes
# petrolífers que es consumeixen com a energia final a Catalunya. Quota de la refineria = sortida (sense gasos de
# refineria ni nafta) / (aquesta sortida + importacions netes de productes sense nafta). Els gasos de refineria
# (consumits a la química del Tarragonès) hi compten sencers.
ref_out=v(25,"Petroli i productes petroliers")-v(25,"Gasos de refineria")-v(25,"Naftes")
imp_prod=v(7,"Petroli i productes petroliers")-v(7,"Petroli cru i productes intermedis")-v(7,"Naftes")
REF_SHARE=ref_out/(ref_out+imp_prod)
oil_final=v(39,"Petroli i productes petroliers"); refgas_final=v(39,"Gasos de refineria")
REF_CREDIT=refgas_final+REF_SHARE*(oil_final-refgas_final)
print("refinery share",round(REF_SHARE,3),"credit GWh",round(REF_CREDIT))
T["gen_refineria"]=0.0; T.loc["Tarragonès","gen_refineria"]=REF_CREDIT
T["B_final_actual_transf"]=T.gen_actual+T.gen_refineria-(T.final_net+T.elec_losses)
# v4.4: C1 = renovables 2050 sense electrificar el consum: només cobreixen l'electricitat d'avui; els combustibles es continuen important
T["C1_fuels_imported"]=T.final_net-T.elec_total
T["C1_final_2050_off_comarcal"]=T.gen_2050_sense_offshore+T.g50_offshore_comarcal-(T.elec_total+T.elec_losses)
T["C1_final_2050_off_pool"]=T.gen_2050_sense_offshore+T.g50_offshore_pool-(T.elec_total+T.elec_losses)
T["C2_elec_2050_off_comarcal"]=T.gen_2050_sense_offshore+T.g50_offshore_comarcal-T.C2_equiv_electric
T["C2_elec_2050_off_pool"]=T.gen_2050_sense_offshore+T.g50_offshore_pool-T.C2_equiv_electric
T.to_pickle("balanc_v4.pkl"); pd.Series({**FAC,**pool_fac}).to_pickle("fac_v2.pkl")
terr=T.drop("Bossa no territorial")
print("gen actual",round(T.gen_actual.sum()),"gen 2050 net",round(T.gen_2050_sense_offshore.sum()+OFF),"C2 demand",round(T.C2_equiv_electric.sum()),"final net",round(T.final_net.sum()))
for c in ["A_elec_actual","A_elec_actual_ren","B_final_actual","B_final_actual_ren","B_final_actual_transf","C1_final_2050_off_comarcal","C2_elec_2050_off_comarcal","C2_elec_2050_off_pool"]:
    print(c,"| Catalonia",round(T[c].sum()),"| surplus comarques",int((terr[c]>0).sum()))
s=T[["final_net","C2_equiv_electric","gen_actual","gen_2050_sense_offshore","A_elec_actual","B_final_actual","C1_final_2050_off_comarcal","C2_elec_2050_off_comarcal"]]
print(s.round(0).sort_values("C2_elec_2050_off_comarcal").to_string())
print((terr.fos_dom+terr.dren_dom).div(terr["pop"]).mul(1000).sort_values().round(2).iloc[[0,1,2,-3,-2,-1]].to_dict())
