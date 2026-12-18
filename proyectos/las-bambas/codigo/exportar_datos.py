"""Convierte los CSV de datos/ en lb-data.js, que usa la sección Las Bambas del sitio.
Fuente única de verdad: los CSV. Uso: python3 proyectos/las-bambas/codigo/exportar_datos.py"""
import csv, json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, "..", "datos")
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))

def leer(n):
    with open(os.path.join(D, n), encoding="utf-8") as f:
        return list(csv.DictReader(f))

def num(x):
    return None if x in ("", None) else (float(x) if "." in x else int(x))

anual = [dict(anio=int(r["anio"]), cobre=num(r["cobre_t"]), moly=num(r["molibdeno_t"]), fuente=r["fuente"]) for r in leer("produccion_anual.csv")]
trim = [dict(anio=int(r["anio"]), q=int(r["trimestre"]), cobre=num(r["cobre_t"]), fuente=r["fuente"]) for r in leer("produccion_trimestral.csv")]
fin = [dict(anio=int(r["anio"]), ingresos=num(r["ingresos_musd"]), ebitda=num(r["ebitda_musd"]), c1=num(r["costo_c1_usd_lb"]), fuente=r["fuente"]) for r in leer("financiero.csv")]
op = {r["indicador"]: dict(v=num(r["valor"]), u=r["unidad"], fuente=r["fuente"]) for r in leer("operacion_2025.csv")}
emp = [dict(k=r["indicador"], v=num(r["valor"]), u=r["unidad"], anio=int(r["anio"]), fuente=r["fuente"]) for r in leer("empleo_comunidad.csv")]
hitos = [dict(anio=int(r["anio"]), t_es=r["titulo_es"], t_en=r["titulo_en"], d_es=r["detalle_es"], d_en=r["detalle_en"], fuente=r["fuente"]) for r in leer("hitos.csv")]
fuentes = [dict(g=r["grupo"], t=r["titulo"], e=r["entidad"], url=r["url"], ok=r["revisado"] == "si") for r in leer("fuentes.csv")]
datos = dict(anual=anual, trim=trim, fin=fin, op=op, emp=emp, hitos=hitos, fuentes=fuentes)
with open(os.path.join(RAIZ, "lb-data.js"), "w", encoding="utf-8") as f:
    f.write("window.LB=" + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("lb-data.js escrito:", len(anual), "años,", len(trim), "trimestres,", len(hitos), "hitos,", len(fuentes), "fuentes")
