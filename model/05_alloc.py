from _paths import *
import pandas as pd, numpy as np, os
from scipy.optimize import linprog
T=pd.read_pickle("balanc_v4.pkl")
D=os.path.join(ROOT,"dades")+os.sep
L=pd.read_excel(D+"nivells_connexio_comarques.xlsx",sheet_name="Nivells",index_col=0)
coms=[c for c in T.index if c!="Bossa no territorial"]
L=L.loc[coms,coms].fillna(0).astype(float)
IMP=10.0; TAU=1.0
def run(bal,method):
    b=bal.copy(); pool=b.get("Bossa no territorial",0.0); b=b[coms]
    S=b.clip(lower=0); Dm=(-b).clip(lower=0)
    # non-territorial pool: proportional levy on every surplus (or credit to every deficit if pool has surplus)
    levy=0.0
    if pool<0 and S.sum()>0:
        levy=min(-pool,S.sum()); S=S*(1-levy/S.sum())
    elif pool>0 and Dm.sum()>0:
        cr=min(pool,Dm.sum()); Dm=Dm*(1-cr/Dm.sum())
    pool_unmet=max(-pool-levy,0)
    si=[c for c in coms if S[c]>1e-9]; dj=[c for c in coms if Dm[c]>1e-9]
    s=S[si].values; d=Dm[dj].values
    tot_s,tot_d=s.sum(),d.sum()
    # dummy import (supply) and export (demand)
    s2=np.append(s,max(tot_d-tot_s,0)); d2=np.append(d,max(tot_s-tot_d,0))
    Cst=np.zeros((len(s2),len(d2))); Cst[:len(s),:len(d)]=L.loc[si,dj].values; Cst[len(s),:len(d)]=IMP; Cst[:,len(d)]=0; 
    if method=="proper":
        n,m=Cst.shape; A=[];bb=[]
        Aeq=np.zeros((n+m,n*m))
        for i in range(n): Aeq[i,i*m:(i+1)*m]=1
        for j in range(m): Aeq[n+j,j::m]=1
        r=linprog(Cst.ravel(),A_eq=Aeq,b_eq=np.concatenate([s2,d2]),bounds=(0,None),method="highs")
        X=r.x.reshape(n,m)
    elif method=="proporcional":
        X=np.outer(s2,d2)/max(s2.sum(),1e-12)
        # no import while surplus exported: fix corner (import only net shortfall) -> outer product of balanced margins already does that except dummy-dummy cell
        X[len(s),len(d)]=0
        X[:len(s),:len(d)]=np.outer(s,d)/max(tot_s,tot_d)
        X[len(s),:len(d)]=d-X[:len(s),:len(d)].sum(axis=0); X[:len(s),len(d)]=s-X[:len(s),:len(d)].sum(axis=1)
    else:  # mixed: entropic optimal transport (Sinkhorn), kernel exp(-levels/TAU)
        Kk=np.exp(-Cst/TAU); u=np.ones(len(s2)); vv=np.ones(len(d2))
        ok_s=s2>1e-12; ok_d=d2>1e-12
        for _ in range(5000):
            u=np.where(ok_s,s2/np.maximum(Kk@vv,1e-300),0); vv=np.where(ok_d,d2/np.maximum(Kk.T@u,1e-300),0)
        X=u[:,None]*Kk*vv[None,:]
    Fl=pd.DataFrame(X[:len(s),:len(d)],index=si,columns=dj)
    imp=pd.Series(X[len(s),:len(d)],index=dj); exp=pd.Series(X[:len(s),len(d)],index=si)
    lv=L.loc[si,dj]
    rec=Fl.sum(); 
    out=pd.DataFrame(index=coms)
    out["balanç"]=b; out["rebut_comarques"]=rec.reindex(coms); out["importat"]=imp.reindex(coms)
    out["nivell_mitja_rebut"]=((Fl*lv).sum()/rec.replace(0,np.nan)).reindex(coms)
    for k in (1,2,3): out[f"%cobert_fins_nivell_{k}"]=((Fl*(lv<=k)).sum()/Dm[dj]).reindex(coms)
    out["cedit_comarques"]=Fl.sum(axis=1).reindex(coms); out["cedit_bossa"]=(b.clip(lower=0)-S).reindex(coms)
    out["exportat"]=exp.reindex(coms)
    out["nivell_mitja_cedit"]=((Fl*lv).sum(axis=1)/Fl.sum(axis=1).replace(0,np.nan)).reindex(coms)
    summ=dict(excedent=b.clip(lower=0).sum(),deficit=(-b).clip(lower=0).sum(),bossa=pool,bossa_coberta=levy,bossa_no_coberta=pool_unmet,
              transvasat=Fl.values.sum(),importat=imp.sum(),exportat=exp.sum(),nivell_mitja=(Fl*lv).values.sum()/max(Fl.values.sum(),1e-9),
              GWh_x_nivell=(Fl*lv).values.sum())
    return Fl,out,summ
SC={"A":"A_elec_actual","A combustible importat":"A_elec_actual_ren","B":"B_final_actual","B combustible importat":"B_final_actual_ren","B on es transforma":"B_final_actual_transf","C1 marina comarcal":"C1_final_2050_off_comarcal","C2 marina comarcal":"C2_elec_2050_off_comarcal","C2 marina a bossa":"C2_elec_2050_off_pool"}
res={}; rows=[]
for sn,col in SC.items():
    for m in ["proper","mixt","proporcional"]:
        Fl,out,summ=run(T[col],m); res[(sn,m)]=(Fl,out); rows.append(dict(escenari=sn,metode=m,**summ))
S=pd.DataFrame(rows); pd.to_pickle((res,S),"alloc_v4.pkl")
pd.set_option("display.width",250); print(S.round(1).to_string())
Fl,out=res[("C2 marina comarcal","mixt")]
print(out[out["balanç"]<0].sort_values("balanç")[["balanç","rebut_comarques","importat","nivell_mitja_rebut","%cobert_fins_nivell_1","%cobert_fins_nivell_2","%cobert_fins_nivell_3"]].round(2).to_string())
print(Fl["Barcelonès"].sort_values(ascending=False).head(8).round(0).to_dict()); print(Fl["Tarragonès"].sort_values(ascending=False).head(8).round(0).to_dict())
print(Fl.loc["Alt Empordà"].sort_values(ascending=False).head(8).round(0).to_dict())
