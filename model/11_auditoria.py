"""11 · Dades de l'espai d'auditoria → docs/auditoria/dades.json i codi.json.
Ho treu tot de l'Excel publicat i de la memòria cau de la cadena (00–08); no calcula res de nou: la pàgina refà els càlculs."""
import os, json, glob
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE, ".."))
import pandas as pd, numpy as np, openpyxl
C=os.path.join(HERE,"cache"); O=os.path.join(ROOT,"docs","auditoria"); os.makedirs(O,exist_ok=True)
pk=lambda n: pd.read_pickle(os.path.join(C,n))
W=openpyxl.load_workbook(os.path.join(ROOT,"dades","balanc_comarcal_2023.xlsx"),data_only=True)
def rows(n): return [list(r) for r in W[n].iter_rows(values_only=True)]
r4=lambda x: None if x is None or (isinstance(x,float) and np.isnan(x)) else (round(float(x),4) if isinstance(x,(int,float,np.floating,np.integer)) and not isinstance(x,bool) else x)
T=pk("balanc_v4.pkl"); P="Bossa no territorial"; coms=[c for c in T.index if c!=P]
D={"coms":coms,"pool":P}
D["cols"]=list(T.columns); D["T"]={c:[r4(x) for x in T.loc[c]] for c in T.index}
D["fac"]={k:float(v) for k,v in pk("fac_v2.pkl").items()}
D["loss"]=float(T.elec_losses.sum()/T.elec_total.sum())
# publicat (Excel)
B=rows("Balanços"); D["pub"]={"cols":B[0][1:],"rows":{r[0]:r[1:] for r in B[1:] if r[0]}}
# municipis: consum
m=rows("Consum municipal"); h=m[0]; ix={k:i for i,k in enumerate(h)}
V=["elec_dom","elec_serv","elec_ind","elec_prim","elec_transp","gasPCI_dom","gasPCI_serv","gasPCI_ind","gasPCI_prim"]
code={"declarat":"d","historic":"h","residual":"r",None:"-"}
for r in m[1:]:
    for v in V: code.setdefault(r[ix["origen_"+v.replace("PCI","")]],str(r[ix["origen_"+v.replace("PCI","")]]))
D["mc"]={"v":V,"rows":[[str(r[0]).zfill(5),r[1],coms.index(r[2]) if r[2] in coms else -1]+[None if r[ix[v]] is None else round(float(r[ix[v]]),3) for v in V]+["".join(code[r[ix["origen_"+v.replace("PCI","")]]][0] for v in V)] for r in m[1:] if r[1]]}
print("orígens:",code)
# municipis: generació
g=rows("Generació municipal"); D["mg"]={"cols":g[0][3:],"rows":[[str(r[0]).zfill(5),r[1],coms.index(r[2]) if r[2] in coms else -1]+[(1 if x is True else 0 if x is False else None if x is None else round(float(x),3) if isinstance(x,(int,float)) else x) for x in r[3:]] for r in g[1:] if r[1]]}
import re
def nrm(x):
    x=re.sub(r"\s+"," ",str(x).strip().lower()).replace("_",""); x=re.sub(r"^(els|les|el|la|l')\s*","",x); x=re.sub(r"\bd ","del ",x)
    return {"ametl del vallès":"ametlla del vallès","port de selva":"port de la selva"}.get(x,x)
# municipis: potència 2050 (PLATER)
import sys; sys.path.insert(0,HERE); _cwd=os.getcwd(); os.chdir(C)
from _plater import plater
fv,w=plater(coms); os.chdir(_cwd)
fv["k"]=fv.Municipi.map(nrm); w["k"]=w.Municipi.map(nrm); fv=fv.set_index("k"); w=w.set_index("k")
print("PLATER sense parella:",sorted(set(fv.index)^set(w.index)))
D["mp"]=[]
for k in sorted(set(fv.index)|set(w.index)):
    a=fv.loc[k] if k in fv.index else None; b=w.loc[k] if k in w.index else None
    com=(a if a is not None else b).com
    D["mp"].append([b.Municipi if b is not None else a.Municipi, coms.index(com)]+[round(float(x),3) for x in ([a.FV_edificis,a.FV_artificial,a.FV_no_artificial] if a is not None else [0,0,0])]+[round(float(b.Potencia_MW),3) if b is not None else 0, 1 if a is not None else 0])   # últim camp: surt al full solar
D["pro"]=dict(teul=15599.3,altres=3674.5,terra=32690.9,eol=46710.6,marina=13357.8,cogren=685.4,biogas=350.9,csp=187.4); D["net50"]=1-1525.8/117472.9
for k,n in dict(calib="Calibració consum",press="Pressupost generació",veh="Vehicles",resum="Assignació resum",checks="Auditoria",sup="Supòsits",fonts="Fonts",lleg="Llegenda").items():
    D[k]=[[r4(x) for x in r] for r in rows(n) if any(x is not None for x in r)]
L=pd.read_excel(os.path.join(ROOT,"dades","nivells_connexio_comarques.xlsx"),sheet_name="Nivells",index_col=0).loc[coms,coms].fillna(0)
D["niv"]=[[int(x) for x in r] for r in L.values]
res,_=pk("alloc_v4.pkl"); F,_o=res[("C2 marina comarcal","mixt")]
D["flux"]=[[coms.index(a),coms.index(b),round(float(F.loc[a,b]),3)] for a in F.index for b in F.columns if F.loc[a,b]>0.0005]
# comprovació de xifres de la pàgina
md=open(os.path.join(ROOT,"comprovacio","README.md"),encoding="utf-8").read()
D["xifres"]=[]
for sec in md.split("\n## ")[1:]:
    L_=[[c.strip() for c in l.strip().strip("|").split("|")] for l in sec.split("\n") if l.startswith("|") and "---" not in l]
    if L_: D["xifres"].append([sec.split("\n")[0],L_])
json.dump(D,open(os.path.join(O,"dades.json"),"w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
S=[f for f in sorted(glob.glob(os.path.join(HERE,"*.py"))) if os.path.basename(f)[:2] in("_p","00","01","02","03","04","05","06","07","08","09","10","11")]
json.dump([{"n":os.path.basename(f),"t":open(f,encoding="utf-8").read()} for f in S],open(os.path.join(O,"codi.json"),"w",encoding="utf-8"),ensure_ascii=False)
for f in("dades.json","codi.json"): print(f,os.path.getsize(os.path.join(O,f))//1024,"KB")
# les mateixes dades en CSV (punt i coma, coma decimal) → dades/csv
import csv
K=os.path.join(ROOT,"dades","csv"); os.makedirs(K,exist_ok=True)
def out(n,R):
    with open(os.path.join(K,n+".csv"),"w",encoding="utf-8-sig",newline="") as f:
        csv.writer(f,delimiter=";").writerows([[("" if x is None else str(x).replace(".",",") if isinstance(x,float) else x) for x in r] for r in R])
O_={"d":"declarat","h":"estimat (sèrie històrica)","r":"estimat (clau de repartiment)","-":""}; cn=lambda i: coms[i] if i>=0 else ""
out("comarques",[["comarca"]+D["cols"]]+[[c]+v for c,v in D["T"].items()])
out("municipis_consum_2023",[["codi","municipi","comarca"]+[x for v in V for x in (v+"_GWh","origen_"+v)]]+[[r[0],r[1],cn(r[2])]+[x for j in range(9) for x in (r[3+j],O_[r[12][j]])] for r in D["mc"]["rows"]])
out("municipis_generacio_2023",[["codi","municipi","comarca"]+[c.strip() for c in D["mg"]["cols"]]]+[[r[0],r[1],cn(r[2])]+r[3:] for r in D["mg"]["rows"]])
out("municipis_plater_2050_MW",[["municipi","comarca","solar_teulades","solar_sol_artificialitzat","solar_sol_agrari_natural","eolica"]]+[[r[0],cn(r[1])]+r[2:6] for r in D["mp"]])
out("fluxos_2050",[["origen","desti","GWh","fronteres"]]+[[coms[a],coms[b],v,D["niv"][a][b]] for a,b,v in D["flux"]])
out("suposits",D["sup"]); out("comprovacions",D["checks"])
print("dades/csv:",len(os.listdir(K)),"fitxers")
