# Fonts

Els fitxers que llegeix el model són a [`dades/originals`](dades/originals/README.md), tal com es van obtenir. Els enllaços porten a la pàgina de cada organisme, que pot haver-hi publicat versions posteriors.

| Font | Any | Per a què serveix | Fitxer que llegeix el model |
| --- | --- | --- | --- |
| [ICAEN, Balanç energètic de Catalunya](https://icaen.gencat.cat/ca/energia/estadistiques/resultats/anuals/balanc_energetic/) | 2023 | Totals de consum per sector i font, pèrdues, refineria | `BALANC-ANUAL-1990-2023.xlsx` |
| [ICAEN, Balanç d'energia elèctrica](https://icaen.gencat.cat/ca/energia/estadistiques/) | 2010–2024 | Generació per tecnologia, hidràulica mitjana | `Balanc-2010-2024.xlsx`. Els valors són escrits a `01_gen.py`, i comprovats amb el fitxer |
| [ICAEN, consums per municipis](https://icaen.gencat.cat/ca/energia/estadistiques/resultats/anuals/Consums-energetics-per-municipis/) | 2013–2024 | Electricitat i gas de cada municipi | `Balanç PLATER demanda Total E municipis.xlsx`, fulls ELECTRICITAT i GAS |
| [Generalitat, producció d'energia elèctrica](https://analisi.transparenciacatalunya.cat/d/nex3-7nnw) | 2023 | Generació per municipi | `export.cvs` |
| [Generalitat, parcs eòlics](https://analisi.transparenciacatalunya.cat/d/dh5g-4nit) | novembre de 2026 | On hi ha els aerogeneradors | `windfarmsincatalonia.json` |
| [CORES, consums de productes petrolífers per província](https://www.cores.es/es/estadisticas) | 2021–2025 | Carburants | Full Carburants del mateix llibre |
| Pere Roura, estudi de carburants per comarca | 2024 | Claus de repartiment de turismes i camions. Fet per a aquest projecte | `ConsumCombustiblesComarques (1).xlsx`; mètode explicat a `ConsumCombustiblesComarques.docx` |
| [PROENCAT 2050](https://icaen.gencat.cat/ca/plans_programes/PROENCAT/index.html) | 2050 | Producció de cada tecnologia | Taula 5.8. Els valors són escrits a `04_bal.py` |
| [PLATER](https://governobert.gencat.cat/web/shared/Transparencia/normativa-en-tramit/VPD/en-tramit/decrets/decret-plater/inici/20260325-document-pla.pdf) | 2050 | Potència per municipi | `Balanç PLATER demanda Total E municipis.xlsx`, fulls FV_MUN PLATER, FV municipals i Eolica_Municipal_PLATER |
| Idescat | 2024–2025 | Població resident i estacional (ETCA), [llits hospitalaris](https://www.idescat.cat/indicadors/?id=aec&n=15807), [estudiants de grau](https://www.idescat.cat/indicadors/?id=aec&n=15731) i de [doctorat](https://www.idescat.cat/indicadors/?id=aec&n=15993), [valor afegit brut](https://www.idescat.cat/indicadors/?id=aec&n=15339), [places turístiques](https://www.idescat.cat/indicadors/?id=aec&n=15518) | `etca_2024.csv` i fulls de població |
| Turisme a Barcelona: Port, Aena, Observatori del Turisme, Ajuntament, Institut d'Economia de Barcelona, [Rico i altres, 2019](https://doi.org/10.1016/j.tourman.2018.09.012) | 2015–2025 | Creixement, lloguers, opinió i petjada | Només text i gràfic; escrits a `mapa/live_add.js`. Enllaços a [`comprovacio`](comprovacio/README.md) |
| ICGC | – | Límits comarcals | `mapa/og.json` |

## Condicions de reutilització

Les dades de la Generalitat es publiquen, en general, amb la [Llicència oberta d'ús d'informació – Catalunya](https://tramits.gencat.cat/ca/ajuda/avis_legal): cal citar la font, indicar-ne la data i no desnaturalitzar-ne el sentit. Per a la resta, consulta les condicions de cada organisme.

## Municipis amb secret estadístic

L'administració no publica la dada d'alguns municipis amb pocs consumidors o instal·lacions. **Els valors que en donem són estimacions nostres**, fetes només amb dades públiques: la sèrie històrica del mateix municipi o el repartiment del que falta per arribar al total oficial. No són dades reals de cap empresa ni les hem obtingut de cap font reservada. A `dades/csv` porten la marca «estimat» a la columna `origen_`.
