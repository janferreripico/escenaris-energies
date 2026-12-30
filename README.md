# Mapa de sobirania energètica comarcal

Qui sosté l'energia de qui? Un mapa interactiu i un model obert del balanç energètic de les 43 comarques de Catalunya, avui i el 2050. És un projecte de l'[Institut pel Futur](https://futurs.cat).

- **El mapa** explica en quatre capítols d'on ve l'energia, com se'n podria deixar de dependre, què es necessiten el camp i la ciutat, i com fer la transició de pressa i de manera justa.
- **L'espai d'auditoria** permet seguir cada xifra fins a la dada de cada municipi, canviar supòsits i refer el càlcul. S'hi entra afegint `#auditoria` a l'adreça del mapa.

## Què hi ha

| Carpeta | Contingut |
| --- | --- |
| `docs/` | La web, a punt per publicar |
| `dades/` | Resultats en Excel i CSV, fronteres entre comarques i població |
| `dades/originals/` | Els fitxers de partida, tal com es van obtenir |
| `model/` | El càlcul, en Python i per passos numerats |
| `mapa/` | Peces amb què es munta la web |
| `comprovacio/` | Xifres recalculades fora de la web, i com fer-ho |

Documents: [metodologia](METODOLOGIA.md) · [fonts](FONTS.md) · [comprovació de xifres](comprovacio/README.md) · [llicències](LLICENCIES.md)

## Veure el mapa a l'ordinador

```sh
python3 -m http.server --directory docs
```

I obre <http://localhost:8000>. Amb doble clic a `index.html` el mapa funciona, però l'espai d'auditoria no carrega les dades.

## Refer el càlcul

```sh
pip install -r requirements.txt
sh model/refes.sh
```

Va dels fitxers originals fins a la web i torna a generar `docs/` i els resultats de `dades/`. Triga menys d'un minut. Si no has canviat res, els resultats han de quedar iguals.

| Pas | Què fa |
| --- | --- |
| 00–03 | Llegeixen les fonts i calculen generació, consum i carburants per municipi i comarca |
| 04 | Balanços de cada comarca, avui i el 2050 |
| 05 | Repartiment dels excedents |
| 06 | Excel amb resultats, supòsits i comprovacions |
| 07–11 | Dades per al mapa i l'espai d'auditoria |
| 12 | Munta la web a `docs/` |

## Abans de fer servir les dades

- Són un balanç anual, no una previsió ni un model de la xarxa elèctrica.
- El 45% del consum per comarques és dada declarada. La resta és estimació o repartiment nostre, i hi consta.
- Els valors dels municipis amb secret estadístic són **estimacions nostres** fetes amb dades públiques, no dades reals. Més detall a [FONTS.md](FONTS.md#municipis-amb-secret-estadístic).

## Has trobat un error?

Obre una incidència (*issue*) i digues a quina comarca, supòsit (S1–S29) o comprovació es refereix. A l'espai d'auditoria pots anar prenent notes i copiar-les totes de cop.

## Versió en proves

La pàgina porta un avís «En proves» a dalt i demana als cercadors que no la mostrin. Quan estigui validada, posa `PROVA = False` a `model/12_munta_mapa.py` i torna-la a muntar.

## Llicència

Codi amb llicència [MIT](LICENSE); textos i dades pròpies amb [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ca). Detall a [LLICENCIES.md](LLICENCIES.md).
