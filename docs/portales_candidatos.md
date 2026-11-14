# Portales de empleo candidatos (búsqueda del 14-nov-2026)

Complementa la sección 5 de `docs/plan_mejora_portal.md`. Fuentes: guías de portales en Colombia (postulafacil.cc,
vacantes.com, workello.com, kuepa.com), búsquedas sobre APIs de empleo remoto y la revisión directa del robots.txt de
cada sitio el 14-nov-2026. Las cifras de tráfico y de avisos vienen de esas guías, no de mediciones propias: el volumen
real de roles de datos y el porcentaje con salario se miden en la corrida piloto. **Los términos de uso no se han leído
todavía**; robots.txt es solo la línea base.

Nota técnica: `urllib.robotparser` de Python no interpreta comodines (`*`); las reglas con comodines se revisaron a mano.

## Ya integrados

| Portal | Estado |
|---|---|
| CompuTrabajo, ElEmpleo, Magneto, Talent.com | Activos (páginas públicas). Talent.com es en parte agregador |
| GetOnBoard | Activo (API pública). Su robots.txt declara `ai-train=no, use=reference` |
| Remotive | Activo (API pública, atribución, ≤ 4 consultas/día) |
| Torre.ai | Desactivado desde octubre; su API de búsqueda está en `search.torre.co`, sin robots.txt |
| LinkedIn | Pausado; permiso solicitado el 10-nov-2026 |

## A. Generalistas colombianos (avisos propios)

| Portal | Tamaño según guías | robots.txt (14-nov) | Observación | Prioridad |
|---|---|---|---|---|
| Un Mejor Empleo (unmejorempleo.com.co) | ~300 mil visitas/mes; 4 500+ avisos | Permite todo; `Crawl-delay: 4` | Respetar 4 s entre solicitudes | Media |
| Buscojobs Colombia (buscojobs.com.co) | Sin dato | Permite `/ofertas/`; prohíbe parámetros `fechainicio=` y `.asp(x)` | Publicación gratuita para empresas: más avisos de pymes | Media |
| Jobomas (jobomas.com) | ~330 mil visitas/mes; 7 000 avisos | **403** a nuestro agente | Bloquea solicitudes automatizadas: no usar sin permiso | No, sin permiso |
| Mipleo (mipleo.com.co) | Sin dato | Permite todo | Redistribuye avisos en sitios aliados: riesgo de duplicados | Baja |
| Trabajando.com.co | Cinco ciudades; perfiles operativos e industriales | Permite todo; publica `llms.txt` | Pocos roles de datos esperables | Baja |
| Laborum Colombia | Citado por guías | Solo reglas de WordPress | Verificar que siga operando como bolsa en Colombia | Explorar |
| Acciontrabajo | Base de usuarios pequeña | Redirige a acciontrabajo.com y devuelve 403 | — | No |
| Bumeran | — | Redirige a bumeran.com (Argentina) | No opera en Colombia | No |

## B. Fuentes oficiales

| Fuente | Estado (14-nov) | Valor | Prioridad |
|---|---|---|---|
| Buscador del Servicio Público de Empleo (buscadordeempleo.gov.co) | Sin robots.txt (404, sin restricciones según RFC 9309) | Integra las vacantes de los 247 prestadores autorizados (SENA, cajas de compensación, entes territoriales); la ley obliga a registrar vacantes allí. Es la mejor fuente para representatividad y para calibrar con estadística oficial (Beręsewicz et al.) | **Alta, exploratoria**: verificar acceso público, términos y estructura |
| Agencia Pública de Empleo del SENA (ape.sena.edu.co) | Página de mantenimiento («la APE se renueva») | Sus vacantes llegan al buscador del SPE | Usar el SPE |
| Agencias de empleo de cajas (Compensar, Colsubsidio, Comfama, Cafam) | Sitios corporativos sin restricciones relevantes | Sus vacantes llegan al buscador del SPE; Cafam es la caja de UniCafam | Usar el SPE |
| DataEmpleo (SPE) | No localizado en la búsqueda | Estadística agregada de vacantes: validación externa, no avisos | Explorar para validación |

## C. Tecnología (Colombia y América Latina)

| Portal | robots.txt (14-nov) | Observación | Prioridad |
|---|---|---|---|
| Ticjob (ticjob.co) | Solo prohíbe páginas legales | Portal colombiano de TI con roles Data Analyst, Data Engineer, Data Scientist y Big Data; salario y volumen sin verificar; condiciones de uso en `/es/disclaimer` | **Alta** |
| Hireline (hireline.io) | Prohíbe búsquedas `?k=` y `/api/v1/` | Solo 19 vacantes en Colombia el 14-nov; la mayoría con «sueldo oculto» | Baja |
| Arc.dev | Permite listados | Remoto global para desarrolladores | Baja |
| Wellfound | Prohíbe `?jobId=`, `?role=` y vistas previas | Startups globales; listados con mucho JavaScript | Baja |
| Workana | Prohíbe `/api/` | Proyectos freelance, no empleo asalariado: otra población | No |

## D. Remoto internacional con API

| Fuente | Acceso | Señales en robots.txt | Observación | Prioridad |
|---|---|---|---|---|
| Jobicy | API v2 pública sin clave (`/api/v2/remote-jobs`, hasta 100 avisos) | `ai-train=yes, ai-input=yes`; prohíbe `api_access_key=` en URL | Incluye campos de salario, según descripciones de su API | **Alta** |
| Himalayas | API pública (`/jobs/api`) | `ai-train=yes, ai-input=yes`; prohíbe paginación HTML | — | **Alta** |
| Remote OK | API pública (`/api`, ~100 avisos recientes) | `ai-train=no, use=reference` | Exige atribución; no usar su texto para entrenar | Media |
| We Work Remotely | RSS por categoría | Permite | Pocos avisos de datos | Baja |
| Working Nomads | Sin API documentada | Permite todo | — | Baja |
| Arbeitnow | API pública | Permite | Mayormente Alemania | No |

## E. Agregadores (no recomendados como fuente)

Republican avisos de otros portales y multiplican los duplicados (Zhao et al. 2021).

| Agregador | Estado |
|---|---|
| Indeed Colombia | robots.txt permite a un agente genérico, pero sus condiciones restringen el acceso automatizado; solo con permiso o API oficial |
| Jooble | API con clave solicitada por formulario; límites por clave sin confirmar; prohíbe su buscador en robots.txt |
| Careerjet | API con clave de socio; el sitio de Colombia no respondió |
| Jobrapido | Prohíbe páginas de avisos y consultas en robots.txt |
| Opcionempleo | No respondió |
| Vacantes.com | ~38 posiciones en Colombia según su propio blog |

Uso posible de un agregador con API: medir cobertura (qué fracción de los avisos de datos del mercado capta el
observatorio), no alimentar el análisis.

## F. Datos externos que no son avisos

- **AIJobs.net (Foorilla), encuesta salarial de IA, ML y datos.** Descarga libre, actualización semanal, espejo en
  GitHub y declarada de dominio público. Sirve como referencia para la mediana del mercado remoto, que hoy tiene n = 12.

## Recomendación

1. **Explorar el buscador del SPE.** Es la fuente oficial, integra a los prestadores y es la que más mejora la
   representatividad. Hay que confirmar acceso sin registro, términos y si permite filtrar por ocupación.
2. **Ticjob** para el nicho de tecnología en Colombia.
3. **Jobicy y Himalayas** (APIs) para el mercado remoto con salario; Remote OK como tercera, con atribución.
4. **Un Mejor Empleo y Buscojobs** solo si el piloto muestra suficientes roles de datos.

Antes de cualquier alta: leer términos de uso, User-Agent honesto, corrida piloto de solo lectura (volumen, % con salario,
duplicados con los portales actuales) y registro en `CAMBIOS_DISENO_BUSQUEDA`.

## Exploración del 14-nov-2026

### Ticjob: descartado sin permiso

Sus condiciones de uso (`/es/disclaimer`, sección 2) dicen: «se prohíbe copiar, descargar, distribuir, alquilar, vender,
por completo o en parte, esta website». robots.txt no lo restringe, pero las condiciones sí: no se recolecta sin
autorización escrita (mismo criterio que con LinkedIn).

### Himalayas y Jobicy: implementados (`src/scrapers/himalayas_scraper.py`, `jobicy_scraper.py`)

Condiciones de ambas APIs: uso permitido sin aprobación, con atribución y enlace a la oferta original; no redistribuir a
otros portales; Jobicy pide no sincronizar más de una vez por hora. Piloto de solo lectura (14-nov, 5 páginas):

| Fuente | Ofertas relevantes | Con salario | Coinciden con la base (título + empresa) |
|---|---|---|---|
| Himalayas | 243 (42 solo para Colombia, 40 mundiales) | 16 (7 %) | 17 (15 de Talent.com, 11 de LinkedIn) |
| Jobicy | 10 (ventana de 7 días) | 2 | 0 |

### Servicio Público de Empleo: fuente de mayor valor

- El buscador (buscadordeempleo.gov.co) es una aplicación web cuyo backend público es
  `https://www.buscadordeempleo.gov.co/backbue/v1`. Puntos usados: `/filters`, `/vacantes/date`,
  `/vacantes/resultados?page=N&BUSQUEDA=<texto>` (50 por página). La interfaz ofrece exportar a Excel y CSV.
- 14-nov-2026: 253 781 vacantes vigentes; última fecha de publicación, 12-nov-2026.
- Campos estructurados: título, cargo, descripción (truncada a unos 1 000 caracteres), nivel de estudios, **rango
  salarial en COP**, **meses de experiencia**, sector, departamento y municipio, tipo de contrato, número de plazas,
  fechas de publicación y vencimiento, y prestadores con la URL de la vacante en su portal de origen.
- Piloto con 12 búsquedas de roles de datos (hasta 8 páginas cada una): **667 vacantes relevantes únicas**, **442 con
  rango salarial (66 %)**, experiencia en meses declarada en el 83 %. Roles: analista 363, BI 94, ingeniero 92,
  científico 47, ML 30.
- **Superposición:** 589 de las 667 (88 %) también están publicadas en CompuTrabajo (342), ElEmpleo (197, vía
  LeaderSearch) o Magneto (49). Las 78 restantes vienen de bolsas universitarias, cajas de compensación y alcaldías.
  La URL de origen permite deduplicar contra los portales actuales de forma exacta.
- **Hallazgo sobre cobertura:** en noviembre el observatorio recolectó 15 ofertas de CompuTrabajo y 68 de ElEmpleo; el
  SPE muestra 342 y 197 vacantes de datos de esos portales. El diseño de búsqueda actual (un rol, «científico de datos»,
  5 páginas) capta una fracción del mercado que esos mismos portales publican.
- robots.txt: no existe (404). Condiciones de uso del buscador: no se localizaron (el PDF enlazado desde el sitio
  devuelve 404). Es información de una entidad pública (Ley 1712 de 2014, acceso a la información pública), pero
  conviene confirmarlo con la Unidad del SPE antes de una recolección periódica.
