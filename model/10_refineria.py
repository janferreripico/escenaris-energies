"""Especial «Què passa si tanca la refineria?»: productes de la refineria (ICAEN 2023) i repartiment C2 si la química
ha de substituir els gasos de refineria amb electricitat (factor 0,75). Sortida: ../mapa/intermedis/refineria.json."""
import json, os, re, sys
from _paths import *
ICAEN = DATA + "BALANC-ANUAL-1990-2023.xlsx"
import pandas as pd, numpy as np, openpyxl
src = open(os.path.join(HERE, "05_alloc.py"), encoding="utf-8").read()
exec(src[:src.index("SC={")])                       # run(), T, L, coms
LOSS = float(re.search(r"LOSS\s*=\s*\.?(\d*\.?\d+)", open(os.path.join(HERE, "08_narrativa.py")).read()).group(0).split("=")[1])
col = "C2_elec_2050_off_comarcal"
F0, o0, s0 = run(T[col], "mixt")
old = pd.read_pickle("alloc_v4.pkl")[0][("C2 marina comarcal", "mixt")][0]
err = float((F0 - old.reindex_like(F0)).abs().max().max())
extra = T.loc["Tarragonès", "refgas_ind"] * .75 * (1 + LOSS)
b2 = T[col].copy(); b2["Tarragonès"] -= extra
F2, o2, s2 = run(b2, "mixt")
print("LOSS", LOSS, "err base", err, "extra", round(extra), "Tarragonès", round(b2["Tarragonès"]))
for n, s in (("tanca", s0), ("substitueix", s2)): print(n, {k: round(float(v), 1) for k, v in s.items()})
w = openpyxl.load_workbook(ICAEN, read_only=True, data_only=True)["2023"]
R = [list(r) for r in w.iter_rows(values_only=True)]
hd = next(r for r in R if "TOTAL" in r); K = .01163
rows = [r for r in R if r[1] == "Refineries i indústria petroquímica"]
names = [" ".join(str(x).split()) for x in hd]
i0, i1 = names.index("Petroli cru i productes intermedis"), next(i for i, n in enumerate(names) if i > 9 and n.startswith("Gas natural"))
def line(lab, k=0):
    r = [r for r in R if any(isinstance(x, str) and x.strip().startswith(lab) for x in r[:4])][k]
    return {names[i]: round((r[i] or 0) * K, 2) for i in range(5, i1)}
out = dict(extra=round(extra, 1), bal2={c: round(float(b2[c]), 1) for c in b2.index}, f2=[[a, b, round(float(F2.loc[a, b]), 1)] for a in F2.index for b in F2.columns if F2.loc[a, b] >= 1],
  p2={c: [round(float(o2.loc[c, k]) if pd.notna(o2.loc[c, k]) else 0, 1) for k in ("rebut_comarques", "importat", "cedit_comarques", "cedit_bossa", "exportat")] for c in coms},
  s2={k: round(float(v), 2) for k, v in s2.items()}, entra={names[i]: round((rows[0][i] or 0) * K, 2) for i in range(5, i1)}, surt={names[i]: round((rows[1][i] or 0) * K, 2) for i in range(5, i1)},
  imp=line("Saldo importació"), bunk=line("Búnkers"), avi=line("Aviació internacional"), noen=line("Consums no energètics"), fin=line("Consum d'energia final", 1), quim=line("Químic"))
json.dump(out, open(os.path.join(ROOT, "mapa", "intermedis", "refineria.json"), "w", encoding="utf-8"), ensure_ascii=False)
for k in ("entra", "surt", "imp", "bunk", "avi", "noen", "fin", "quim"): print(k, {a: b for a, b in out[k].items() if abs(b) > .05})
print(b2[coms].sort_values().head(4).round(0).to_dict(), F2["Tarragonès"].sort_values(ascending=False).head(8).round(0).to_dict())
print("base", F0["Tarragonès"].sort_values(ascending=False).head(8).round(0).to_dict())
