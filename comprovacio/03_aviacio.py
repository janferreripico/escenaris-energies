"""Querosè dels vols internacionals carregat a Catalunya, 2010-2023 (TWh). Font: ICAEN, balanç energètic anual."""
import os, openpyxl
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dades", "originals", "BALANC-ANUAL-1990-2023.xlsx")
wb = openpyxl.load_workbook(F, read_only=True, data_only=True)
for y in range(2010, 2024):
    for r in wb[str(y)].iter_rows(values_only=True):
        if any(isinstance(x, str) and x.strip() == "Aviació internacional" for x in r[:5]):
            print(y, round(next(x for x in r[5:] if isinstance(x, (int, float)) and x) * .01163, 2))
