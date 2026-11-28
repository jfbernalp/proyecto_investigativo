"""Scrapers de APIs remotas (Himalayas, Jobicy) y conversión de su salario estructurado, sin red."""
import pytest

from src.processing.cleaner import detectar_moneda_y_mercado, limpiar_salario_numerico, MERCADO_INTERNACIONAL
from src.scrapers.base_scraper import texto_salario_api
from src.scrapers.himalayas_scraper import HimalayasScraper
from src.scrapers.jobicy_scraper import JobicyScraper


class Respuesta:
    def __init__(self, cuerpo, codigo=200):
        self._cuerpo, self.status_code = cuerpo, codigo

    def json(self):
        return self._cuerpo


@pytest.mark.parametrize("args, esperado", [
    ((5200, 6000, "USD", "monthly"), "USD 5.200 a 6.000 (monthly)"),
    ((140000, 150000, "usd", "annual"), "USD 140.000 a 150.000 (yearly)"),
    ((2000, 2000, "USD", "monthly"), "USD 2.000 (monthly)"),
    ((45, 90, "USD", "hourly"), "USD 45 a 90 (hourly)"),
    ((1000, None, "USD", "weekly"), "USD 4.333 (monthly)"),
    ((7800000, None, "USD", "yearly"), "A convenir / No especificado"),   # yenes declarados como USD
    ((50000, 60000, "JPY", "annual"), "A convenir / No especificado"),   # moneda sin tasa
    ((None, None, "USD", "annual"), "A convenir / No especificado"),
    ((100, 200, "USD", "daily"), "A convenir / No especificado"),        # periodo no soportado
])
def test_texto_salario_api(args, esperado):
    assert texto_salario_api(*args) == esperado


def test_salario_api_se_normaliza_a_cop_mensual():
    assert limpiar_salario_numerico("USD 5.200 a 6.000 (monthly)") == pytest.approx(5600 * 4000)
    assert limpiar_salario_numerico("USD 140.000 a 150.000 (yearly)") == pytest.approx(145000 / 12 * 4000)


@pytest.mark.parametrize("portal", ["Himalayas", "Jobicy"])
def test_portales_nuevos_son_mercado_internacional(portal):
    assert detectar_moneda_y_mercado(portal, "A convenir / No especificado")[1] == MERCADO_INTERNACIONAL


def test_nueve_scrapers_activos_y_comparabilidad_diciembre(monkeypatch):
    """Verifica que main.run_scrapers ejecute los 9 portales (incluido LinkedIn) y que tendencia_roles excluya
    Himalayas y Jobicy en la comparación 202611 -> 202612 mientras mantiene LinkedIn y los 6 portales base."""
    import pandas as pd
    import main as m
    from src.analytics.tendencia_roles import portales_comparables

    ejecutados = []

    class DBFalsa:
        def registrar_raw_historico(self, df):
            pass

        def guardar_dataframe(self, df, table_name):
            pass

        def ejecutar_consulta(self, sql):
            return pd.DataFrame()

    monkeypatch.setattr(m, "DatabaseManager", DBFalsa)
    monkeypatch.setattr(m.pd.DataFrame, "to_excel", lambda self, *a, **k: None)

    for cls_name in ("CompuTrabajoScraper", "ElEmpleoScraper", "MagnetoScraper", "GetOnBoardScraper",
                     "LinkedInScraper", "TalentScraper", "RemotiveScraper", "HimalayasScraper", "JobicyScraper"):
        import src.scrapers as sc
        cls = getattr(sc, cls_name)
        monkeypatch.setattr(cls, "scrape", lambda self, role="", max_pages=1: (
            ejecutados.append(self.portal_name) or [{
                "Portal": self.portal_name, "Rol_Buscado": role, "Codigo": "1",
                "Nombre Oferta": "Data Scientist", "Empresa": "Acme", "Ubicacion": "Colombia",
                "Salario": "A convenir", "Modalidad": "Remoto", "Fecha Publicacion": "2026-12-01",
                "Descripcion": "x" * 250, "Requisitos": "SQL", "URL": "https://example.com/1"
            }]
        ))

    m.run_scrapers(role="cientifico-de-datos", max_pages=1)
    assert ejecutados == [
        "CompuTrabajo", "ElEmpleo", "GetOnBoard", "LinkedIn",
        "Talent.com", "Magneto", "Remotive", "Himalayas", "Jobicy"
    ]

    # Simular ofertas en nov (202611) y dic (202612)
    portales_nov = ["CompuTrabajo", "ElEmpleo", "GetOnBoard", "LinkedIn", "Talent.com", "Magneto", "Remotive",
                    "Himalayas", "Jobicy"]
    df_hist = pd.DataFrame(
        [{"mes_periodo": 202611, "portal": p} for p in portales_nov] +
        [{"mes_periodo": 202612, "portal": p} for p in portales_nov]
    )
    comp, excl = portales_comparables(df_hist, 202612, 202611)
    assert comp == sorted(["CompuTrabajo", "ElEmpleo", "GetOnBoard", "LinkedIn", "Talent.com", "Magneto", "Remotive"])
    assert excl == ["Himalayas", "Jobicy"]


def _himalayas(titulo, paises, **extra):
    return {"title": titulo, "description": "<p>SQL y Python</p>", "companyName": "Acme", "locationRestrictions": paises,
            "minSalary": None, "maxSalary": None, "currency": None, "salaryPeriod": "annual", "pubDate": 1794205588,
            "guid": f"https://himalayas.app/companies/acme/jobs/{titulo.lower().replace(' ', '-')}", **extra}


def test_himalayas_filtra_relevancia_y_ubicacion_y_deduplica(monkeypatch):
    pagina = [_himalayas("Senior Data Engineer", ["Colombia", "Mexico"], minSalary=5200, maxSalary=6000,
                         currency="USD", salaryPeriod="monthly"),
              _himalayas("Sales Operations Analyst", ["Colombia"]),      # no es de datos
              _himalayas("Data Analyst", ["Brazil"]),                     # no abierta a Colombia
              _himalayas("Data Scientist", [])]                           # sin restricción: mundial
    s = HimalayasScraper()
    s.PAUSA_SEG = 0
    monkeypatch.setattr(s, "_get_con_reintentos", lambda sesion, url: Respuesta({"jobs": pagina}))
    datos = s.scrape(max_pages=2)
    assert [d["Nombre Oferta"] for d in datos] == ["Senior Data Engineer", "Data Scientist"]   # repetidas entre consultas
    assert datos[0]["Salario"] == "USD 5.200 a 6.000 (monthly)"
    assert datos[0]["Fuente"] == HimalayasScraper.ATRIBUCION and datos[0]["URL"].startswith("https://himalayas.app/")
    assert datos[1]["Ubicacion"] == "Remoto (Worldwide)"


def test_jobicy_filtra_ubicacion_y_sigue_el_cursor(monkeypatch):
    def job(i, titulo, geo, **extra):
        return {"id": i, "jobTitle": titulo, "jobGeo": geo, "jobDescription": "<p>dbt</p>", "companyName": "Acme",
                "jobIndustry": ["Data Science & Analytics"], "jobLevel": "Senior", "pubDate": "2026-11-13 10:00:00",
                "url": f"https://jobicy.com/jobs/{i}", **extra}
    paginas = [{"jobs": [job(1, "Senior Data Analyst", "LATAM,  Canada,  USA", salaryMin=175000, salaryMax=225000,
                             salaryCurrency="USD", salaryPeriod="yearly"),
                         job(2, "Senior Data Scientist", "USA")], "hasMore": True, "nextCursor": "abc"},
               {"jobs": [job(3, "FinOps Data Engineer", "Anywhere"), job(4, "Account Executive", "LATAM")],
                "hasMore": False, "nextCursor": None}]
    urls = []

    def falso_get(sesion, url):
        urls.append(url)
        return Respuesta(paginas[min(len(urls) - 1, 1)] if "industry" in url else {"jobs": [], "hasMore": False})

    s = JobicyScraper()
    s.PAUSA_SEG = 0
    monkeypatch.setattr(s, "_get_con_reintentos", falso_get)
    datos = s.scrape(max_pages=3)
    assert [d["Codigo"] for d in datos] == ["1", "3"]
    assert "cursor=abc" in urls[1]
    assert datos[0]["Salario"] == "USD 175.000 a 225.000 (yearly)"
    assert datos[0]["Fuente"] == JobicyScraper.ATRIBUCION
