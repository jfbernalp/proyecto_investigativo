import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

import requests
from bs4 import BeautifulSoup

from config.settings import DEFAULT_REQUEST_TIMEOUT, OBSERVATORIO_USER_AGENT
from src.processing.cleaner import es_oferta_relevante
from src.scrapers.base_scraper import BaseScraper, texto_salario_api


class HimalayasScraper(BaseScraper):
    """
    Consumidor de la API pública de Himalayas (https://himalayas.app/api): empleos remotos abiertos a candidatos en
    Colombia (búsqueda con country=Colombia).

    Condiciones de la API (revisadas el 14-nov-2026): se puede mostrar sus ofertas sin pedir permiso, con un enlace
    visible a Himalayas como fuente (se conserva la URL de cada oferta y la atribución en el campo Fuente); no pasarlas a
    otros portales ni agregadores (el observatorio publica solo análisis agregado); retirar las vencidas. Los datos se
    actualizan a diario: una consulta mensual es más que suficiente. robots.txt permite /jobs/api y declara
    `ai-train=yes, ai-input=yes`. Sin clave de API los límites son más bajos: se espacian las solicitudes.
    """

    API_URL = "https://himalayas.app/jobs/api/search"
    ATRIBUCION = "Fuente: Himalayas (himalayas.app)"
    # La búsqueda es por palabra clave; el filtro de relevancia por título decide qué ofertas son de datos
    CONSULTAS = ("data analyst", "data engineer", "data scientist", "machine learning", "business intelligence",
                 "analytics engineer")
    POR_PAGINA = 20
    PAUSA_SEG = 1.5

    def __init__(self, timeout: int = DEFAULT_REQUEST_TIMEOUT):
        super().__init__(portal_name="Himalayas", headers={"User-Agent": OBSERVATORIO_USER_AGENT,
                                                           "Accept": "application/json"}, timeout=timeout)
        self.session = requests.Session()

    def scrape(self, role: str = "cientifico-de-datos", max_pages: int = 3) -> List[Dict[str, Any]]:
        self.data = []
        vistos = set()
        print("=" * 70)
        print(f"[{self.portal_name.upper()}] INICIANDO EXTRACCIÓN - ROL: {role} "
              f"({len(self.CONSULTAS)} consultas × hasta {max_pages} páginas, país Colombia)")
        print("=" * 70)

        for consulta in self.CONSULTAS:
            for pagina in range(1, max_pages + 1):
                url = f"{self.API_URL}?q={consulta.replace(' ', '+')}&country=Colombia&page={pagina}"
                response = self._get_con_reintentos(self.session, url)
                time.sleep(self.PAUSA_SEG)
                if response is None or response.status_code != 200:
                    estado = response.status_code if response is not None else "sin respuesta"
                    print(f"[{self.portal_name}] [ERROR HTTP {estado}] «{consulta}», página {pagina}")
                    break
                empleos = response.json().get("jobs", [])
                for job in empleos:
                    registro = self._registro(job, role)
                    if registro and registro["Codigo"] not in vistos:
                        vistos.add(registro["Codigo"])
                        self.data.append(registro)
                if len(empleos) < self.POR_PAGINA:
                    break

        print(f"\n[{self.portal_name}] Extracción finalizada. Total ofertas relevantes obtenidas: {len(self.data)}")
        return self.data

    def _registro(self, job: Dict[str, Any], role: str) -> Optional[Dict[str, Any]]:
        titulo = (job.get("title") or "").strip()
        descripcion = BeautifulSoup(job.get("description") or "", "html.parser").get_text(" ", strip=True)
        if not es_oferta_relevante(titulo, descripcion):
            return None
        paises = job.get("locationRestrictions") or []
        if paises and "Colombia" not in paises:
            return None
        fecha = job.get("pubDate")
        return {
            "Portal": self.portal_name,
            "Rol_Buscado": role,
            "Codigo": job.get("guid") or job.get("applicationLink", ""),
            "Nombre Oferta": titulo,
            "Empresa": job.get("companyName") or "Confidencial / No especificada",
            "Ubicacion": "Remoto (Colombia)" if paises == ["Colombia"] else
                         f"Remoto ({len(paises)} países)" if paises else "Remoto (Worldwide)",
            "Salario": texto_salario_api(job.get("minSalary"), job.get("maxSalary"), job.get("currency"),
                                         job.get("salaryPeriod")),
            "Modalidad": "Remoto",
            "Fecha Publicacion": datetime.fromtimestamp(fecha, tz=timezone.utc).strftime("%Y-%m-%d") if fecha else "Reciente",
            "Descripcion": descripcion,
            "Requisitos": " | ".join((job.get("seniority") or []) + (job.get("parentCategories") or [])),
            "URL": job.get("guid") or job.get("applicationLink", ""),
            "Fuente": self.ATRIBUCION,
        }
