# Comprovació de xifres · mapa v7.16, model v4.7 (30/12/2026)

Les xifres de la pàgina s'han recalculat fora del seu codi (`01_xifres.py`, `02_fronteres.py`, `03_aviacio.py` i `04_pobles.py`; les de la refineria i les superfícies, a mà), a partir de `dades/balanc_comarcal_2023.xlsx` (model v4.7) i del balanç energètic de l'ICAEN 2023. Les externes s'han contrastat amb la font. Això comprova que la pàgina diu el que diuen les dades; no valida els supòsits del model.

## Corregides

| Pantalla | Deia | Ara diu | Motiu |
| --- | --- | --- | --- |
| El camp i la ciutat | Teulades: Barcelonès 12%, Vallès Occidental i Baix Llobregat 20% | 10% i 14% (9,5; 14,2; 13,9) | No se n'ha trobat l'origen. Són les teulades que preveu el PLATER, no totes |
| On es consumeix menys | Consum domèstic per habitant «gairebé igual a totes les comarques» | De 2,7 MWh (Barcelonès) a 4,4 (Aran) | No era cert |
| Tres llocs | 50% de l'electricitat, nuclear | 49% (48,7) | Arrodoniment |
| Tres llocs | Electricitat i altres 10 TWh | 11 (10,7) | Arrodoniment; la barra ara suma 292 |
| El camp i la ciutat | Terra Alta, 333 MWh per habitant | 332 | Model v4.6: Les Piles de Gaià i Es Bòrdes ja tenen comarca |
| Refineria, pantalla 2 | 30 TWh per a vaixells i avions | 26 TWh (internacionals) | Només 9 dels 20 TWh de fuel van a vaixells |

## Confirmades amb les dades pròpies

| Xifra a la pàgina | Recalculat |
| --- | --- |
| De cada 100 kWh, 90 de fora (87 + 3) | 90,2 (87,0 + 3,2), sobre 167 TWh |
| 292 TWh entren; 61 es perden; 161 d'ús final | 292,1; 60,7; 161,1 |
| Per persona: Barcelonès 10,7; Tarragonès 93; mitjana 18,4 MWh | 10,72; 93,42; 18,39 |
| Amb turistes, Barcelonès 10,5, el més baix | 10,53 |
| Repartiment igual: +18 i −21 TWh | 18,05 i 20,64 |
| Consum 161 → 102 TWh (−37%); generació 112% | 102,5; 112,0% |
| Transvasament: 3 de cada 10 al Barcelonès | 28,9% de 46,68 TWh |
| Autoabastiment | 47,0% |
| Sis comarques fan més de la meitat dels transvasaments | 55,0% |
| Fronteres creuades: 9 / 25 / 34 / 33% | 8,5 / 24,7 / 33,7 / 33,1 |
| 13 comarques en falten: 78% població, 17% generació, 21% territori | 78,3; 16,8; 21 (superfícies oficials aproximades) |
| Terra Alta +332, Barcelonès −6 MWh per habitant | +332,3; −5,7 |
| Refineria: 82% dels productes; 76% dels combustibles comarcals | 81,8; 75,6 |
| Tres llocs per zones: 32 / 9 / 9 / 8 / 6 TWh | 32,5 / 9,3 / 9,1 / 8,1 / 5,5 |
| Refineria: 51% de la producció ja no caldria | (46 + 12) de 113,6 TWh |
| Tarragonès 2050: en falten 9,5 TWh, o 18,4 | 9,45; + 10,9 × 0,75 × 1,089 = 18,4 |
| 42% vindria de la Ribera d'Ebre, la Terra Alta i el Segrià | 4.016 de 9.454 GWh |
| Àrea metropolitana: 63% de la població, 73% dels universitaris, 71% dels llits d'aguts, 7% de l'electricitat del 2050 | 63,2; 73,2 (137.280 de 187.604); 71,5 (13.611 de 19.044); 7,4 |
| Àrea metropolitana: 81% dels doctorands, 68% de l'administració i altres serveis, 57% de la indústria (43% a fora) | 80,5 (15.295 de 18.996, sense la UOC); 67,6 (38.104 de 56.360 M€); 57,4 (31.324 de 54.618 M€) |
| Àrea metropolitana: 64% de l'hostaleria i 23% de les places turístiques; Alt i Baix Empordà i Tarragonès, 39% de les places | 64,0 (13.345 de 20.864 M€); 23,0 (280.943 de 1.219.223); 39,1 |
| Barcelona, del 2015 al 2025: creueristes +57%, passatgers d'avió +45%, nits d'hotel +13%, veïns +8% | 57,4 (2,54 → 4,00 M); 44,8 (39,71 → 57,48 M); 13,3 (17,66 → 20,00 M); 7,9 (1.604.555 → 1.732.066) |
| Des del 2019: passatgers +9%, nits d'hotel +1%, creueristes +27% | 9,1 (52,7 M); 0,7 (19,85 M); 27,4 (3,14 M) |
| Querosè dels vols internacionals: 10,5 TWh el 2015, 13 el 2019, 10,9 el 2023 | 10,47; 12,99; 10,91 (`03_aviacio.py`) |
| Petjada del turisme a Barcelona amb dades del 2015: 96% arribar i marxar | 95,9 (de 9.578.358 t) |
| Població flotant (ETCA 2024 menys padró): Pallars Sobirà +43%, Aran +39%, Baix Empordà +34%, Tarragonès +23%, Barcelonès +2%, Anoia −7% | 43,3; 38,7; 33,6; 23,4; 1,8; −6,6 (`dades/etca_2024.csv`) |
| Tarragonès +64.000 persones; Baix Llobregat −37.000 | 64.443; −37.306 |
| Ritme: 317 MW nous el 2025; en caldrien uns 2.260 l'any (×7); al ritme d'ara, cap al 2200 | 316,5 (12,2 + 73,3 + 231); 2.256 (59.790 − 3.392, en 25 anys); 7,1; 178 anys |
| Vent: 12 MW, en calen uns 1.010. Sol: 304, en calen uns 1.250 | 1.009; 1.247 |
| Exercici de compensació del 5%, a 50 €/MWh: Terra Alta 835 € per habitant, mitjana 26 €, total 200 M€, 0,2 cèntims per kWh | 835; 25,6; 205 M€ (82,0 TWh de vent i sol a terra); 0,20 |
| La ciutat més gran de cada comarca, fora de l'àrea metropolitana: 37% de l'electricitat de les llars, 9% del vent i el sol del 2050 | 36,7; 8,5 (38 comarques; `04_pobles.py`) |
| Lleida 65 i 14%; Tarragona 42 i 20%; Girona 52 i 9%; Reus 42 i 13%; Manresa 41 i 4% | 65,1 i 13,5; 42,0 i 19,5; 52,1 i 9,0; 42,0 i 12,6; 41,4 i 4,0 |
| 13 comarques sense cap llit d'aguts | 13 (Idescat, 2025) |
| Dies sense vent i amb vent (155 GWh en falten; 20 h en sobra) | 155,2; 20 h |

## Confirmades amb la font externa

| Xifra | Font |
| --- | --- |
| Cru 2023: Amèrica del Nord 30,3%, Àfrica 30,1%, Amèrica Central i del Sud 16,5%, Orient Mitjà 11,7%, Europa i Euràsia 11,3% (importacions d'Espanya) | [CORES, memòria 2023](https://www.cores.es/sites/default/files/archivos/publicaciones/memoria_2023.pdf) |
| Gas 2023: Àfrica 46%, Europa i Euràsia 26%, Amèrica del Nord 21%, Orient Mitjà 4% (importacions d'Espanya) | [CORES, desembre 2023](https://www.cores.es/sites/default/files/archivos/icores/i-cores-imp-export-gn-dic23.pdf) |
| 8,9 M d'habitants cap al 2048, escenari mitjà (8,1 a 9,9 M el 2049 segons l'escenari) | [Idescat, projeccions base 2024](https://govern.cat/gov/notes-premsa/689922/catalunya-guanyaria-mes-de-mig-milio-d-habitants-en-els-propers-10-anys) |
| PIB +48,9%, PIB per habitant +14,7%, 2000–2024 | [Cambra de Barcelona, març 2025](https://cambrabcn.org/el-creixement-del-pib-no-es-tradueix-en-igual-mesura-en-benestar-per-a-les-persones/) |
| Llits hospitalaris per comarca, 2025 | [Idescat](https://www.idescat.cat/indicadors/?id=aec&n=15807) |
| Alumnes de grau per universitat, 2024/25 | [Idescat](https://www.idescat.cat/indicadors/?id=aec&n=15731) |
| Doctorands per universitat, 2024/25 (provisional) | [Idescat](https://www.idescat.cat/indicadors/?id=aec&n=15993) |
| Valor afegit brut per comarques, 2024 (provisional): [sectors](https://www.idescat.cat/indicadors/?id=aec&n=15337) i [serveis](https://www.idescat.cat/indicadors/?id=aec&n=15339) | Idescat |
| Places d'allotjament turístic per comarques, 2025 | [Idescat](https://www.idescat.cat/indicadors/?id=aec&n=15518) |
| Petjada de carboni del turisme a Barcelona: 9,6 Mt l'any (dades del 2015 i el 2016) | [Rico i altres, 2019](https://doi.org/10.1016/j.tourman.2018.09.012) |
| Creueristes: 2,54 M el 2015, 3,14 el 2019, 3,999 el 2025 | Port de Barcelona, a través de [MónEconomia](https://elmon.cat/moneconomia/macroeconomia/infraestructures/barcelona-limit-creixement-creuers-decada-record-131419/) |
| Passatgers del Prat: 39.711.276 el 2015; 57.483.036 el 2025 | [Aena, 2015](https://www.aena.es/doc/detalleprensa/160112-bcn-estadisticas-2015.pdf); [Aena, 2025, a través de betevé](https://beteve.cat/economia/record-historic-aeroport-prat-57-milions-usuaris/) |
| Nits en hotels de Barcelona, 2015 i 2025 | [Observatori del Turisme a Barcelona](https://observatoriturisme.barcelona/wp-content/uploads/2026/02/2025_Capsula-1-IAOTB-1.pdf); [2019](https://observatoriturisme.barcelona/wp-content/uploads/pdf/IAT19.pdf) |
| Població de Barcelona: 1.604.555 el 2015 (INE); 1.732.066 l'1/1/2025 (padró municipal) | [INE, a través de Foro-Ciudad](https://www.foro-ciudad.com/barcelona/barcelona/habitantes.html); [Ajuntament](https://www.barcelona.cat/infobarcelona/en/la-poblacio-de-barcelona-sestabilitza-en-17-milions-de-persones_1523014.html) |
| Veuen el turisme perjudicial: 18% el 2021, 33% el 2025 | [Ajuntament de Barcelona, enquesta 2025](https://ajuntament.barcelona.cat/turisme/sites/default/files/2026-02/r25046_Percepcio_Turisme_25.pdf) |
| Si es tanquessin tots els pisos turístics, el preu del lloguer a Barcelona baixaria entre el 8% i el 13,4% (estimació) | Institut d'Economia de Barcelona, 2025, encàrrec de l'Ajuntament; a través de [betevé](https://beteve.cat/economia/eliminacio-pisos-turistics-barcelona-resol-crisi-habitatge/). No s'ha pogut llegir l'estudi original |
| Potència a final del 2025: vent 1.405,9 MW, sol 1.985,8. El 2050: 26,64 i 33,15 GW | ICAEN, a través de [Renovem-nos](https://renovemnos.cat/la-transicio-energetica-a-catalunya/) |
| Nova el 2025: 12,2 MW de vent, 73,34 de parcs solars i 231 d'autoconsum | OBERCat, a través de [La Mañana](https://lamanyana.cat/les-energies-renovables-van-caure-un-31-durant-el-2025/) i [Clúster de l'Energia](https://clusterenergia.cat/news/catalonias-renewable-electricity-coverage-falls-to-153-moving-further-away-from-its-2030-energy-targets/) |
| En tràmit: 8.180 MW de vent i prop d'11.000 de sol; 1.200 i 900 dies | OBERCat, a través de [MetaData](https://www.metadata.cat/noticia/6436/catalunya-continua-allunyant-objectius-renovables) |
| Vilalba dels Arcs: 250.000 € l'any per tres parcs; 4% per als municipis amb molins i 1% per als veïns | [Canal 21 Ebre](https://www.canal21ebre.com/vilalba-dels-arcs-ingressara-mes-de-250-000-euros-anuals-dels-parcs-eolics/); [Aguaita](https://www.aguaita.cat/economia/vilalba-dels-arcs-ingressara-250000-euros-anuals-mes-pels-tres-parcs-eolics.html). [613 habitants](https://www.citypopulation.de/en/spain/cataluna/tarragona/43175__vilalba_dels_arcs) |
| Galícia: cànon eòlic, 22,4 M€ el 2024, almenys la meitat per als municipis afectats | [FEDEA, Apuntes 2026/01](https://documentos.fedea.net/documento/ap2026-01/texto) |
| Dinamarca: pagament anual als veïns fins a 8 vegades l'alçada del molí | [Consell Nòrdic de Ministres, 2025](https://pub.norden.org/temanord2025-507/3-social-acceptance-and-wind-power.html) |
| Preu mitjà del mercat elèctric el 2025: 65,28 €/MWh | [APPA, amb dades d'OMIE](https://www.appa.es/wp-content/uploads/2026/02/Informe-anual-Energias-Renovables-2025-EXT.pdf) |
| Cinc hospitals d'alta complexitat, tots a l'àrea metropolitana | Classificació del CatSalut, consultada a [Espera Cat](https://espera-cat.org/centres/); pendent de contrastar amb l'annex oficial |
| Emmagatzematge 2050: 3,7 GW de bombament i 3,5 GW de bateries | [ICAEN, PROENCAT 2050](https://icaen.gencat.cat/web/.content/10_ICAEN/17_publicacions_informes/PROENCAT/Opuscle-Proencat-2050-EN.pdf) |

El 2,7% d'Amèrica Central i del Sud al gas no surt a l'extracte consultat; quadra amb la resta fins a 100. Les fonts externes s'han llegit en extractes de cerca, no en el document complet.

## El que una comprovació no resol

- La quota del 82% (S27) i el tancament de la refineria (S28) són supòsits propis.
- El 40% del segon cas de la refineria surt només de `10_refineria.py`; no té un segon càlcul independent.
- L'efecte de 8,9 M d'habitants (uns 12 TWh més) és un càlcul aproximat.
- Els doctorands són un indicador indirecte de la recerca. No s'ha trobat la despesa en R+D per comarques.
- «Administració i altres serveis» és la branca de l'Idescat que inclou també educació, sanitat i cultura. No s'ha trobat l'administració pública sola per comarques.
- La petjada del turisme és amb dades del 2015. No n'hem trobat cap de més recent; l'Ajuntament encara la citava el 2024.
- Un informe de l'Observatori DESCA (2026) diu que les emissions del Prat han pujat un 76,7% des del 2016 (o un 56,5%, segons el mitjà). No quadra amb el querosè de l'ICAEN, gairebé igual el 2016 (10,8 TWh) i el 2023 (10,9), i no es fa servir.
- L'enquesta del turisme va canviar la pregunta el 2018; per això no es compara amb el 7,6% del 2015.
- Les nits en pisos turístics no es comparen amb el 2015, perquè la manera de comptar-les va canviar el 2017.
- El model és comarcal: el que circula dels pobles a la ciutat dins d'una mateixa comarca compta com a autoabastiment. L'electricitat de les llars per municipi és un indicador indirecte de la població, no tot el consum.
- En seleccionar una comarca es dibuixen tots els intercanvis d'1 GWh o més. El gruix és proporcional a partir d'1 TWh i logarítmic per sota: les línies petites semblen més importants del que són. Quan dues línies s'ajunten, el gruix és el que correspon a la suma d'energia, no la suma de gruixos. La xifra surt en passar-hi per sobre.
- La compensació del 5% és un exercici propi, no una mesura aprovada. És proporcional al preu: a 65 €/MWh serien un 30% més.
- L'OBERCat és un observatori impulsat pel sector de les renovables.
- L'assignació «mixta» és una manera de repartir l'excedent, no un flux físic.
