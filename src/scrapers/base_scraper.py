import time
from abc import ABC, abstractmethod
import pandas as pd
import requests
from pathlib import Path
from typing import List, Dict, Any, Optional, Sequence

# Esperas ante 429 / 5xx. LinkedIn responde 429 de forma intermitente y sin Retry-After.
ESPERAS_REINTENTO_SEG = (10, 30, 60)
CODIGOS_REINTENTABLES = {429, 500, 502, 503, 504}

# Periodos de las APIs remotas → los que entiende limpiar_salario_numerico(), con factor a ese periodo
PERIODOS_SALARIO = {
    "annual": ("yearly", 1), "yearly": ("yearly", 1), "year": ("yearly", 1),
    "monthly": ("monthly", 1), "month": ("monthly", 1),
    "weekly": ("monthly", 52 / 12), "week": ("monthly", 52 / 12),
    "fortnightly": ("monthly", 26 / 12), "biweekly": ("monthly", 26 / 12),
    "hourly": ("hourly", 1), "hour": ("hourly", 1),
}
MONEDAS_SALARIO = ("USD", "EUR", "GBP", "CAD")


def texto_salario_api(minimo, maximo, moneda, periodo) -> str:
    """
    Salario estructurado de una API ({min, max, moneda, periodo}) al formato de limpiar_salario_numerico():
    'USD 5.200 a 6.000 (monthly)'. Sin dato si falta el monto, si la moneda no tiene tasa de cambio o si el monto
    es inverosímil para su periodo (p. ej. un anual de 7.800.000 «USD» que en realidad estaba en yenes).
    """
    sin_dato = "A convenir / No especificado"
    valores = [float(v) for v in (minimo, maximo) if v not in (None, "", 0, "0")]
    moneda = (moneda or "").upper()
    periodo, factor = PERIODOS_SALARIO.get(str(periodo or "annual").lower(), (None, None))
    if not valores or moneda not in MONEDAS_SALARIO or periodo is None:
        return sin_dato
    valores = [v * factor for v in valores]
    techo = {"yearly": 1_000_000, "monthly": 100_000, "hourly": 1_000}[periodo]
    piso = {"yearly": 1_000, "monthly": 100, "hourly": 1}[periodo]
    if max(valores) > techo or min(valores) < piso:
        return sin_dato
    fmt = lambda v: f"{v:,.0f}".replace(",", ".")
    rango = f"{fmt(min(valores))} a {fmt(max(valores))}" if len(set(valores)) > 1 else fmt(valores[0])
    return f"{moneda} {rango} ({periodo})"


class BaseScraper(ABC):
    """
    Clase abstracta base que define la interfaz común para todos los scrapers de portales.
    """

    def __init__(self, portal_name: str, headers: Optional[Dict[str, str]] = None, timeout: int = 15):
        self.portal_name = portal_name
        self.headers = headers or {}
        self.timeout = timeout
        self.data: List[Dict[str, Any]] = []

    @abstractmethod
    def scrape(self, role: str, max_pages: int = 5) -> List[Dict[str, Any]]:
        """
        Método obligatorio para ejecutar el scraping de ofertas para un rol específico.
        """
        pass

    def _get_con_reintentos(
        self,
        session: requests.Session,
        url: str,
        esperas: Sequence[int] = ESPERAS_REINTENTO_SEG,
    ) -> Optional[requests.Response]:
        """
        GET que reintenta ante límites de tasa o errores transitorios, respetando Retry-After si
        viene. Devuelve la respuesta final (aunque no sea 200) o None si falló la red.
        """
        for intento in range(len(esperas) + 1):
            try:
                respuesta = session.get(url, headers=self.headers, timeout=self.timeout)
            except requests.exceptions.RequestException as e:
                print(f"[{self.portal_name}] [RED] {e}")
                respuesta = None
            if respuesta is not None and respuesta.status_code not in CODIGOS_REINTENTABLES:
                return respuesta
            if intento == len(esperas):
                return respuesta
            retry_after = respuesta.headers.get("Retry-After") if respuesta is not None else None
            espera = int(retry_after) if retry_after and retry_after.isdigit() else esperas[intento]
            codigo = respuesta.status_code if respuesta is not None else "red"
            print(f"[{self.portal_name}] [{codigo}] reintento {intento + 1}/{len(esperas)} en {espera}s")
            time.sleep(espera)
        return None

    def to_dataframe(self) -> pd.DataFrame:
        """
        Convierte los registros extraídos en un DataFrame de pandas.
        """
        return pd.DataFrame(self.data)

    def save_to_excel(self, file_path: Path) -> None:
        """
        Exporta los datos recolectados a formato Excel de forma segura.
        """
        from src.processing.cleaner import sanitizar_dataframe_para_excel
        df = sanitizar_dataframe_para_excel(self.to_dataframe())
        file_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_excel(file_path, index=False)
        print(f"[{self.portal_name.upper()}] Datos guardados exitosamente en: {file_path}")
