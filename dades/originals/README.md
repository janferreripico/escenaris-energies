# Fitxers originals

Són els fitxers de partida del model, sense cap modificació. La suma SHA-256 permet comprovar que no han canviat. Origen i condicions de reutilització: [FONTS.md](../../FONTS.md).

| Fitxer | Origen | Passos que el llegeixen | Què hi ha |
| --- | --- | --- | --- |
| `BALANC-ANUAL-1990-2023.xlsx` | ICAEN | 00, 10 | Consum per sector i font, pèrdues i refineria |
| `Balanç PLATER demanda Total E municipis.xlsx` | Recull de l'ICAEN, CORES, Idescat i PLATER | 00 | Llibre de treball que aplega l'electricitat i el gas municipals, els carburants per província, la població i els MW previstos. Els fulls del PLATER es van extreure del PDF de manera automàtica |
| `ConsumCombustiblesComarques (1).xlsx` | Pere Roura | 00 | Claus de repartiment dels carburants |
| `export.cvs` | Generalitat, dades obertes (nex3-7nnw) | 00 | Generació elèctrica per municipi |
| `windfarmsincatalonia.json` | Generalitat, dades obertes (dh5g-4nit) | 00 | Parcs eòlics i aerogeneradors per municipi |
| `Balanc-2010-2024.xlsx` | ICAEN | cap (consulta) | D'aquí surten els totals de generació escrits a `01_gen.py` |
| `ConsumCombustiblesComarques.docx` | Pere Roura | cap (consulta) | Explicació del mètode dels carburants |

## Sumes SHA-256

```
e5c14f8ea9fb40d482fa1625e4d38bca23fb07c89f773bf58a3e0ca0ed51e452  BALANC-ANUAL-1990-2023.xlsx
abdd6cb08b6173ecb6f46a839f6f1608430dcd9c820faad984e27391d3a5b90c  Balanç PLATER demanda Total E municipis.xlsx
49b71f2f1a960cb57ca86c87aeb0e72e1a608b38d1ca8f158866f5b50b736315  ConsumCombustiblesComarques (1).xlsx
bd48c004e24d91755acc954c735cbae6cba11f0632fe542a0e2bf67921935e65  export.cvs
89dfd3c377e8c5616275d8fff39c3d18199bbb342c2674b835ea99f5f17101f7  windfarmsincatalonia.json
e71817a63e24e170e8568ef1028b8f44d19d8c46429ae59978a3e431410aff6f  Balanc-2010-2024.xlsx
9dbd827f503094c850ce99d87370ce5e00b8dcb680e05198fa293ed498e6ca32  ConsumCombustiblesComarques.docx
```

`export.cvs` conserva el nom amb què es va desar: és un CSV.
