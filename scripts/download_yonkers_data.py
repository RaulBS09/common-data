"""
Descarga de datos reales de Yonkers, NY (EE. UU.)
=================================================

Fuentes:
1. US Census Bureau (Decennial Census 2010, 2020 + ACS 5-year)
   - Población total
   - Composición racial/étnica
   - Viviendas totales, ocupadas, alquiler, propiedad
   - Valor medio de vivienda en propiedad
   - Alquiler medio bruto
   - Ingreso medio de hogares

2. HUD (Department of Housing and Urban Development)
   - Public Housing Authority dataset (NY003 = Municipal Housing Authority de Yonkers)
   - Consolidated Plan 1995 (PDF, descarga manual)

Autor: common-data
Fecha: diciembre 2026

Uso:
    python scripts/download_yonkers_data.py

Requisitos:
    pip install requests pandas
"""

import json
import requests
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------

BASE_URL = "https://api.census.gov/data"
RAW_DIR = Path("../data/raw")
METADATA_FILE = RAW_DIR / "download_metadata.json"

# FIPS codes
STATE_FIPS = "36"   # Nueva York
PLACE_FIPS = "86670"  # Yonkers city

# Asegurar que existe la carpeta de salida
RAW_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Variables del US Census
# ---------------------------------------------------------------------------

# Variables clave del ACS 5-year (disponibles para 2010-2020, 2015-2019, 2018-2022, etc.)
ACS_VARIABLES = {
    "B01001_001E": "poblacion_total",
    "B02001_002E": "blanca_sola",
    "B02001_003E": "negra_afroamericana_sola",
    "B03001_003E": "hispana_latina",
    "B25001_001E": "viviendas_totales",
    "B25003_002E": "viviendas_propietario",
    "B25003_003E": "viviendas_inquilino",
    "B25077_001E": "valor_medio_vivienda_propiedad",
    "B25064_001E": "alquiler_medio_bruto",
    "B19013_001E": "ingreso_medio_hogar",
}

# Variables del Decennial Census 2020 (PL 94-171 redistricting data)
DEC_2020_VARIABLES = {
    "P1_001N": "poblacion_total",
    "P1_002N": "blanca_sola",
    "P1_003N": "negra_afroamericana_sola",
    "H1_001N": "viviendas_totales",
    "H1_002N": "viviendas_ocupadas",
    "H1_003N": "viviendas_propietario",
    "H1_004N": "viviendas_inquilino",
}

# Variables del Decennial Census 2010 (SF1)
DEC_2010_VARIABLES = {
    "P0010001": "poblacion_total",
    "P0070001": "blanca_sola",
    "P0070002": "negra_afroamericana_sola",
    "P0110001": "hispana_latina",
    "H0010001": "viviendas_totales",
    "H0030001": "viviendas_ocupadas",
    "H0040001": "viviendas_propietario",
    "H0050001": "viviendas_inquilino",
}

# ---------------------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------------------

def save_json(data: dict, filename: str) -> None:
    """Guarda un diccionario como JSON en data/raw/."""
    path = RAW_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"  [guardado] {path}")


def save_metadata(record: dict) -> None:
    """Guarda o actualiza el metadata de descargas."""
    metadata = []
    if METADATA_FILE.exists():
        with open(METADATA_FILE, "r", encoding="utf-8") as f:
            metadata = json.load(f)

    metadata.append(record)

    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)


def fetch_census(
    dataset: str,
    year: str,
    variables: Dict[str, str],
    state_fips: str = STATE_FIPS,
    place_fips: str = PLACE_FIPS,
    api_key: Optional[str] = None,
) -> Optional[dict]:
    """
    Consulta la API del US Census Bureau y devuelve el JSON crudo.

    dataset: 'dec/pl' (2020), 'dec/sf1' (2010), 'acs/acs5' (ACS 5-year)
    year: año del dataset (ej. '2020', '2019')
    variables: diccionario {codigo_census: nombre_amigable}
    """
    url = f"{BASE_URL}/{dataset}/{year}"
    params = {
        "get": ",".join(variables.keys()),
        "for": f"place:{place_fips}",
        "in": f"state:{state_fips}",
    }
    headers = {}
    if api_key:
        headers["key"] = api_key

    try:
        print(f"  Consultando {dataset} {year}...")
        response = requests.get(url, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(f"  OK: {len(data)} filas recibidas (incluyendo encabezado)")
        return data
    except requests.exceptions.RequestException as e:
        print(f"  ERROR al consultar {dataset} {year}: {e}")
        return None


def census_json_to_rows(data: dict) -> List[dict]:
    """
    Convierte la respuesta JSON del Census (lista de listas) a lista de diccionarios.
    La primera fila es el encabezado con los nombres de las variables.
    """
    if not data or len(data) < 2:
        return []

    header = data[0]
    rows = []
    for row in data[1:]:
        record = {}
        for i, col_name in enumerate(header):
            if i < len(row):
                record[col_name] = row[i]
        rows.append(record)
    return rows


# ---------------------------------------------------------------------------
# Descargas específicas
# ---------------------------------------------------------------------------

def download_decennial_2020(api_key: Optional[str] = None) -> None:
    """Descarga Decennial Census 2020 (PL 94-171) para Yonkers."""
    print("\n=== Decennial Census 2020 ===")
    data = fetch_census("dec/pl", "2020", DEC_2020_VARIABLES, api_key=api_key)
    if data:
        save_json(data, "yonkers_census_2020_raw.json")
        rows = census_json_to_rows(data)
        save_metadata({
            "fuente": "US Census Bureau - Decennial Census 2020 (PL 94-171)",
            "url": f"{BASE_URL}/dec/pl/2020",
            "parametros": {"state": STATE_FIPS, "place": PLACE_FIPS},
            "fecha_descarga": datetime.now().isoformat(),
            "registros": len(rows),
            "variables": list(DEC_2020_VARIABLES.values()),
            "archivo": "yonkers_census_2020_raw.json",
        })


def download_decennial_2010(api_key: Optional[str] = None) -> None:
    """Descarga Decennial Census 2010 (SF1) para Yonkers."""
    print("\n=== Decennial Census 2010 (SF1) ===")
    data = fetch_census("dec/sf1", "2010", DEC_2010_VARIABLES, api_key=api_key)
    if data:
        save_json(data, "yonkers_census_2010_raw.json")
        rows = census_json_to_rows(data)
        save_metadata({
            "fuente": "US Census Bureau - Decennial Census 2010 (SF1)",
            "url": f"{BASE_URL}/dec/sf1/2010",
            "parametros": {"state": STATE_FIPS, "place": PLACE_FIPS},
            "fecha_descarga": datetime.now().isoformat(),
            "registros": len(rows),
            "variables": list(DEC_2010_VARIABLES.values()),
            "archivo": "yonkers_census_2010_raw.json",
        })


def download_acs_5year(end_year: str, api_key: Optional[str] = None) -> None:
    """
    Descarga ACS 5-year para un año final dado (ej. '2019' cubre 2015-2019).
    """
    print(f"\n=== ACS 5-year {end_year} (cubre {int(end_year)-4}-{end_year}) ===")
    data = fetch_census("acs/acs5", end_year, ACS_VARIABLES, api_key=api_key)
    if data:
        filename = f"yonkers_acs5_{end_year}_raw.json"
        save_json(data, filename)
        rows = census_json_to_rows(data)
        save_metadata({
            "fuente": f"US Census Bureau - American Community Survey 5-year ({end_year})",
            "url": f"{BASE_URL}/acs/acs5/{end_year}",
            "parametros": {"state": STATE_FIPS, "place": PLACE_FIPS},
            "fecha_descarga": datetime.now().isoformat(),
            "registros": len(rows),
            "periodo": f"{int(end_year)-4}-{end_year}",
            "variables": list(ACS_VARIABLES.values()),
            "archivo": filename,
        })


def download_hud_pha() -> None:
    """Descarga el dataset de HUD Public Housing Authorities (NY003 = Yonkers)."""
    print("\n=== HUD Public Housing Authorities (NY003) ===")
    url = (
        "https://egis.hud.gov/arcgis/rest/services/cpdmaps/pih/MapServer/5/query"
    )
    params = {
        "where": "PARTICIPANT_CODE = 'NY003'",
        "outFields": "*",
        "f": "json",
    }

    try:
        print("  Consultando HUD eGIS...")
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        save_json(data, "yonkers_hud_pha_ny003_raw.json")

        features = data.get("features", [])
        save_metadata({
            "fuente": "HUD eGIS - Public Housing Authority dataset",
            "url": url,
            "parametros": {"where": "PARTICIPANT_CODE = 'NY003'"},
            "fecha_descarga": datetime.now().isoformat(),
            "registros": len(features),
            "archivo": "yonkers_hud_pha_ny003_raw.json",
        })
    except requests.exceptions.RequestException as e:
        print(f"  ERROR al descargar HUD PHA: {e}")


def descargar_hud_consolidated_plan_1995() -> None:
    """
    Instrucciones para descarga manual del Consolidated Plan 1995 de HUD.
    No se puede descargar automáticamente porque es un PDF en archives.hud.gov.
    """
    print("\n=== HUD Consolidated Plan 1995 (descarga manual) ===")
    print("URL: https://archives.hud.gov/reports/plan/ny/yonkerny.html")
    print("Accede manualmente al enlace y descarga el PDF a:")
    print(f"  {RAW_DIR / 'yonkers_hud_consolidated_plan_1995.pdf'}")
    print("Luego añade una entrada en data/fuentes.md con la fecha de descarga.")
    save_metadata({
        "fuente": "HUD - Consolidated Plan 1995 (Yonkers, NY)",
        "url": "https://archives.hud.gov/reports/plan/ny/yonkerny.html",
        "fecha_descarga": datetime.now().isoformat(),
        "notas": "Descarga manual requerida (PDF). Contiene diagnóstico de vivienda de 1990.",
        "archivo": "yonkers_hud_consolidated_plan_1995.pdf (pendiente)",
    })


# ---------------------------------------------------------------------------
# Ejecución principal
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Iniciando descarga de datos de Yonkers, NY...")
    print(f"Carpeta de salida: {RAW_DIR.resolve()}\n")

    # Decennial Census (disponibles en API moderna sin clave para consultas limitadas)
    download_decennial_2020()
    download_decennial_2010()

    # ACS 5-year para años recientes (últimos periodos disponibles)
    download_acs_5year("2022")   # cubre 2018-2022
    download_acs_5year("2019")   # cubre 2015-2019

    # HUD
    download_hud_pha()
    descargar_hud_consolidated_plan_1995()

    print("\n=== Descarga completa ===")
    print(f"Revisa los archivos en: {RAW_DIR.resolve()}")
    print(f"Metadata guardada en: {METADATA_FILE.resolve()}")