"""Análisis puntual: top 50 de secciones por vistas, mes a mes de 2026, en www.eluniversal.com.co,
sin la sección Unknown (filtro `section neq 0`, igual que q06_secciones).

Uso:  python puntual_secciones_mensual.py [--anio 2026] [--ultimo-mes 11] [--fin-ultimo 2026-11-29] [--forzar]
Salida: salida/puntuales/2026-01_2026-11_secciones_top50/
  secciones_<AAAA-MM>.csv/.json   top 50 de cada mes (1 petición por mes)
  secciones_top50_meses.csv       todos los meses juntos (columna `mes`)
Si el CSV de un mes ya existe no vuelve a llamar a la API (--forzar para repetir).
"""
import argparse
import calendar
import csv
import json

import descargar as d


def consulta(inicio: str, fin: str) -> dict:
    return {"dates": {"groupedBy": "daily", "range": {"end": fin, "start": inicio}},
            "filters": [{"filter": "domain", "op": "eq", "value": ["www.eluniversal.com.co"]},
                        {"filter": "section", "op": "neq", "value": [0]}],
            "groupBy": ["section"],
            "metrics": ["pageViewsTotal", "uniqueUsers", "averageDurationPerPage"],
            "order": {"metric": "pageViewsTotal", "sort": "DESC"},
            "granularity": "none", "discardOld": False, "from": 0, "limit": 50}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anio", type=int, default=2026)
    ap.add_argument("--ultimo-mes", type=int, default=11)
    ap.add_argument("--fin-ultimo", default="2026-11-29")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()

    carpeta = d.SALIDA / "puntuales" / f"{a.anio}-01_{a.anio}-{a.ultimo_mes:02d}_secciones_top50"
    carpeta.mkdir(parents=True, exist_ok=True)
    todo = []
    for mes in range(1, a.ultimo_mes + 1):
        inicio = f"{a.anio}-{mes:02d}-01"
        fin = a.fin_ultimo if mes == a.ultimo_mes else f"{a.anio}-{mes:02d}-{calendar.monthrange(a.anio, mes)[1]:02d}"
        ruta = carpeta / f"secciones_{a.anio}-{mes:02d}.csv"
        if a.forzar or not ruta.exists():
            q = consulta(inicio, fin)
            resp = d.consultar(q)
            (carpeta / f"secciones_{a.anio}-{mes:02d}.json").write_text(
                json.dumps({"consulta": q, "respuesta": resp}, ensure_ascii=False), encoding="utf-8")
            cab, filas = d.a_filas_agrupado(resp, q["groupBy"])
            with open(ruta, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f); w.writerow(cab); w.writerows(filas)
            print(f"{inicio} a {fin}: {len(filas)-1} secciones", flush=True)
        else:
            print(f"{a.anio}-{mes:02d}: ya existe, no se llama a la API", flush=True)
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                r["mes"] = f"{a.anio}-{mes:02d}"; r["inicio"] = inicio; r["fin"] = fin
                todo.append(r)
    cab = ["mes", "inicio", "fin", "posicion", "section", "pageViewsTotal", "uniqueUsers", "averageDurationPerPage"]
    with open(carpeta / "secciones_top50_meses.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cab, extrasaction="ignore"); w.writeheader(); w.writerows(todo)
    print("Listo. Peticiones:", d.ESTADISTICAS["peticiones"], "429:", d.ESTADISTICAS["http_429"], flush=True)


if __name__ == "__main__":
    main()
