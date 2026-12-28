"""Marfeel para los dos artículos de Binance: totales por URL y por URL+medium (2 peticiones)."""
import csv
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2]))
import descargar as d  # noqa: E402
from puntual_oxxo import base  # noqa: E402

URLS = [
    l.split("=", 1)[1].strip()
    for carpeta in ("3887", "3907")
    for l in (AQUI / carpeta / "data.txt").read_text(encoding="utf-8").splitlines()
    if l.startswith("ENLACE=")
]
MET = ["pageViewsTotal", "uniqueUsers", "averageDurationPerPage"]
salida = AQUI / "marfeel"
salida.mkdir(exist_ok=True)

for nombre, grupo in (("q1_url", ["url"]), ("q2_url_medium", ["url", "medium"])):
    q = base("2026-11-27", "2026-12-27", [{"filter": "url", "op": "eq", "value": URLS}], grupo, MET, "pageViewsTotal")
    (salida / f"{nombre}_consulta.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    resp = d.consultar(q)
    (salida / f"{nombre}.json").write_text(json.dumps(resp, ensure_ascii=False), encoding="utf-8")
    cab, filas = d.a_filas_agrupado(resp, grupo)
    with open(salida / f"{nombre}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)
    print(cab)
    for fila in filas:
        print(fila)
