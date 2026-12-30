# Metodologia

Model v4.7 (30/12/2026). Any base 2023, 43 comarques. Totes les xifres en GWh l'any si no es diu el contrari.

## Què calcula

| Balanç | Fórmula |
| --- | --- |
| Avui, electricitat (A) | Generació elèctrica − (consum elèctric + pèrdues de la xarxa) |
| Avui, tota l'energia (B) | Generació − (consum final sense renovables tèrmiques + pèrdues). Es pot llegir «on es transforma» (compta nuclears, centrals de gas i refineria) o «on s'origina» (només renovables) |
| 2050 sense electrificar (C1) | Generació del 2050 − (consum elèctric d'avui + pèrdues). Els combustibles es continuen important |
| 2050 electrificat (C2) | Generació del 2050 − consum electrificat amb pèrdues |

## Consum

El total és el del Balanç energètic 2023 de l'ICAEN: 161.098 GWh.

- **Electricitat i gas:** dades municipals per sector. Els municipis en secret s'estimen amb la seva sèrie històrica o amb una clau. Es resta el gas de cogeneració, que ja compta a la generació.
- **Carburants:** mètode de Pere Roura (parc de turismes i població) amb l'estructura provincial de CORES 2021–2025. L'excés de Girona i Lleida respecte de Tarragona es considera trànsit de pas.
- **Combustibles de les llars sense gas:** es reparteixen suposant la mateixa demanda de calor per habitant a tot arreu.
- **Consums sense comarca (13,8 TWh):** camions de pas, aviació i navegació interiors.

El 45% del consum té dada declarada per municipi, el 4% és estimat, el 42% es reparteix amb una clau i el 9% no s'assigna a cap comarca.

## Generació

- **Avui (40.830 GWh bruts):** producció declarada de cada municipi; la resta es reparteix fins a quadrar amb l'ICAEN. La hidràulica es normalitza a la mitjana 2014–2023.
- **2050 (115,7 TWh nets):** potència de cada municipi al PLATER per la producció mitjana del PROENCAT. L'eòlica marina s'assigna a l'Alt Empordà.

## Electrificació

kWh elèctrics que substitueixen 1 kWh de combustible: 0,30 en calor i turismes; 0,45 en camions; 0,75 en indústria; 0,40 al sector primari; 2,0 en aviació i navegació (combustibles sintètics). Pèrdues de la xarxa: 8,9%. Són supòsits propis.

Se suposa que el 2050 la refineria de Tarragona ha tancat i que la calor dels seus gasos (10,9 TWh) ja no cal. No hi ha cap pla anunciat.

## Repartiment dels excedents

Cada comarca cobreix primer el seu consum. Una quota de tots els excedents cobreix els consums sense comarca. La resta va a les comarques on falta energia, amb prioritat per a les més properes: transport òptim amb pes exp(−fronteres). No és el camí físic de l'electricitat.

## Resultats principals (2050, electrificat)

- Consum 102,5 TWh, generació 115,7: en sobren 13,3.
- 30 comarques amb excedent i 13 amb dèficit, on viu el 78% de la població.
- Dèficits més grans: Barcelonès −13,5 TWh, Tarragonès −9,5, Vallès Occidental −8,5, Baix Llobregat −7,0.
- 46,7 TWh canvien de comarca; el 29% va al Barcelonès.

## Límits

- No és horari: un any que quadra pot tenir moltes hores sense prou energia.
- No representa la xarxa: no hi ha línies, capacitat ni congestió.
- No és una previsió: manté el consum i la població d'avui.
- Els factors d'electrificació i la producció per MW són iguals a tot el territori.

## Què convé revisar

1. Quina part de la calor dels gasos de refineria caldria substituir. Si fos tota, el Tarragonès passaria de −9,5 a −18,4 TWh.
2. Els factors d'electrificació per sector. Un 10% més alts, 5,9 TWh menys d'excedent.
3. La producció per MW a cada zona. Un 10% menys de vent i sol, 11,1 TWh menys.
4. El repartiment dels carburants. El trànsit sense comarca va de 6,7 a 11,2 TWh segons l'any de referència.
5. La llista de comarques amb ferrocarril electrificat (0,5 TWh), feta sense document de referència.
6. La quota del 82% de la refineria, deduïda del balanç de l'ICAEN.

Els 29 supòsits, amb l'origen i l'efecte, són a `dades/csv/suposits.csv` i a l'[espai d'auditoria](docs/index.html).

## Versions

- **4.7** (30/12/2026): s'hi afegeix la potència solar de les Piles de Gaià (72,3 MW), que faltava al full municipal i surt a l'annex B1 del PLATER.
- **4.6** (29/12/2026): les Piles de Gaià i Es Bòrdes tenen comarca; quatre comprovacions que portaven el valor escrit a mà ara es calculen.
- **4.5** (27/12/2026): el gas de serveis de Juneda és cogeneració de purins (S29).
- **4.4** (25/11/2026): la refineria tanca el 2050 (S28); C1 passa a ser un balanç elèctric.
- **4.2** (25/11/2026): tots els balanços inclouen les pèrdues de la xarxa.
- **4.1** (14/11/2026): primera versió auditada.
