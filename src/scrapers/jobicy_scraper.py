import time
from typing import Any, Dict, List, Optional

import requests
from bs4 import BeautifulSoup

from config.settings import DEFAULT_REQUEST_TIMEOUT, OBSERVATORIO_USER_AGENT
from src.processing.cleaner import es_oferta_relevante
from src.scrapers.base_scraper import BaseScraper, texto_salario_api


class JobicyScraper(BaseScraper):
    """
    Consumidor de la API pública de Jobicy (https://jobicy.com/jobs-rss-feed): empleos remotos con salario estructurado.

    Condiciones de la API (revisadas el 14-nov-2026): sin clave ni aprobación para integraciones normales; citar a
    Jobicy como fuente con enlace directo (se conserva la URL de cada oferta y la atribución en el campo Fuente); no
    presentar las ofertas como propias ni crear bases de empleo engañosas; sincronizar como máximo una vez por hora
    (el pipeline consulta una vez al mes). La API devuelve solo lo publicado en los últimos 7 días: cada corte es una
    ventana de una semana, no el inventario del mes. robots.txt permite /api/v2/ y declara `ai-train=yes, ai-input=yes`.

    Dos consultas: la industria data-science (cualquier país, se filtra por ubicación accesible) y todo lo abierto a
    América Latina (se filtra por relevancia del título), porque muchos ingenieros de datos están en otras industrias.
    """

    API_URL = "https://jobicy.com/api/v2/remote-jobs"
    ATRIBUCION = "Fuente: Jobicy (jobicy.com)"
    CONSULTAS = ("industry=data-science", "geo=latam")
    # jobGeo es texto libre («USA», «LATAM, Canada, USA», «Anywhere»)
    UBICACIONES_ACCESIBLES = ("anywhere", "worldwide", "latam", "latin america", "americas", "south america", "colombia")
    PAUSA_SEG = 2

    def __init__(self, timeout: int = DEFAULT_REQUEST_TIMEOUT):
        super().__init__(portal_name="Jobicy", headers={"User-Agent": OBSERVATORIO_USER_AGENT,
                                                        "Accept": "application/json"}, timeout=timeout)
        self.session = requests.Session()

    def scrape(self, role: str = "cientifico-de-datos", max_pages: int = 3) -> List[Dict[str, Any]]:
        self.data = []
        vistos = set()
        print("=" * 70)
        print(f"[{self.portal_name.upper()}] INICIANDO EXTRACCIÓN - ROL: {role} "
              f"({len(self.CONSULTAS)} consultas × hasta {max_pages} páginas de 100, últimos 7 días)")
        print("=" * 70)

        for consulta in self.CONSULTAS:
            cursor = None
            for _ in range(max_pages):
                url = f"{self.API_URL}?count=100&{consulta}" + (f"&cursor={cursor}" if cursor else "")
                response = self._get_con_reintentos(self.session, url)
                time.sleep(self.PAUSA_SEG)
                if response is None or response.status_code != 200:
                    estado = response.status_code if response is not None else "sin respuesta"
                    print(f"[{self.portal_name}] [ERROR HTTP {estado}] {consulta}")
                    break
                cuerpo = response.json()
                for job in cuerpo.get("jobs", []):
                    registro = self._registro(job, role)
                    if registro and registro["Codigo"] not in vistos:
                        vistos.add(registro["Codigo"])
                        self.data.append(registro)
                cursor = cuerpo.get("nextCursor")
                if not cuerpo.get("hasMore") or not cursor:
                    break

        print(f"\n[{self.portal_name}] Extracción finalizada. Total ofertas relevantes obtenidas: {len(self.data)}")
        return self.data

    def _registro(self, job: Dict[str, Any], role: str) -> Optional[Dict[str, Any]]:
        titulo = (job.get("jobTitle") or "").strip()
        descripcion = BeautifulSoup(job.get("jobDescription") or "", "html.parser").get_text(" ", strip=True)
        ubicacion = (job.get("jobGeo") or "").strip()
        if not es_oferta_relevante(titulo, descripcion):
            return None
        if not any(u in ubicacion.lower() for u in self.UBICACIONES_ACCESIBLES):
            return None
        return {
            "Portal": self.portal_name,
            "Rol_Buscado": role,
            "Codigo": str(job.get("id")),
            "Nombre Oferta": titulo,
            "Empresa": job.get("companyName") or "Confidencial / No especificada",
            "Ubicacion": f"Remoto ({ubicacion})",
            "Salario": texto_salario_api(job.get("salaryMin"), job.get("salaryMax"), job.get("salaryCurrency"),
                                         job.get("salaryPeriod")),
            "Modalidad": "Remoto",
            "Fecha Publicacion": (job.get("pubDate") or "")[:10] or "Reciente",
            "Descripcion": descripcion,
            "Requisitos": " | ".join([job.get("jobLevel") or ""] + list(job.get("jobIndustry") or [])).strip(" |"),
            "URL": job.get("url", ""),
            "Fuente": self.ATRIBUCION,
        }
