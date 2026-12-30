"""08 · Dades de l'eina narrativa (fase 1, 27/12/2026).
Llegeix l'Excel de 06 (v4.7), la població ETCA 2024 (Idescat) i l'adjacència comarcal validada,
i escriu ../mapa/intermedis/narrativa.json: per càpita, balanços, cascada C2 (fluxos origen→destí
i fluxos encaminats per límits comarcals), Sankey d'avui (hidràulica normalitzada) i del 2050,
plantes, auditoria i supòsits. No modifica cap valor del model."""
from _paths import *
import json, re, collections, openpyxl, pandas as pd

XL = os.path.join(ROOT, "dades", "balanc_comarcal_2023.xlsx")
OUTDIR = os.path.join(ROOT, "mapa", "intermedis"); os.makedirs(OUTDIR, exist_ok=True)
wb = openpyxl.load_workbook(XL, data_only=True)

def sheet(name):
    rows = list(wb[name].iter_rows(values_only=True))
    df = pd.DataFrame(rows[1:], columns=["k"] + list(rows[0][1:]))
    return df[df.k.notna()].set_index("k").apply(pd.to_numeric, errors="coerce")

B = sheet("Balanços"); C = sheet("Consum detall"); A = sheet("Assig C2 comarcal (mixt)")
FL = sheet("Fluxos C2 comarcal mixt"); G0 = sheet("Generació actual"); G50 = sheet("Generació 2050")
POOL = "Bossa no territorial"
coms = [c for c in B.index if c not in ("CATALUNYA", POOL)]
assert len(coms) == 43
etca = pd.read_csv(os.path.join(ROOT, "dades", "etca_2024.csv"), index_col=0)
assert (etca.resident.reindex(coms) == B.loc[coms, "Població 2024"]).all()

# ---------- adjacency and shortest paths
adj = {}
for m in re.finditer(r"\*\*(.+?)\*\* \(\d+\): (.+)", open(os.path.join(ROOT, "dades", "adjacencia_comarcal.md"), encoding="utf-8").read()):
    adj[m.group(1)] = [x.strip() for x in m.group(2).split(",")]
assert set(adj) == set(coms)
def bfs(s):
    d = {s: 0}; q = collections.deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d: d[v] = d[u] + 1; q.append(v)
    return d
DIST = {s: bfs(s) for s in coms}
OG = json.load(open(os.path.join(ROOT, "mapa", "og.json"), encoding="utf-8"))
def route(a, b):
    """Shortest path in borders; ties broken by the neighbour closest (centroid) to the target."""
    path = [a]
    while path[-1] != b:
        u = path[-1]; bx, by = OG["c"][b]
        nxt = [v for v in adj[u] if DIST[v][b] == DIST[u][b] - 1]
        nxt.sort(key=lambda v: (OG["c"][v][0] - bx) ** 2 + (OG["c"][v][1] - by) ** 2)
        path.append(nxt[0])
    return path

# ---------- per comarca
f = lambda cols: C.loc[coms, cols].sum(axis=1)
ind = f(["elec_ind", "gas_ind", "fos_ind", "dren_ind", "refgas_ind"])
cons = B.loc[coms, "Consum energia final (GWh)"]
pop = B.loc[coms, "Població 2024"]
c2c = B.loc[coms, "Consum equivalent electrificat, amb pèrdues (GWh)"]
g50 = B.loc[coms, "Gen. 2050 neta sense eòlica marina"] + B.loc[coms, "Eòlica marina 2050 – versió comarcal"]
c2 = B.loc[coms, "C2 · Electrificat vs 2050 (marina comarcal)"]
selfs = pd.concat([c2c, g50], axis=1).min(axis=1)
mean_pc = cons.sum() / pop.sum() * 1000
rec = {}
for c in coms:
    a = A.loc[c]
    if c2[c] < 0: pos = "rep"
    else: pos = "prop" if a["nivell_mitja_cedit"] <= 2.5 else "lluny"
    rec[c] = dict(
        p=int(pop[c]), e=int(etca.loc[c, "etca"]), c=round(cons[c], 1), ind=round(ind[c], 1),
        B=round(B.loc[c, "B · Energia final neta actual"], 1),
        Bt=round(B.loc[c, "B · on es transforma (centrals + refineria)"], 1),
        Bo=round(B.loc[c, "B · només renovable (urani i gas importats)"], 1),
        c2c=round(c2c[c], 1), g50=round(g50[c], 1), C2=round(c2[c], 1), self=round(selfs[c], 1),
        rebut=round(0 if pd.isna(a["rebut_comarques"]) else a["rebut_comarques"], 1),
        ced=round(0 if pd.isna(a["cedit_comarques"]) else a["cedit_comarques"], 1),
        bos=round(0 if pd.isna(a["cedit_bossa"]) else a["cedit_bossa"], 1),
        exp=round(0 if pd.isna(a["exportat"]) else a["exportat"], 1), pos=pos)

# ---------- flows C2 (mixt): origin→destination and routed over borders
flows = []
for o in FL.index:
    if o not in coms: continue
    for d in FL.columns:
        v = FL.loc[o, d]
        if pd.notna(v) and v > 0.05: flows.append([o, d, round(float(v), 1), DIST[o][d]])
edge = collections.defaultdict(float)
for o, d, v, _ in flows:
    p = route(o, d)
    for u, w in zip(p, p[1:]): edge[(u, w)] += v
edges = [[u, w, round(v, 1)] for (u, w), v in sorted(edge.items(), key=lambda x: -x[1])]
T = sum(v for _, _, v, _ in flows)
recv = collections.Counter();
for o, d, v, _ in flows: recv[d] += v
METRO = ["Vallès Occidental", "Baix Llobregat", "Vallès Oriental", "Maresme"]
bydist = collections.Counter()
for o, d, v, k in flows: bydist[min(k, 4)] += v

# ---------- Sankey (TWh). Today with normalised hydro (decision 27/12/2026)
c = C.loc[coms + [POOL]].sum() / 1000; g0 = G0.loc[coms].sum() / 1000; g5 = G50.loc[coms].sum() / 1000
ELEC_IMPORT, LOSS_NOW, QUIM, INTL, ENER_ELEC = 5.26, B.loc["CATALUNYA", "Pèrdues xarxa assignades (GWh)"] / 1000, 35.1, 25.8, 1.05
def L(lst, s, t, v): lst.append([s, t, round(float(v), 2)])
sk0 = []
L(sk0, "Urani importat", "Electricitat", g0.gen_nuclear); L(sk0, "Gas importat", "Electricitat", g0.gen_fossil)
L(sk0, "Renovables catalanes", "Electricitat", g0.gen_renov); L(sk0, "Electricitat importada", "Electricitat", ELEC_IMPORT)
L(sk0, "Gas importat", "Gas", c.gas_dom + c.gas_serv + c.gas_ind + c.gas_prim)
road = c.road_cars + c.road_trucks + c.rail_other_transp
pool = c.pool_trucks_transit + c.pool_cars_fuel_tourism + c.pool_aviation_dom + c.pool_navigation_dom
pet = c.fos_dom + c.fos_serv + c.fos_ind + c.fos_prim + c.refgas_ind + road + pool
L(sk0, "Petroli importat", "Productes petrolífers", pet); L(sk0, "Renovables catalanes", "Calor renovable", c.dren_total)
for sec, k in [("Llars", "dom"), ("Serveis", "serv"), ("Indústria", "ind"), ("Primari", "prim")]:
    L(sk0, "Electricitat", sec, c["elec_" + k]); L(sk0, "Gas", sec, c["gas_" + k]); L(sk0, "Calor renovable", sec, c["dren_" + k])
    L(sk0, "Productes petrolífers", sec, c["fos_" + k] + (c.refgas_ind if k == "ind" else 0))
L(sk0, "Electricitat", "Transport", c.elec_transp); L(sk0, "Productes petrolífers", "Transport", road + pool)
L(sk0, "Electricitat", "Pèrdues i sector energètic", LOSS_NOW + ENER_ELEC)
el_in = g0.gen_actual + ELEC_IMPORT; el_out = sum(v for s, t, v in sk0 if s == "Electricitat")
ADJ = el_in - el_out
L(sk0, "Electricitat", "Ajust (any hidràulic mitjà)", ADJ)
F = dict(dom=.30, serv=.30, cars=.30, trucks=.45, ind=.75, refgas=0., prim=.40, av=2.0); LOSS = .089
sk5 = []
for n, k in [("Solar en teulades", "g50_fv_edificis"), ("Solar en sòl artificialitzat", "g50_fv_artif"), ("Solar en sòl agrari i natural", "g50_fv_noartif"),
             ("Eòlica terrestre", "g50_eolica"), ("Eòlica marina", "g50_offshore_comarcal"), ("Hidràulica", "g50_hidro"), ("Altres renovables", "g50_altres_ren")]:
    L(sk5, n, "Electricitat", g5[k])
sec5 = {"Llars": c.elec_dom + F["dom"] * (c.gas_dom + c.fos_dom), "Serveis": c.elec_serv + F["serv"] * (c.gas_serv + c.fos_serv),
        "Indústria": c.elec_ind + F["ind"] * (c.gas_ind + c.fos_ind) + F["refgas"] * c.refgas_ind, "Primari": c.elec_prim + F["prim"] * (c.gas_prim + c.fos_prim),
        "Transport": c.elec_transp + F["cars"] * (c.road_cars + c.pool_cars_fuel_tourism) + F["trucks"] * (c.road_trucks + c.rail_other_transp + c.pool_trucks_transit) + F["av"] * (c.pool_aviation_dom + c.pool_navigation_dom)}
for k, v in sec5.items(): L(sk5, "Electricitat", k, v)
use = sum(sec5.values()); gen5 = g5.gen_2050_sense_offshore + g5.g50_offshore_comarcal
L(sk5, "Electricitat", "Pèrdues", use * LOSS); L(sk5, "Electricitat", "Excedent", gen5 - use * (1 + LOSS))
L(sk5, "Renovables tèrmiques", "Calor renovable", c.dren_total)
for s, k in [("Llars", "dom"), ("Serveis", "serv"), ("Indústria", "ind"), ("Primari", "prim")]: L(sk5, "Calor renovable", s, c["dren_" + k])
chk = dict(final_avui=round(sum(v for s, t, v in sk0 if t in ("Llars", "Serveis", "Indústria", "Primari", "Transport")), 1),
           us_2050=round(use, 1), gen_2050=round(gen5, 1), ajust_avui=round(ADJ, 2))
assert abs(chk["final_avui"] - 161.1) < 0.2 and abs(gen5 - 115.7) < 0.2, chk

# ---------- audit and assumptions
aud = [list(r[:6]) for r in list(wb["Auditoria"].iter_rows(values_only=True))[1:] if r[0]]
sup = [list(r[:5]) for r in list(wb["Supòsits"].iter_rows(values_only=True))[1:] if r[0]]

ren_now = (g0.gen_renov + c.dren_total) / c.final_total
H = dict(
    mean_pc=round(mean_pc, 2), final=round(c.final_total, 1), ren_share=round(ren_now, 3),
    excedent_B=int((B.loc[coms, "B · Energia final neta actual"] > 0).sum()),
    excedent_Bt=int((B.loc[coms, "B · on es transforma (centrals + refineria)"] > 0).sum()),
    excedent_Bo=int((B.loc[coms, "B · només renovable (urani i gas importats)"] > 0).sum()),
    excedent_C2=int((c2 > 0).sum()), self=round(selfs.sum(), 1), c2_cons=round(c2c.sum(), 1),
    transvasat=round(T, 1), to_barcelones=round(recv["Barcelonès"] / T, 3), to_metro=round(sum(recv[m] for m in METRO) / T, 3),
    to_tarragones=round(recv["Tarragonès"] / T, 3), within2=round((bydist[1] + bydist[2]) / T, 3),
    bydist={k: round(v / T, 3) for k, v in sorted(bydist.items())},
    near_incl_self=round((selfs.sum() + bydist[1] + bydist[2]) / c2c.sum(), 3),
    c2_total=round(B.loc["CATALUNYA", "Consum equivalent electrificat, amb pèrdues (GWh)"] / 1000, 1),
    B_cat_t=round(B.loc["CATALUNYA", "B · on es transforma (centrals + refineria)"] / 1000, 1),
    B_cat_o=round(B.loc["CATALUNYA", "B · només renovable (urani i gas importats)"] / 1000, 1),
    pop_deficit_C2=round(pop[c2 < 0].sum() / pop.sum(), 3), gen2050=round(gen5, 1),
    ratio2050=round((gen5 + c.dren_total) / (use * (1 + LOSS) + c.dren_total), 3),
    plants=dict(refineria=round(B.loc["Tarragonès", "Refineria: productes consumits a Catalunya (GWh)"] / 1000, 1), asco=round(G0.loc["Ribera d'Ebre","gen_nuclear"]/1000,2), vandellos=round(G0.loc["Baix Camp","gen_nuclear"]/1000,2)))
out = dict(version="v4.7 · 30/12/2026", coms=rec, flows=flows, edges=edges, sankey={"avui": sk0, "2050": sk5}, H=H, chk=chk, aud=aud, sup=sup)
json.dump(out, open(os.path.join(OUTDIR, "narrativa.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(json.dumps(H, ensure_ascii=False, indent=1)); print(chk); print("edges", len(edges), "flows", len(flows))
