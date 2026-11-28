"""
Cifras descriptivas del Artículo 1 (versión v0.14.0-articulo): Tabla II y demanda de habilidades de noviembre de 2026.

El histórico sigue creciendo (cortes nuevos, portales nuevos desde el 14-nov-2026, como Himalayas y Jobicy). Para que
las cifras publicadas se reproduzcan, este script se limita a las siete fuentes y a los tres cortes del artículo.
Solo lectura.

    python scripts/cifras_articulo1.py
"""
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from src.database.db_manager import DATABASE_URL, normalizar_url_bd  # noqa: E402

PORTALES_ARTICULO_1 = ("CompuTrabajo", "ElEmpleo", "Talent.com", "Magneto", "GetOnBoard", "Remotive", "Torre.ai")
MESES_ARTICULO_1 = (202609, 202610, 202611)


def main():
    params = {"p": PORTALES_ARTICULO_1, "m": MESES_ARTICULO_1}
    with create_engine(normalizar_url_bd(DATABASE_URL)).connect() as conn:
        leer = lambda sql: pd.read_sql_query(text(sql), conn, params=params)
        por_mes = leer("""
            SELECT d.portal, x.mes_periodo, COUNT(DISTINCT x.id_vacante_hash) AS n
            FROM fact_extracciones_historico x JOIN dim_ofertas d USING (id_vacante_hash)
            WHERE d.portal IN :p AND x.mes_periodo IN :m GROUP BY 1, 2""")
        unicas = leer("""
            SELECT d.portal, COUNT(DISTINCT x.id_vacante_hash) AS unicas
            FROM fact_extracciones_historico x JOIN dim_ofertas d USING (id_vacante_hash)
            WHERE d.portal IN :p AND x.mes_periodo IN :m GROUP BY 1""")
        salario = leer("""
            SELECT x.mes_periodo, COUNT(DISTINCT x.id_vacante_hash) AS con_salario
            FROM fact_extracciones_historico x JOIN dim_ofertas d USING (id_vacante_hash)
            WHERE d.portal IN :p AND x.mes_periodo IN :m AND x.salario_cop_mensual > 0 GROUP BY 1""")
        demanda = leer("""
            SELECT h.habilidad, COUNT(DISTINCT h.id_vacante_hash) AS n
            FROM fact_habilidades_historico h JOIN dim_ofertas d USING (id_vacante_hash)
            WHERE d.portal IN :p AND h.mes_periodo = 202611 GROUP BY 1 ORDER BY 2 DESC""")

    tabla = por_mes.pivot(index="portal", columns="mes_periodo", values="n").fillna(0).astype(int)
    tabla = tabla.join(unicas.set_index("portal")).sort_values("unicas", ascending=False)
    tabla.loc["Total"] = tabla.sum()
    print("TABLA II (ofertas por fuente y corte)\n", tabla.to_string(), "\n")
    print("Con salario publicado por corte:", dict(zip(salario.mes_periodo, salario.con_salario)), "\n")
    n_nov = int(tabla.loc["Total", 202611])
    demanda["pct"] = (100 * demanda["n"] / n_nov).round(1)
    print(f"Demanda de habilidades, noviembre de 2026 (n = {n_nov})\n", demanda.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
