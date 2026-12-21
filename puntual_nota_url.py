"""Totales de una nota por URL (sin agrupar): vistas y usuarios únicos en un rango.

Uso: python puntual_nota_url.py URL INICIO FIN CARPETA_SALIDA
Una petición a Marfeel (groupBy []), guarda consulta y respuesta cruda.
"""
import csv
import json
import sys

import descargar as d
from puntual_oxxo import base


def main():
    url, ini, fin, carpeta = sys.argv[1:5]
    out = d.SALIDA / "puntuales" / carpeta
    out.mkdir(parents=True, exist_ok=True)
    q = base(ini, fin, [{"filter": "url", "op": "eq", "value": [url]}], [],
             ["pageViewsTotal", "uniqueUsers", "averageDurationPerPage"], "pageViewsTotal")
    (out / "marfeel_consulta.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    resp = d.consultar(q)
    (out / "marfeel_respuesta.json").write_text(json.dumps(resp, ensure_ascii=False), encoding="utf-8")
    cab, filas = d.a_filas(resp)
    with open(out / "marfeel_totales.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)
    print(cab)
    for r in filas:
        print(r)


if __name__ == "__main__":
    main()
