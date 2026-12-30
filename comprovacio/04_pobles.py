"""Pes del municipi més gran de cada comarca (el que gasta més electricitat a les llars) dins de la seva comarca:
electricitat de les llars el 2023 i generació eòlica i solar terrestre del 2050 (MW del PLATER, amb la producció del PROENCAT de cada tecnologia).
Fora de l'àrea metropolitana. No inclou la hidràulica, les altres renovables ni l'eòlica marina."""
import os, re, unicodedata, pandas as pd
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dades", "csv")
R = lambda f: pd.read_csv(os.path.join(D, f), sep=";", decimal=",", encoding="utf-8-sig")
def nom(s):
    s = unicodedata.normalize("NFKD", str(s).replace("’", "'")).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"^(.*), (el|la|els|les|l'|es)$", r"\2 \1", s); s = re.sub(r"^(el|la|els|les|es) |^l'", "", s)
    s = re.sub(r"[^a-z]", "", s); return {"pilesdegaia": "piles"}.get(s, s)
c, p = R("municipis_consum_2023.csv"), R("municipis_plater_2050_MW.csv")
PROD = dict(solar_teulades=15599.3, solar_sol_artificialitzat=3674.5, solar_sol_agrari_natural=32690.9, eolica=46710.6)  # GWh, PROENCAT, taula 5.8
p["g"] = sum(p[k] / p[k].sum() * v for k, v in PROD.items())
for d in (c, p): d["k"] = d.municipi.map(nom)
m = c.merge(p[["k", "comarca", "g"]], on=["k", "comarca"], how="outer")
assert len(m) == len(c) == len(p) == 947 and m.g.notna().all() and m.municipi.notna().all()
m["d"] = m.elec_dom_GWh.fillna(0)
q = m[~m.comarca.isin(["Barcelonès", "Vallès Occidental", "Vallès Oriental", "Baix Llobregat", "Maresme"])]
a, t = q.loc[q.groupby("comarca").d.idxmax()].set_index("comarca"), q.groupby("comarca")[["d", "g"]].sum()
o = pd.DataFrame({"municipi": a.municipi, "llars": a.d / t.d * 100, "generacio": a.g / t.g * 100, "GWh": a.d}).sort_values("GWh", ascending=False)
print("Totes juntes (%d comarques): llars %.1f%%, vent i sol %.1f%%" % (len(o), a.d.sum() / q.d.sum() * 100, a.g.sum() / q.g.sum() * 100))
print("Pes en el consum més gran que en la generació:", (o.llars > o.generacio).sum(), "de", len(o), "| excepcions:", o[o.llars <= o.generacio].municipi.tolist())
print(o.head(5).round(1).to_string())
