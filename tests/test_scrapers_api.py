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
