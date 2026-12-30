from _paths import *
import pandas as pd, os
T=pd.read_pickle("balanc_v4.pkl"); FAC=pd.read_pickle("fac_v2.pkl"); res,S=pd.read_pickle("alloc_v4.pkl")
OUT=os.path.join(ROOT,"dades","balanc_comarcal_2023.xlsx")
r=lambda d: d.round(1)
bc={"pop":"Població 2024","final_total":"Consum energia final (GWh)","dren_total":"Renovables tèrmiques d'ús directe (GWh)","final_net":"Consum final net (GWh)","elec_total":"Consum electricitat final (GWh)","elec_losses":"Pèrdues xarxa assignades (GWh)",
 "C2_equiv_electric":"Consum equivalent electrificat, amb pèrdues (GWh)","gen_nuclear":"Gen. actual nuclear","gen_fossil":"Gen. actual fòssil","gen_renov":"Gen. actual renovable (hidràulica normalitzada)","gen_actual":"Gen. actual total neta",
 "gen_2050_sense_offshore":"Gen. 2050 neta sense eòlica marina","g50_offshore_comarcal":"Eòlica marina 2050 – versió comarcal","g50_offshore_pool":"Eòlica marina 2050 – versió bossa",
 "A_elec_actual":"A · Electricitat actual","B_final_actual":"B · Energia final neta actual","A_elec_actual_ren":"A · només renovable (urani i gas importats)","B_final_actual_ren":"B · només renovable (urani i gas importats)","gen_refineria":"Refineria: productes consumits a Catalunya (GWh)","B_final_actual_transf":"B · on es transforma (centrals + refineria)","C1_final_2050_off_comarcal":"C1 · Electricitat actual vs 2050 (marina comarcal)","C1_final_2050_off_pool":"C1 · Electricitat actual vs 2050 (marina a bossa)",
 "C2_elec_2050_off_comarcal":"C2 · Electrificat vs 2050 (marina comarcal)","C2_elec_2050_off_pool":"C2 · Electrificat vs 2050 (marina a bossa)"}
T=T.apply(pd.to_numeric,errors="coerce")  # v4.5: pandas 3 deixa columnes object i sum(numeric_only) les saltava
B=T[list(bc)].rename(columns=bc)
B["B per càpita (MWh/hab)"]=T.B_final_actual/T["pop"]*1000
B["C2 marina comarcal per càpita (MWh/hab)"]=T.C2_elec_2050_off_comarcal/T["pop"]*1000
B["Autosuficiència B"]=T.gen_actual/(T.final_net+T.elec_losses)
B["Autosuficiència C2 (marina comarcal)"]=(T.gen_2050_sense_offshore+T.g50_offshore_comarcal)/T.C2_equiv_electric
tot=B.sum(numeric_only=True); tot["Població 2024"]=T.loc["Bossa no territorial","pop"]
tot["B per càpita (MWh/hab)"]=T.B_final_actual.sum()/tot["Població 2024"]*1000; tot["C2 marina comarcal per càpita (MWh/hab)"]=T.C2_elec_2050_off_comarcal.sum()/tot["Població 2024"]*1000
tot["Autosuficiència B"]=T.gen_actual.sum()/(T.final_net.sum()+T.elec_losses.sum()); tot["Autosuficiència C2 (marina comarcal)"]=(T.gen_2050_sense_offshore.sum()+T.g50_offshore_comarcal.sum())/T.C2_equiv_electric.sum()
B.loc["CATALUNYA"]=tot
cons=["pop"]+[c for c in T if c.startswith(("elec_d","elec_s","elec_i","elec_p","elec_tr","gas_","fos_","dren_","refgas","road_","rail_","pool_"))]+["final_total","final_net","no_energetic","sector_energetic"]
gen=["gen_nuclear","gen_fossil","gen_hidro_norm","gen_eolica","gen_fv_altres","gen_renov","gen_actual"]
g50=[c for c in T if c.startswith("g50_")]+["gen_2050_sense_offshore"]
leg=[["Balanç energètic comarcal de Catalunya – any base 2023 – VERSIÓ 4.7 (30/12/2026), sobre la versió 4 auditada (14/11/2026). Substitueix les versions 1-4.1 (còpia de la 4.1 a balanc_comarcal_2023_v4.1.xlsx). Pestanyes d'auditoria: Auditoria, Supòsits, Fonts, Calibració consum, Pressupost generació, Vehicles, Generació municipal, Consum municipal. Criteris validats per Jan Ferrer el 14/11/2026"],[""],
["Signe: + = excedent; − = dèficit. Unitats GWh/any si no es diu el contrari."],
["A: generació elèctrica neta actual − (consum elèctric final + pèrdues de xarxa)."],
["B: generació elèctrica neta actual − (consum final net + pèrdues de xarxa). Consum final net = consum final menys renovables tèrmiques d'ús directe."],
["C1: generació 2050 − consum elèctric actual amb pèrdues (renovables 2050 sense electrificar el consum). Els combustibles (C1_fuels_imported) es continuen important i l'electricitat que sobra s'exporta."],
["C2: generació 2050 − consum equivalent electrificat (inclou pèrdues de xarxa del 8,9%)."],["A i B amb combustible importat («on s'origina»): només compta la generació renovable; la nuclear i la de gas es consideren energia importada (urani i gas)."],["B on es transforma: com B, però també compta la refineria de Tarragona (Tarragonès) per la part dels productes petrolífers que es cremen com a energia final a Catalunya (vegeu S27)."],["REVISIÓ DOCUMENTAL 2/12/2026 (sense canvis de càlcul): la columna C1 es diu «Electricitat actual vs 2050»; la Llegenda (factors i limitació 3) i la nota de la comprovació C2 vs PROENCAT reflecteixen el tancament de la refineria (S28). Auditoria: 34 comprovacions, 25 contrastos externs OK, 8 de conservació del model i 1 REVISAR explicada (C2 vs PROENCAT)."],["VERSIÓ 4.7 (30/12/2026): s'hi afegeix la potència solar prevista a les Piles de Gaià (72,3 MW), que faltava al full municipal i surt a l'annex B1 del PLATER. El total de Catalunya no canvia."],
["VERSIÓ 4.6 (29/12/2026): dos municipis del PLATER no tenien una comarca vàlida al full d'origen i el model no els assignava. Les Piles de Gaià (67,2 MW eòlics) va a la Conca de Barberà i Es Bòrdes (0,9 MW en teulades) a l'Aran. El total de Catalunya no canvia. Quatre comprovacions que tenien el valor del model escrit a mà ara es calculen."],
["VERSIÓ 4.5 (27/12/2026): supòsit S29. El gas declarat com a serveis a Juneda (556 GWh PCS) és el combustible de dues plantes de tractament de purins amb cogeneració, l'electricitat de les quals ja és a la generació. La part atribuïble a l'electricitat (fòssil/0,42 = 354 GWh PCS) surt del consum final i la resta (202 GWh PCS) passa a calor industrial. El gas de serveis declarat ja no supera el Balanç (factor 0,904 → 1,00) i les Garrigues passen de 46,0 a 36,2 MWh/hab. Totals catalans sense canvis; B on es transforma: 9 comarques amb excedent (abans 8)."],["VERSIÓ 4.3: s'afegeix la lectura B «on es transforma» (refineria al Tarragonès)."],["VERSIÓ 4.4: (a) C1 passa a ser un balanç elèctric: les renovables 2050 contra l'electricitat d'avui; abans comparava kWh elèctrics amb kWh de combustible. (b) C2: la refineria tanca i desapareixen els gasos de refineria que crema la química (S28)."],[""],["VERSIÓ 4.2: B i C1 inclouen les pèrdues de xarxa, com A i C2 (abans no; B passa de −112,1 a −115,7 TWh). S'afegeixen les lectures d'A i B amb combustible importat."],
["VERSIÓ 4.1: l'electricitat de transport en secret es reparteix entre vehicle elèctric (221 GWh, per població) i tracció ferroviària (503 GWh, només comarques amb ferrocarril electrificat, per població); abans anava per consum domèstic als municipis amb dada en secret."],
["CANVIS DE LA VERSIÓ 4 (auditoria): (a) Generació: es conserva la producció declarada de cada municipi; el romanent no eòlic ni hidràulic es reparteix entre renovable (62%) i no renovable sense dades de calor (38%, es queda al municipi) perquè quadri amb l'ICAEN; el residu assignat a Plana del Vent baixa a 1,3 TWh (factor de càrrega 18%, igual a la mitjana dels cicles catalans). (b) Gas industrial: es resta el gas de cogeneració atribuïble a l'electricitat (E/0,42) als municipis amb cogeneració, perquè el Balanç el compta a transformació i no a consum final; el residu va a les cel·les en secret. (c) Carburants: sensibilitat a l'eficiència dièsel (1,25 vs 1,10). (d) Scripts reproduïbles a scripts_balanc/v4/."],[""],
["CANVI DE LA VERSIÓ 3: generació actual amb dades oficials per tecnologia. Totals 2023 del balanç elèctric ICAEN (Balanc-2010-2024.xlsx): nuclear 23.385,9; cicles 6.106,4; cogeneració 3.379,5; altres no renovables 864,0; hidràulica 2.235,0; eòlica 3.142,2; FV i altres renovables 1.716,9; total 40.830,0 GWh; consums propis 1.531,4. L'eòlica se situa on són els aerogeneradors (registre de parcs eòlics en servei, 1.376 MW, 46 municipis), amb factor de capacitat uniforme. La hidràulica s'identifica municipi a municipi un cop descomptada l'eòlica (39 municipis, 1.707 MW; s'exclouen 534 MW de bombament de Sallente i Tavascan); els municipis en secret es reparteixen la diferència fins al total ICAEN per potència. Mitjana hidràulica 2014-2023: 4.003 GWh."],[""],
["CANVIS DE LA VERSIÓ 2 RESPECTE DE LA VERSIÓ 1"],
["1) Generació 2050 amb les produccions del PROENCAT 2050 (Taula 5.8) en lloc d'hores pròpies: FV teulades 15.599 GWh (1.400 h), altres artificialitzats 3.675 (1.406 h), terra 32.691 (1.686 h), eòlica terrestre 46.711 (2.019 h; la v1 usava 2.500 h), marina 13.358 (3.817 h), cogeneració renovable + biogàs + termosolar 1.224. Repartiment territorial segons els MW municipals del PLATER. Neta de consums propis (1,3%). Total 115,7 TWh (PROENCAT: 115,9 nets)."],
["2) Bossa no territorial: l'estructura provincial de CORES se suavitza amb la mitjana 2021-2025 (aplicada als totals catalans 2023), perquè el gasoil A de Tarragona té un salt anòmal el 2022-2023 (6.694 i 7.167 GWh vs ~5.000 la resta d'anys) que distorsiona la província de referència. Bossa de carretera: 9,1 TWh (v1: 6,7; estudi Roura 2024: 11,2)."],
["3) Renovables tèrmiques d'ús directe (biomassa, solar tèrmica, biogàs, residus renovables i calor ambient de bombes de calor; 7,9 TWh) se separen: es consideren ja cobertes localment i no compten com a dèficit a B, C1 ni C2."],
["4) C2 inclou les pèrdues de xarxa (8,9%), com A."],
["5) Combustibles domèstics sense xarxa (GLP, gasoil, biomassa) repartits segons la demanda de calor no coberta pel gas canalitzat (demanda per càpita uniforme − gas domèstic), en lloc de per població."],

["7) Model d'assignació d'excedents (pestanyes «Assig…» i «Fluxos…»)."],[""],
["FONTS I MÈTODE (sense canvis respecte de v1 si no s'indica)"],
["Consum final per sector i font: Balanç energètic de Catalunya 2023 (ICAEN); el model quadra amb el total (161.098 GWh)."],
["Electricitat i gas: dades municipals 2023 per sector; secrets imputats (mitjana 2020-22/2024 del mateix municipi i sector; si no, residu per clau) i calibrats per sector al Balanç 2023. Gas PCS→PCI ×0,901; −254 ktep de gas de refineria al Tarragonès."],
["Carburants de carretera: mètode Pere Roura (8/10/2026) amb parc de turismes i població 2024; excés de camions (Girona, Lleida) i de turismes (Girona) respecte de Tarragona → bossa; calibrat al consum de carretera del Balanç 2023."],
["Generació actual: producció elèctrica municipal 2023 (export.cvs) + registre de parcs eòlics + balanç elèctric ICAEN 2010-2024 (vegeu el canvi de la versió 3). Cogeneració dispersa estimada amb la calor recuperada; el residu fòssil no localitzat (≈2,0 TWh) s'assigna a Plana del Vent (Baix Camp)."],
["Usos no energètics i sector energètic: columnes pròpies a «Consum detall», fora del consum final."],[""],
["FACTORS D'ELECTRIFICACIÓ (C2): kWh elèctrics per kWh de combustible actual. Supòsits propis, contrastats amb el PROENCAT: amb la refineria en funcionament i els seus gasos electrificats a 0,75, el consum electrificat (111,4 TWh amb pèrdues) coincideix amb la demanda en barres del PROENCAT 2050 (108-111 TWh). Des de la v4.4 la refineria tanca (S28) i el consum electrificat és de 102,5 TWh, un 8% per sota; la diferència (8,9 TWh) és exactament la refineria."],
]+[[f"   {k}: {v}"] for k,v in FAC.items()]+[[""],
["MODEL D'ASSIGNACIÓ D'EXCEDENTS"],
["Cada comarca cobreix primer el seu consum. La bossa no territorial es cobreix amb una quota proporcional de tots els excedents comarcals. La resta d'excedents s'assignen als dèficits minimitzant energia × nivells de connexió (nivells = límits comarcals a creuar, fitxer nivells_connexio_comarques.xlsx)."],
["Tres mètodes: «proper» = òptim exacte (programació lineal), el més proper primer; «proporcional» = cada dèficit rep de tots els excedents en proporció; «mixt» (cas central) = transport òptim regularitzat, pes exp(−nivells/1): cada nivell addicional redueix el pes ×0,37."],
["Si Catalunya és deficitària, la part no coberta ve d'un node «importació» (cost 10 nivells); si és excedentària, el sobrant va a «exportació»."],[""],
["LIMITACIONS"],
["1) No hi ha dades públiques per planta de la hidràulica ni de la cogeneració: la hidràulica dels municipis en secret (1.365 GWh) es reparteix per potència, i ≈2,0 TWh fòssils no localitzats van al Baix Camp. La FV i altres renovables (1,7 TWh) es reparteixen segons la producció municipal no eòlica ni hidràulica."],
["2) Repartiment comarcal dels carburants: només població i turismes; la bossa depèn de prendre Tarragona com a referència."],
["3) Factors d'electrificació uniformes per sector. Els gasos de refineria (10,9 TWh, química del Tarragonès) tenen factor 0 perquè la refineria tanca el 2050 (S28); si la química hagués de substituir aquesta calor, el Tarragonès passaria de −9,6 a −18,5 TWh."],
["4) Consum constant 2023: el PROENCAT preveu, en canvi, estalvi i canvis d'activitat."]]

# ------------------------------------------------------------------ AUDIT TABLES
import numpy as np
BUD=pd.read_pickle("gen_budget.pkl"); CAL=pd.read_pickle("calib.pkl"); COG=pd.read_pickle("cog_corr.pkl"); GM=pd.read_pickle("gen_mun.pkl"); IC=pd.read_pickle("icaen23.pkl")
FP=pd.read_pickle("fuel_prov.pkl"); FC=pd.read_pickle("fuel_com.pkl"); PO=pd.read_pickle("pool.pkl")
E=pd.read_pickle("E_mun.pkl"); G=pd.read_pickle("G_mun.pkl"); ES=pd.read_pickle("Esrc.pkl"); GS=pd.read_pickle("Gsrc.pkl")
corr=pd.read_pickle("corrMpisComsAtps.pkl"); corr["m"]=corr["Codi municipi"]//10; corr=corr.set_index("m")
terr=T.drop("Bossa no territorial")
chk=[]
def C_(nom,valor,ref,font,tol=0.01,nota=""):
    d=(valor/ref-1) if ref else np.nan
    chk.append(dict(Comprovació=nom,Model=round(valor,3 if abs(valor)<10 else 1),Referència=round(ref,3 if abs(ref)<10 else 1),Diferència_pct=round(100*d,2),Tolerància_pct=100*tol,Resultat="OK" if abs(d)<=tol else "REVISAR",Font_de_referència=font,Nota=nota))
gross=(GM.nuc+GM.fos+GM.hyd+GM.wind+GM.oth)
C_("Consum d'energia final total (GWh)",T.final_total.sum(),161097.9,"Balanç energètic 2023, fila «Consum d'energia final»")
C_("Consum final d'electricitat (GWh)",T.elec_total.sum(),3461.6*11.63,"Balanç energètic 2023, columna energia elèctrica")
_b=pd.read_pickle("bal2023.pkl"); _c=_b.iloc[5].tolist().index("Gas natural")
C_("Consum final de gas natural, 4 sectors (GWh PCI)",T[["gas_dom","gas_serv","gas_ind","gas_prim"]].sum().sum(),sum(float(_b.iloc[r,_c]) for r in (40,63,64,65))*11.63,"Balanç energètic 2023, gas natural (indústria, serveis, domèstic, primari)",0.01,"El gas de transport (0,5 TWh) va dins dels carburants")
C_("Carburants de carretera, comarques + bossa (GWh)",T.road_cars.sum()+T.road_trucks.sum()+PO.pool_road,(4934.4-19.0)*11.63,"Balanç 2023, carretera menys electricitat",0.01)
C_("Pèrdues de xarxa (GWh)",T.elec_losses.sum(),3579.3,"Balanç elèctric ICAEN 2023")
C_("Població (hab.)",terr["pop"].sum(),8012231,"IDESCAT 2024 (full Pob_ETCA)",0.001)
C_("Generació bruta total 2023 (GWh)",gross.sum(),40830.0,"Balanç elèctric ICAEN 2010-2024")
C_("  nuclear",GM.nuc.sum(),23385.9,"ídem"); C_("  fòssil (cicles+cogeneració+altres)",GM.fos.sum(),6106.4+3379.5+864.0,"ídem")
C_("  hidràulica 2023",GM.hyd.sum(),2235.0,"ídem"); C_("  eòlica",GM.wind.sum(),3142.2,"ídem"); C_("  FV i altres renovables",GM.oth.sum(),1716.9,"ídem")
C_("Pressupost dels municipis en secret (GWh)",BUD.secret_assignat,BUD.secret_implicit,"ICAEN total − suma declarada del dataset municipal",0.001,"Vandellòs nuclear + hidràulica i eòlica secretes + altres + la Pobla de Mafumet + Plana del Vent")
C_("Potència eòlica del registre (MW)",pd.read_pickle("wind_mun.pkl").sum(),1375.8,"ICAEN, potència eòlica 31/12/2023",0.005)
C_("Potència hidràulica identificada (MW)",BUD.hidro_MW_identificats,1821.1,"ICAEN, hidràulica sense bombament",0.08,"Falten ~114 MW de minihidràulica en municipis no identificats; la seva producció queda dins «FV i altres»")
C_("Factor de càrrega hidràulica en secret",BUD.hidro_secret_FC,2235.0/1821.1/8.76,"mitjana catalana 2023",0.05)
C_("Factor de càrrega Plana del Vent (residu)",BUD.plana_del_vent_FC,6106.4/3714.2/8.76,"mitjana dels cicles combinats catalans 2023",0.15,"Contrast de plausibilitat, no dada: ±0,5 TWh d'incertesa al Baix Camp (només balanços A i B)")
C_("Factor de càrrega Ascó (2.060 MW)",BUD.asco_FC,0.80,"plausible amb dues recàrregues el 2023",0.08,"Dada declarada")
C_("Factor de càrrega Vandellòs II (1.087 MW)",BUD.vandellos_FC,0.92,"plausible sense recàrrega el 2023",0.05,"Per diferència: ICAEN nuclear − Ascó")
C_("Hidràulica normalitzada (GWh bruts)",GM.hydN.sum(),4002.9,"Balanç elèctric ICAEN 2010-2024, mitjana 2014-2023",0.001)
# v4.6: aquests quatre valors s'escrivien a mà; ara surten del codi i de les dades que fa servir el model
import re as _re
from _plater import plater
_km=float(_re.search(r"ND\[p\]\*([\d.]+)\*",open(os.path.join(HERE,"03b_fuel_2023.py"),encoding="utf-8").read()).group(1))
_co=pd.read_pickle("cores.pkl").loc[2023]; _cores=_co.loc[["barc","gero","léri","tarr"],["Gasolina 95 I.O.","Gasolina 98 I.O.","Gasóleo A"]].sum().sum()*0.012
_fv,_w=plater(terr.index); _FV=_fv[["FV_edificis","FV_artificial","FV_no_artificial"]].sum().sum(); _WI=_w.Potencia_MW.sum()
C_("Relació km dièsel/gasolina (turismes)",_km,13193/12261,"DGT, Informe km recorridos 2023, taula 12",0.01,"Supòsit de l'estudi Roura confirmat")
C_("CORES carretera 2023 vs Balanç (GWh)",_cores,57166,"Balanç 2023",0.02,"Factor de calibració 1,010")
C_("Generació 2050 neta amb marina (GWh)",T.gen_2050_sense_offshore.sum()+T.g50_offshore_comarcal.sum(),115947.1,"PROENCAT 2050, taula D.7.3",0.01,"Hidràulica pròpia (4.003) en lloc de 4.216 amb bombament")
C_("FV PLATER municipal, assignada a comarques (MW)",_FV,33152.7,"PLATER, objectius 2050",0.005); C_("Eòlica PLATER municipal, assignada a comarques (MW)",_WI,23136.0,"PLATER, objectius 2050",0.005)
C_("Consum electrificat C2 (GWh)",T.C2_equiv_electric.sum(),111393.5,"PROENCAT 2050, demanda global en barres",0.05,"Contrast de plausibilitat dels factors d'electrificació. REVISAR esperat: amb S28 (la refineria tanca) el consum baixa 8,9 TWh; amb la refineria, el model dona 111,4 TWh, igual que el PROENCAT")
for (sn,m),(Fl,o) in res.items():
    if m=="mixt": C_(f"Assignació {sn}: rebut + importat = dèficit (GWh)",o.rebut_comarques.sum()+o.importat.sum(),(-o["balanç"]).clip(lower=0).sum(),"conservació del model",0.001)
CHK=pd.DataFrame(chk)
BUDT=pd.DataFrame({"Concepte":BUD.index,"Valor":BUD.values})
SUP=pd.DataFrame([
 ("S1","Any base 2023; consum constant","—","Decisió J. Ferrer","Estructural"),
 ("S2","Hidràulica normalitzada a la mitjana 2014-2023","4.003 GWh (2023: 2.235)","ICAEN, Balanç elèctric 2010-2024","+1,8 TWh de generació actual; Pirineu i Ebre"),
 ("S3","Gas PCS→PCI","×0,901","Factor estàndard gas natural","Totals calibrats al Balanç: només afecta el repartiment"),
 ("S4","Gas de refineria restat al Tarragonès","254 ktep","Balanç 2023 (sector energètic)","Tarragonès"),
 ("S5","Gas de cogeneració atribuïble a electricitat","E/0,42, terra del 30% del declarat","Derivat del Balanç 2023: gas a generació (19.167 GWh) − cicles al 52%","Mou ~3,2 TWh de gas industrial dels municipis amb cogeneració a les cel·les en secret (Tarragonès sobretot)"),
 ("S6","Electricitat de cogeneració dispersa","0,64 kWh elèctric per kWh de calor recuperada","Ajust propi sobre el dataset municipal","Etiqueta fòssil/renovable; no canvia el total municipal"),
 ("S7","Romanent declarat no eòlic ni hidràulic","62% renovable / 38% no renovable","Tancament amb ICAEN (FV + altres renovables = 1.717 GWh)","Etiqueta; no canvia el total municipal"),
 ("S8","Municipis en secret petits (no eòlics ni hidràulics)","potència × 0,15","Supòsit (FV)","533 GWh"),
 ("S9","La Pobla de Mafumet (cogeneració Repsol, secret)","98,6 MW × 0,70","Supòsit","605 GWh; mateix Tarragonès/Baix Camp"),
 ("S10","Plana del Vent","residu: 1.328 GWh","Tancament amb ICAEN","Baix Camp ±0,5 TWh (A i B)"),
 ("S11","Bombament exclòs","Sallente 446 MW, Tavascan 88 MW","ICAEN: 534 MW d'emmagatzematge","Pallars Jussà i Sobirà"),
 ("S12","Eòlica: factor de capacitat uniforme","2.283 h (3.142 GWh / 1.376 MW)","ICAEN + registre de parcs","Diferències reals entre parcs no recollides"),
 ("S13","Carburants: energia per massa","43,5 MJ/kg per a tots","Estudi Roura","Calibrat al Balanç: només afecta el repartiment gasolina/gasoil (<2%)"),
 ("S14","Turismes dièsel: +8% km i 25% més eficients","1,08 / 1,25","Estudi Roura; km confirmats per DGT (+7,6%)","Amb 1,10: turismes +1,2 TWh, camions −1,2 TWh; bossa sense canvis"),
 ("S15","Tota la gasolina és de turismes","—","Estudi Roura","Ignora motos i furgonetes de gasolina (~1 TWh)"),
 ("S16","Camions repartits per població; referència Tarragona per a l'excés","—","Estudi Roura","Principal incertesa territorial dels carburants"),
 ("S17","Estructura provincial CORES","mitjana 2021-2025 sobre totals 2023","Validat J. Ferrer","Bossa de carretera 9,1 TWh (6,7 amb 2023 pur; 11,2 amb 2024)"),
 ("S18","Parc de turismes i població","2024","IDESCAT / OTLE","<1%"),
 ("S19","Combustibles domèstics sense xarxa","demanda de calor per càpita uniforme − gas domèstic","Supòsit propi","No recull diferències climàtiques"),
 ("S20","Electricitat de transport en secret","221 GWh de vehicle elèctric per població (totes les comarques); 503 GWh de tracció ferroviària per població entre les 29 comarques amb ferrocarril electrificat","Balanç 2023 (carretera/ferrocarril); llista de comarques d'elaboració pròpia, sense font documental: PENDENT DE VALIDAR","Sense ferrocarril electrificat: Alt Urgell, Alta Ribagorça, Aran, Baix Empordà, Berguedà, Garrotxa, Lluçanès, Moianès, Noguera, Pallars Jussà, Pallars Sobirà, Pla de l'Estany, Solsonès, Terra Alta"),
 ("S21","Renovables tèrmiques directes fora del dèficit","7,9 TWh","Validat J. Ferrer","B i C1"),
 ("S22","Producció 2050 per tecnologia","PROENCAT taula 5.8 sobre MW municipals PLATER","PROENCAT / PLATER","—"),
 ("S23","Eòlica marina","13.358 GWh; Alt Empordà o bossa","PROENCAT; validat J. Ferrer","Dues versions"),
 ("S24","Factors d'electrificació","0,30 calor domèstica/serveis i turismes; 0,45 camions; 0,75 indústria (gasos de refineria 0, S28); 0,40 primari; 2,0 aviació/navegació","Supòsits propis validats per J. Ferrer; contrast amb PROENCAT","C2"),
 ("S25","Pèrdues de xarxa","8,9% del consum elèctric","Balanç 2023","A, B, C1 i C2 (B i C1 des de la v4.2)"),
 ("S26","Assignació: τ = 1 nivell; bossa per quota proporcional; importació a 10 nivells","—","Validat J. Ferrer","Pestanyes Assig/Fluxos"),
 ("S27","Refineria de Tarragona: part dels productes petrolífers consumits a Catalunya que hi surten","sortida sense gasos de refineria ni nafta / (sortida + importacions netes de productes sense nafta); gasos de refineria sencers","Balanç energètic 2023, transformació i saldo d'importació","Només lectura B «on es transforma» (Tarragonès)"),
 ("S28","C2: la refineria de Tarragona tanca","factor d'electrificació dels gasos de refineria = 0 (10,9 TWh que avui crema la química del Tarragonès desapareixen)","Decisió J. Ferrer 25/11/2026","Tarragonès C2 −18,5 → −9,6 TWh; si la química hagués de substituir aquesta calor, tornaria a −18,5"),
 ("S29","Juneda: gas de serveis = cogeneració de purins","fòssil generat (133,8 GWh)/0,42 fora del consum final; la resta (202 GWh PCS) a calor industrial","Historial municipal 2013-2024; ICAEN inclou l'assecatge de purins a «altres no renovables»; decisió J. Ferrer 27/12/2026","Garrigues 46,0 → 36,2 MWh/hab; gas de serveis de la resta de comarques sense rebaixa del 10%; totals catalans iguals"),
],columns=["Id","Supòsit","Valor","Origen","Impacte / sensibilitat"])
FON=pd.DataFrame([
 ("BALANC-ANUAL-1990-2023.xlsx","ICAEN, Balanç energètic de Catalunya","2023","Totals de consum final per sector i font; pèrdues; sector energètic","00_extract, 02_cons, 03b, 04_bal"),
 ("Balanc-2010-2024.xlsx","ICAEN, Balanç d'energia elèctrica","2010-2024","Generació 2023 per tecnologia; mitjana hidràulica; potències","01_gen"),
 ("Balanç PLATER demanda Total E municipis.xlsx · fulls ELECTRICITAT i GAS","ICAEN, consum municipal per sectors","2013-2024 (s'usa 2023; 2020-22 i 2024 per a secrets)","Repartiment municipal d'electricitat i gas","02_cons"),
 ("ídem · full Carburants","CORES, consums per província","1997-2026 (2021-2025)","Carburants per província","03a, 03b"),
 ("ídem · fulls FV_MUN PLATER i Eolica_Municipal_PLATER","PLATER, annexos d'objectius municipals","2050","MW 2050 per municipi","04_bal"),
 ("ídem · fulls Pob_ETCA Com i corrMpisComsAtps","IDESCAT","2024","Població; correspondència municipi-comarca","tots"),
 ("ConsumCombustiblesComarques (1).xlsx i .docx","Pere Roura, estudi de carburants per comarca","2024","Claus comarcals de turismes i camions; mètode","03a"),
 ("export.cvs","Generalitat, Producció d'energia elèctrica. Dades agregades (nex3-7nnw)","2010-2023 (s'usa 2023)","Producció i potència per municipi","01_gen"),
 ("windfarmsincatalonia.json","Generalitat, Parcs eòlics a Catalunya (dh5g-4nit)","nov. 2026","Ubicació dels aerogeneradors en servei","00_extract, 01_gen"),
 ("20230512_Proencat-2050_web_Acc.pdf","PROENCAT 2050","2050","Producció 2050 per tecnologia (taula 5.8); contrast de demanda","04_bal"),
 ("20260325-document-pla.pdf","PLATER, document del pla","2050","Objectius totals; criteri «inclou l'existent»","04_bal"),
 ("nivells_connexio_comarques.xlsx","Elaboració pròpia validada (6/11/2026)","mapa 2025","Nivells de connexió entre comarques","05_alloc"),
 ("Informe_KM_Recorridos_2023.pdf (web DGT)","DGT","2023","Contrast km dièsel/gasolina","auditoria"),
 ("No usats: solarplantsincatalonia.json, parcesolicsservei.json, REE, indicadors mensuals, Global Wind Atlas, horitzons, línies d'evacuació, CSV de consum (duplicats)","—","—","—","—"),
],columns=["Fitxer (carpeta Info Renovem-nos)","Font","Any","Ús","Script"])
VEH=FP.rename(index={"barc":"Barcelona","gero":"Girona","léri":"Lleida","tarr":"Tarragona"}).rename(columns={"EG":"Gasolina (turismes)","ED":"Gasoil turismes","EC":"Gasoil A resta («camions»)","cars":"Turismes total","trucks_loc":"Camions territorials","cars_loc":"Turismes territorials","pool_camions":"Bossa: camions de pas","pool_turismes":"Bossa: turisme de combustible"})
VEH.loc["CATALUNYA"]=VEH.sum()
try:
    FPs=pd.read_pickle("fuel_prov_sens.pkl"); VEH["Sensibilitat eficiència 1,10: turismes total"]=list(FPs.cars.values)+[FPs.cars.sum()]; VEH["Sensibilitat 1,10: bossa total"]=list((FPs.pool_camions+FPs.pool_turismes).values)+[(FPs.pool_camions+FPs.pool_turismes).sum()]
except Exception as e: print("no sens",e)
VC=FC[["prov","pop","turismes","cars23","trucks23","gB23","gC23"]].rename(columns={"prov":"Província","pop":"Població","turismes":"Turismes (parc)","cars23":"Turismes GWh","trucks23":"Camions GWh","gB23":"Clau gasoil B","gC23":"Clau gasoil C"})
VC["Turismes MWh/turisme"]=VC["Turismes GWh"]/VC["Turismes (parc)"]*1000; VC["Camions MWh/hab"]=VC["Camions GWh"]/VC["Població"]*1000
GMo=GM[["nom","com","n","MW","GWh","windMW","hydro","windlike","nuc","fos","cogE","nr_unid","hyd","hydN","wind","oth"]].copy()
GMo.insert(5,"declarat",GM.GWh.notna()); GMo=GMo.rename(columns={"nom":"Municipi","com":"Comarca","n":"Instal·lacions","MW":"Potència MW (dataset)","GWh":"Producció declarada GWh","declarat":"Dada declarada","windMW":"Eòlica MW (registre)","hydro":"Classificat hidràulic","windlike":"Seu registral eòlica","nuc":"Nuclear","fos":"Fòssil total","cogE":"  cogeneració identificada","nr_unid":"  no renovable sense calor","hyd":"Hidràulica 2023","hydN":"Hidràulica normalitzada","wind":"Eòlica","oth":"FV i altres ren."})
CM=pd.concat([E.add_prefix("elec_"),ES.add_prefix("origen_elec_"),G.add_prefix("gasPCI_"),GS.add_prefix("origen_gas_")],axis=1)
CM.insert(0,"Comarca",corr["Nom comarca"].reindex(CM.index)); CM.insert(0,"Municipi",corr["Nom municipi"].reindex(CM.index))
print(CHK[["Comprovació","Model","Referència","Diferència_pct","Resultat"]].to_string())
with pd.ExcelWriter(OUT,engine="openpyxl") as w:
    pd.DataFrame(leg).to_excel(w,sheet_name="Llegenda",index=False,header=False)
    r(B).to_excel(w,sheet_name="Balanços")
    r(T[cons]).to_excel(w,sheet_name="Consum detall")
    r(T[gen]).to_excel(w,sheet_name="Generació actual")
    r(T[g50]).to_excel(w,sheet_name="Generació 2050")
    CHK.to_excel(w,sheet_name="Auditoria",index=False)
    SUP.to_excel(w,sheet_name="Supòsits",index=False); FON.to_excel(w,sheet_name="Fonts",index=False)
    CAL.round(3).to_excel(w,sheet_name="Calibració consum",index=False)
    pd.DataFrame({"Concepte":COG.index,"Valor":COG.values}).round(1).to_excel(w,sheet_name="Calibració consum",index=False,startrow=len(CAL)+3)
    BUDT.round(3).to_excel(w,sheet_name="Pressupost generació",index=False)
    VEH.round(1).to_excel(w,sheet_name="Vehicles"); VC.round(2).to_excel(w,sheet_name="Vehicles",startrow=len(VEH)+3)
    GMo.round(3).to_excel(w,sheet_name="Generació municipal"); CM.round(3).to_excel(w,sheet_name="Consum municipal")
    S.round(2).to_excel(w,sheet_name="Assignació resum",index=False)
    for sn,short in [("A","A"),("C1 marina comarcal","C1"),("C2 marina comarcal","C2 comarcal"),("C2 marina a bossa","C2 bossa")]:
        o=res[(sn,"mixt")][1].copy()
        o["nivell_mitja_rebut (proper)"]=res[(sn,"proper")][1]["nivell_mitja_rebut"]; o["nivell_mitja_rebut (proporcional)"]=res[(sn,"proporcional")][1]["nivell_mitja_rebut"]
        o.round(3).to_excel(w,sheet_name=f"Assig {short} (mixt)")
    for m in ["mixt","proper"]:
        res[("C2 marina comarcal",m)][0].round(1).to_excel(w,sheet_name=f"Fluxos C2 comarcal {m}")
    res[("A","mixt")][0].round(1).to_excel(w,sheet_name="Fluxos A mixt")
    for ws in w.book.worksheets:
        ws.column_dimensions["A"].width=170 if ws.title=="Llegenda" else (60 if ws.title in ("Auditoria","Fonts") else 24)
        if ws.title!="Llegenda":
            for col in list(ws.columns)[1:]: ws.column_dimensions[col[0].column_letter].width=15
            ws.freeze_panes="B2"
print("written")
