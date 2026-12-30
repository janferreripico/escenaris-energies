#!/bin/sh
# Refà tot el càlcul, des dels fitxers originals fins a la web. Triga un parell de minuts.
set -e
cd "$(dirname "$0")"
for s in 00_extract 01_gen 02_cons 03a_fuel_roura; do echo "== $s"; python3 $s.py > /dev/null; done
echo "== 03b_fuel_2023 (i la sensibilitat del dièsel)"
DIESEL_EFF=1.10 python3 03b_fuel_2023.py > /dev/null; python3 03b_fuel_2023.py > /dev/null
for s in 04_bal 05_alloc 06_out 07_web_export 08_narrativa 09_dades_mapa; do echo "== $s"; python3 $s.py > /dev/null; done
echo "== 10_refineria"; python3 10_refineria.py > /dev/null
for s in 11_auditoria 12_munta_mapa; do echo "== $s"; python3 $s.py > /dev/null; done
echo "Fet: docs/ i dades/"
