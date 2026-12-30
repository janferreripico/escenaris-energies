"""10 · Converteix ../mapa/intermedis/balanc_web.json (sortida de 07) a l'objecte DATA que fa servir el mapa
(coms, C, V, L, loss, imports, ref) i hi afegeix les dades de l'eina narrativa (ETCA, fluxos encaminats, autoabastiment).
Ús: python3 09_dades_mapa.py [entrada.json] [sortida.json]"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "mapa", "intermedis", "balanc_web.json")
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "mapa", "intermedis", "data.json")
o = json.load(open(src, encoding="utf-8"))
P = "Bossa no territorial"
coms = [c for c in o["data"] if c != P]
def r1(v): return round(v, 1)
C = {}
GAS_ELEC = o["imports"]["gas_elec"] * 1000
fos_tot = sum(o["data"][c]["gen_fossil"] for c in coms)
for c in coms + [P]:
    x = o["data"][c]
    sec = lambda k: x["elec_" + k] + x["gas_" + k] + x["fos_" + k] + x["dren_" + k]
    C[c] = dict(pop=x["pop"],
        cons=dict(llar=sec("dom"), serv=sec("serv"), ind=sec("ind") + x["refgas_ind"], prim=sec("prim"),
                  transp=x["elec_transp"] + x["road_cars"] + x["road_trucks"] + x["rail_other_transp"],
                  pas=x["pool_trucks_transit"], turfuel=x["pool_cars_fuel_tourism"], aviacio=x["pool_aviation_dom"], navegacio=x["pool_navigation_dom"]),
        final=x["final_total"], dren=x["dren_total"], net=x["final_net"], elec=x["elec_total"], loss=x["elec_losses"], c2=x["C2_equiv_electric"],
        gnow=dict(nuclear=x["gen_nuclear"], fossil=x["gen_fossil"], hidro=x["gen_hidro_norm"], eolica=x["gen_eolica"], fv=x["gen_fv_altres"]),
        g50=dict(fv_edif=x["g50_fv_edificis"], fv_artif=x["g50_fv_artif"], fv_sol=x["g50_fv_noartif"], eolica=x["g50_eolica"], hidro=x["g50_hidro"], altres=x["g50_altres_ren"]),
        off=x["g50_offshore_comarcal"], offpool=x["g50_offshore_pool"],
        gasf=x["gas_dom"] + x["gas_serv"] + x["gas_ind"] + x["gas_prim"],
        gasp=(GAS_ELEC * x["gen_fossil"] / fos_tot) if c != P else 0.0,
        fuel1=x["C1_fuels_imported"] if "C1_fuels_imported" in x else x["final_net"] - x["elec_total"],
        refgas=x["refgas_ind"])
PER = ["rebut_comarques", "importat", "nivell_mitja_rebut", "%cobert_fins_nivell_1", "%cobert_fins_nivell_2", "%cobert_fins_nivell_3", "cedit_comarques", "cedit_bossa", "exportat", "nivell_mitja_cedit"]
idx = {c: i for i, c in enumerate(coms)}
V = {}
for k, v in o["variants"].items():
    if "|bossa|" in k and k[0] in "AB": continue
    m = {}
    for meth, mm in v["m"].items():
        m[meth] = dict(f=[[idx[a], idx[b], round(val)] for a, b, val in mm["flows"]],
                       p={c: [mm["per"][c].get(f) for f in PER] for c in mm["per"]}, s=mm["sum"])
    V[k] = dict(bal=v["bal"], m=m)
L = [[o["levels"][a][b] for b in coms] for a in coms]
D = dict(coms=coms, C=C, V=V, L=L, loss=o["loss"], imports=o["imports"], ref=o["ref_credit"])
nar = os.path.join(ROOT, "mapa", "intermedis", "narrativa.json")
if os.path.exists(nar) and len(sys.argv) <= 2:
    n = json.load(open(nar, encoding="utf-8"))
    D["N"] = dict(etca={c: n["coms"][c]["e"] for c in coms}, self={c: n["coms"][c]["self"] for c in coms},
                  pos={c: n["coms"][c]["pos"] for c in coms}, edges=n["edges"], H=n["H"], sankey=n["sankey"], aud=n["aud"], sup=n["sup"], version=n["version"])
os.makedirs(os.path.dirname(dst), exist_ok=True)
json.dump(D, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(dst, os.path.getsize(dst) // 1024, "KB")
