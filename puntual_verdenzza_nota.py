"""Nota «Empresas Comunican» de Verdenzza (Informe Empresarial, 26 oct 2026): serie diaria desde la publicación.

Uso: python puntual_verdenzza_nota.py [--hasta 2026-12-01] [--forzar]
Una petición: la nota, sin agrupar (groupBy []), vistas, usuarios únicos y duración por día.
Salida: salida/puntuales/2026-11-27_VERDENZZA_S03477/nota_empresas_comunican/ (csv + json crudo + consulta).
"""
import argparse
import csv
import json

import descargar as d
from puntual_oxxo import base

URL = ("https://www.eluniversal.com.co/informe-empresarial/2026/10/26/"
       "busca-vivienda-en-la-zona-norte-de-cartagena-verdenzza-esta-por-cerrar-su-primera-etapa/")
INICIO = "2026-10-26"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hasta", default="2026-12-01")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    carpeta = d.SALIDA / "puntuales" / "2026-11-27_VERDENZZA_S03477" / "nota_empresas_comunican"
    carpeta.mkdir(parents=True, exist_ok=True)
    q = base(INICIO, a.hasta, [{"filter": "url", "op": "eq", "value": [URL]}], [],
             ["pageViewsTotal", "uniqueUsers", "averageDurationPerPage"], "pageViewsTotal")
    (carpeta / "q1_consulta.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    ruta = carpeta / "q1_serie_diaria.json"
    if ruta.exists() and not a.forzar:
        resp = json.loads(ruta.read_text(encoding="utf-8"))
    else:
        resp = d.consultar(q)
        ruta.write_text(json.dumps(resp, ensure_ascii=False), encoding="utf-8")
    cab, filas = d.a_filas(resp)
    with open(carpeta / "q1_serie_diaria.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)
    print(cab)
    for r in filas:
        print(r)


if __name__ == "__main__":
    main()
