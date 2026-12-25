# Catálogo de fuentes de datos — common-data

Este archivo documenta los conjuntos de datos utilizados en el proyecto.  
**Regla:** los archivos de datos pesados (CSV, Parquet, JSON, ZIP) no se versionan en Git. Solo se documentan aquí su procedencia, fecha de descarga y licencia.

## Formato de registro

| Campo | Descripción |
|-------|-------------|
| `dataset` | Nombre del conjunto de datos |
| `fuente` | Organización o portal que lo publica |
| `url` | Enlace directo al dataset o al portal |
| `fecha_descarga` | Fecha en que se obtuvo el archivo |
| `licencia` | Licencia de uso (abierta, restricta, etc.) |
| `descripción` | Qué contiene y para qué se usa en el proyecto |
| `notas` | Limitaciones, problemas de acceso, etc. |

---

## 1. Yonkers, Nueva York (EE. UU.)

| dataset | fuente | url | fecha_descarga | licencia | descripción | notas |
|---------|--------|-----|----------------|----------|-------------|-------|
| Census 1990 — Población y viviendas (Yonkers city, NY) | US Census Bureau | https://www2.census.gov/library/publications/decennial/1990/cph-2/cph-2-34.pdf | Pendiente | Dominio público (gobierno de EE. UU.) | Población 1970-1990, unidades de vivienda, valor medio de vivienda, tenencia | PDF histórico; requiere extracción manual o OCR |
| Census 2000, 2010, 2020 — Yonkers city, NY | US Census Bureau (data.census.gov) | https://data.census.gov/ | Pendiente | Dominio público | Tablas decenales: población, raza, tenencia, valor de vivienda, alquiler | Requiere consulta por tabla (B01001, B25001, B25077, etc.) |
| ACS 5 años — Yonkers city, NY | US Census Bureau | https://data.census.gov/ | Pendiente | Dominio público | Datos anuales más recientes (alquiler, ingresos, vivienda) | API disponible sin clave para consultas limitadas |
| HUD Consolidated Plan 1995 — Yonkers | HUD (Department of Housing and Urban Development) | https://archives.hud.gov/reports/plan/ny/yonkerny.html | Pendiente | Dominio público | Diagnóstico de vivienda de 1990: stock, MHA, Section 8, segregación | Contiene cifras clave de la época de la serie |
| HUD Public Housing Authorities dataset — NY003 (MHACY) | HUD eGIS | https://egis.hud.gov/arcgis/rest/services/cpdmaps/pih/MapServer/5 | Pendiente | Dominio público | Datos actuales de la Autoridad Municipal de Vivienda de Yonkers | 281 unidades públicas, 5,133 vouchers Section 8 (octubre 2026) |
| Fallo judicial U.S. v. Yonkers Board of Education (1985) | CourtListener / SDNY | https://www.courtlistener.com/opinion/2304726/ | Pendiente | Dominio público | Hallazgos de segregación residencial y concentración de vivienda subsidiada en Southwest Yonkers | Contexto legal y narrativo |

---

## 2. L'Hospitalet de Llobregat (España)

| dataset | fuente | url | fecha_descarga | licencia | descripción | notas |
|---------|--------|-----|----------------|----------|-------------|-------|
| Padrón municipal de habitantes (PMH) | IDESCAT | https://www.idescat.cat/pub?id=pmh&n=673&geo=mun%3A081017&lang=es | Pendiente | Datos abiertos (IDESCAT/INE) | Población municipal desde 1975, series anuales | Disponible hasta 2022; desagregado por sexo, edad, nacionalidad |
| Estimaciones de Población (EP) | IDESCAT | https://www.idescat.cat/pub?id=ep&n=9123&geo=mun%3A081017&lang=en | Pendiente | Datos abiertos | Estimaciones semestrales desde 1981 | Útil para series temporales anuales |
| Censo de Población y Viviendas | IDESCAT / INE | https://www.idescat.cat/pub?id=censph&n=7812&geo=mun%3A081017&lang=es | Pendiente | Datos abiertos | Stock de viviendas, régimen de tenencia, secciones censales | Censos 1991, 2001, 2011, 2021; anual a partir de 2021 |
| Rentas medias mensuales de alquiler | IDESCAT / Generalitat de Catalunya | https://www.idescat.cat/indicadors?id=aec&n=15709&lang=es | Pendiente | Datos abiertos | Alquiler medio mensual por municipio (>70.000 hab.) | L'Hospitalet: 839,91 € (2025) |
| Contratos de alquiler | IDESCAT / Generalitat de Catalunya | https://www.idescat.cat/indicadors?id=aec&n=15708&lang=es | Pendiente | Datos abiertos | Número de contratos de alquiler por municipio | L'Hospitalet: 3.351 contratos (2025) |
| Precio del alquiler (2T 2026) | Generalitat de Catalunya / catalunyainfo.com | https://www.catalunyainfo.com/es/alquiler/l-hospitalet-de-llobregat | Pendiente | Datos abiertos (Generalitat) | Alquiler medio mensual actual | L'Hospitalet: 835,73 €/mes (2T 2026) |
| Datos abiertos municipales — categoría Habitatge | Ajuntament de L'Hospitalet | https://dadesobertes.l-h.cat/ | Pendiente | Datos abiertos municipales | 3 datasets en categoría Habitatge | ⚠️ Dominio no resuelve DNS en este momento; verificar acceso posterior |
| Anuario Estadístico de la Ciudad de L'Hospitalet | Ajuntament de L'Hospitalet / IDESCAT | Varios PDFs en idescat.cat | Pendiente | Datos abiertos | Demografía, usos del suelo y vivienda por distrito/barrio | Útil para segregación territorial y evolución histórica |

---

## 3. Fuentes cruzadas y contexto

| dataset | fuente | url | fecha_descarga | licencia | descripción | notas |
|---------|--------|-----|----------------|----------|-------------|-------|
| Estadística de Desahucios | CGPJ (Consejo General del Poder Judicial) | https://www.poderjudicial.es/ | Pendiente | Datos abiertos | Desahucios por municipio/provincia | Necesario para presión habitacional en España |
| Índice de precios de alquiler (zonas tensionadas) | Ministerio de Vivienda y Agenda Urbana | https://www.mitma.gob.es/ | Pendiente | Datos abiertos | Índice de referencia de precios de alquiler | Para comparar esfuerzo de alquiler España vs EE. UU. |

---

## 4. Pendientes de confirmar

- [ ] Verificar acceso real al portal `dadesobertes.l-h.cat` (problema de DNS reportado).
- [ ] Localizar dataset histórico de VPO y alquiler social específico de L'Hospitalet (anterior a 2010).
- [ ] Localizar datos de segregación residencial por sección censal en L'Hospitalet (equivalente a los census tracts de Yonkers).
- [ ] Descargar y documentar los archivos reales en `data/raw/` (sin versionar los archivos pesados).

---

## Instrucciones para añadir una nueva fuente

1. Crear una fila en la tabla correspondiente con los campos arriba.
2. Descargar el archivo a `data/raw/` (si aplica).
3. Añadir una entrada en `.gitignore` si el archivo es pesado y no se debe versionar.
4. Referenciar el dataset en el notebook correspondiente con su URL y fecha de descarga.