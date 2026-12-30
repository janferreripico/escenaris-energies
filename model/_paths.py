"""Rutes comunes. Els scripts treballen dins de cache/ (fitxers intermedis .pkl)."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,".."))   # arrel del repositori
DATA=os.path.join(ROOT,"dades","originals")+os.sep           # fonts originals (vegeu FONTS.md)
CACHE=os.path.join(HERE,"cache"); os.makedirs(CACHE,exist_ok=True)
os.chdir(CACHE)
