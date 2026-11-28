# Plan de mejora del observatorio (14-nov-2026)

Base: evaluaciones manuales del Artículo 1 (`v0.14.0-articulo`), referencia adjudicada de 105 avisos (sin LinkedIn),
E4 con inspección focal, revisión de robots.txt del 14-nov-2026 y la bibliografía descargada en
`docs/articulo/bibliografia/pdf/`. Toda cifra lleva su fuente; lo que no se ha medido se marca como «a verificar».

## 1. Resumen

| Frente | Hallazgo principal | Acción prioritaria |
|---|---|---|
| Referencia humana | Parte de los «errores» del sistema son errores de la referencia (habilidades explícitas sin marcar) y una convención ambigua de años («0» = no indica / sin experiencia) | Guía v2 y revisión ciega de los casos dudosos antes de medir mejoras |
| Habilidades (reglas, F1 0,854) | 4 habilidades concentran 43 de los 93 errores: Estadística (16 FP, 6 FN), ML general (6 FP, 3 FN), ETL (7 FP), NLP/LLM (5 FN) | Ajustes puntuales de patrones y lectura por secciones del aviso |
| Años de experiencia (reglas 0,639 / LLM 0,833) | Las reglas no leen números en palabras («tres años», «dos (2) años»), meses ni «5+ years» | Ampliar patrones; evaluar el LLM solo para este campo |
| Rol (reglas 0,752 / LLM 0,800) | Los errores se concentran en «Otro rol» y «No es del tema» | Roles nuevos (arquitecto de datos, analytics engineer) y consulta al LLM solo cuando las reglas no deciden |
| Verificador (cobertura 69 %) | Lo que no revisa son sobre todo tamaños de muestra («n = 43») | Patrones para «n =»; excluir fechas |
| Más portales | La muestra salarial crece despacio (13 avisos locales nuevos con salario en noviembre) y el mercado remoto tiene n = 12 | Ticjob y Hireline (local, tecnología) y APIs remotas; deduplicación antes de agregar |

## 2. Lo que muestran las comprobaciones manuales

### 2.1 Habilidades (reglas frente a la referencia adjudicada, 105 avisos)

Fuente: `data/analytics/evaluacion_extraccion_sin_linkedin.json` y `data/evaluacion_ia/e6_resultados_gemini-4-argon_sin_linkedin.json`.

| Habilidad | Ref. | FP reglas | FN reglas | F1 reglas | F1 LLM | Causa observada |
|---|---|---|---|---|---|---|
| Estadística / Modelamiento | 14 | 16 | 6 | 0,42 | 0,71 | «Estadística» como **carrera** en los requisitos de formación («Ingeniería, Economía, Estadística o afines»); «modelamiento de datos» (diseño de bases) confundido con modelamiento estadístico; no reconoce «statsmodels», «regresión» |
| ETL / Pipelines | 19 | 7 | 0 | 0,84 | 0,81 | Varios FP mencionan ETL o «pipelines de datos» de forma explícita (M004, M109): **probables errores de la referencia**; otros son «pipelines de CI/CD» (M120) |
| Machine Learning general | 17 | 6 | 3 | 0,76 | 0,87 | Etiquetas «AI/ML» y menciones solo en el título o en certificaciones; la guía no decide estos casos |
| Google Cloud (GCP) | 10 | 4 | 2 | 0,73 | 0,78 | FP con «GCP» o «BigQuery» explícitos (M004, M086): probables errores de la referencia |
| Git | 9 | 4 | 2 | 0,70 | 0,84 | «GitHub Copilot» (herramienta de IA) y «GIT Competence Centers» (nombre de un área) |
| NLP / LLMs | 10 | 0 | 5 | 0,67 | 0,72 | El patrón exige «LLM» en singular: no capta «LLMs», «RAG», «IA generativa», «chatbots» |

Lectura: con las reglas actuales, la precisión está subestimada por errores de la referencia y la exhaustividad de NLP/LLM
está limitada por un patrón demasiado estrecho. En SQL, Python, Power BI, Excel, AWS y Azure el F1 de las reglas ya es
≥ 0,90 y no conviene tocarlas.

### 2.2 Años de experiencia

De 26 avisos en los que la referencia registra años y las reglas no:
- **14 tienen «0» en la referencia sin que el texto lo diga.** La guía no distingue «el aviso no indica» de «no se requiere
  experiencia»; la adjudicación cambió «0» por vacío en 4 casos, lo que confirma la ambigüedad. La exhaustividad de 0,639
  está, en parte, subestimada.
- Los demás son formas que los patrones no leen: números en palabras («mínimo tres años», «dos (2) años»), meses
  («6 meses a 1 año»), «5+ years» y campos estructurados del portal («MoreOneYear», «OneYear» en ElEmpleo).

### 2.3 Rol

Errores del clasificador corregido (matriz de confusión, 105 avisos): «Otro rol» en la referencia clasificado como
ingeniero (4), analista (3) o científico (2); «No es del tema» clasificado con un rol de datos (3) o como «Otro rol» (5). Juan observó durante la
anotación avisos de **arquitecto de datos**, que hoy caen en «Otro rol».

### 2.4 Verificador (E4)

Precisión de 0,914; exhaustividad estimada de 0,74 [0,32; 0,98]; cobertura de 69 % [62; 75]. Casi todo lo no revisado
son tamaños de muestra («n = 43», «n=129 de 382») de la condición con contexto. Las 3 falsas alarmas surgieron de la
regla de atribución en oraciones con varias habilidades o roles. En la inspección focal, los fragmentos de la fecha de
corte («2026-11-01») se confundieron con cifras: el verificador debe ignorarlos de forma explícita.

## 3. Lo que propone la literatura descargada

| Referencia | Hallazgo pertinente | Implicación para el observatorio |
|---|---|---|
| Zhang et al. 2022, SkillSpan | Publican guías de anotación y distinguen habilidades de conocimientos; los modelos adaptados al dominio superan a los no adaptados | Guía v2 con casos límite explícitos (carrera ≠ habilidad, etiquetas «AI/ML», años 0) |
| Nguyen et al. 2024 | Los LLM quedan por debajo del etiquetado supervisado en extracción de habilidades | Mantener las reglas para habilidades; el LLM no es un reemplazo general |
| Matkin et al. 2026 | NER afinado supera a LLM en vacantes en ruso (precisión, exhaustividad y tiempo) | Si se pasa a un modelo, preferir un extractor afinado y no solo prompts |
| Xu et al. 2025 | La generación aumentada por recuperación (RAG) fue la mejor estrategia; el *zero-shot* rindió peor que el PLN tradicional | Si se usa el LLM (años, rol ambiguo), darle ejemplos recuperados de la referencia, no solo instrucciones |
| Clavié y Soulié 2023 | Extracción *zero-shot* alineada con ESCO: datos sintéticos, recuperador de candidatos y re-ranqueo con un segundo LLM | Camino para alinear la taxonomía con ESCO sin anotar miles de avisos |
| De Santo et al. 2026 (SkiLLens) | Flujo con humano en el ciclo: candidatos por *embeddings*, enlace a ESCO y refinamiento con LLM, para detectar habilidades emergentes | Detección mensual de términos nuevos (inglés, dbt, arquitecto de datos) con aprobación humana |
| Suárez-Rodríguez et al. 2026 | En América Latina cambió sobre todo la terminología de IA, no el volumen | Revisar la taxonomía de IA cada trimestre |
| Gnehm y Clematide 2025 | Un LLM para resolver discrepancias entre etiquetas mejoró la clasificación de ocupaciones | Usar el LLM como **señalador** de posibles errores de la referencia, con decisión humana |
| Veys et al. 2026; Kavargyris et al. 2026 | La anotación incompleta distorsiona las métricas; los extractores con LLM tienen alucinación y no determinismo que rara vez se cuantifican | Medir contra referencia independiente y reportar variabilidad entre ejecuciones |
| Zhao et al. 2021 | Los portales integran avisos de muchas fuentes; compararon 24 métodos de detección de duplicados | Deduplicación entre portales **antes** de sumar fuentes, sobre todo agregadores |
| Ao et al. 2023 | La varianza salarial explicada sirve para comparar métodos de extracción | Mantener E3 como métrica de seguimiento de cada cambio de taxonomía |

## 4. Plan de precisión

Regla de método: los ajustes se desarrollan con avisos **fuera** de la muestra anotada (como en E2) y se miden en una
**muestra nueva**; volver a medir sobre los mismos 105 avisos sobreestimaría la mejora.

### Fase P1, referencia (1–2 semanas)

1. Guía v2: carrera o título ≠ habilidad; etiquetas «AI/ML» y menciones solo en el título; «0 años» solo si el aviso dice
   «sin experiencia»; BigQuery cuenta como GCP; «modelamiento de datos» ≠ estadística.
2. Revisión ciega de los casos en que reglas y LLM coinciden y la referencia difiere (lista generada por script; decide
   una persona, como en la inspección focal de E4).
3. Muestra nueva de 100 avisos del corte de diciembre, con 30 % de doble anotación y adjudicación con un tercero
   (el director u otra persona), para responder a la observación C5 del director.

### Fase P2, reglas (1–2 semanas, en paralelo a P1)

| Cambio | Errores que ataca (muestra actual) |
|---|---|
| NLP/LLM: `llms?`, `rag`, `ia generativa`, `genai`, `chatbots?`, `langchain` | 5 FN |
| Estadística: excluir menciones dentro de listas de carreras; separar «Modelado de datos»; agregar `regresi[oó]n`, `inferencia`, `statsmodels` | hasta 16 FP y 6 FN |
| Git: excluir «Copilot» y nombres de áreas | 2–4 FP |
| ETL: excluir «pipelines de CI/CD» | 1–2 FP |
| Años: números en palabras, meses, «N+ years», campos estructurados del portal | 12 FN reales |
| Lectura por secciones (requisitos frente a descripción de la empresa y formación) | FP de carreras y de «35 años de trayectoria» |
| Habilidad nueva «Inglés» y rol «Arquitecto de datos» (observación de Juan) | cobertura |

### Fase P3, híbrido y verificador

- LLM solo donde aporta: años de experiencia (+0,19 de exhaustividad, IC que excluye 0) y rol cuando las reglas devuelven
  «Otro rol», con ejemplos recuperados (Xu et al.). Requiere autorización de gasto en la API y versionar modelo y prompt.
- Verificador: patrones para «n = X» y «n=X de Y»; ignorar fechas de corte; desambiguar la atribución en oraciones con
  varias entidades. Meta: cobertura > 90 % en la inspección focal.

### Medida de éxito

F1 de habilidades, exactitud de rol y exhaustividad de años en la muestra nueva, con IC pareado frente a la versión
`v0.14.0-articulo`; E3 (R² fuera de muestra) como control; cobertura y precisión del verificador con el mismo diseño de E4.

## 5. Más portales

### 5.1 Impacto estadístico

Fuente: `data/analytics/robustez_primas.json` (n = 176) y conteo de avisos locales con salario por primer mes.

- **Primas por habilidad.** Si la prima real fuera cero, declarar equivalencia (±15 %) requeriría entre 128 (SQL) y
  319 (AWS) avisos locales con salario; hoy hay 176. Detectar con 80 % de potencia las primas observadas exigiría unos
  420 avisos para Excel (−12,5 %) y unos 515 para Estadística (+16,7 %); las demás, miles.
- **Ritmo actual.** Avisos locales con salario nuevos por mes: 53 (sep.), 112 (oct., varias corridas) y 13 (nov.). Con
  los portales actuales, llegar a 400 tomaría muchos meses: el cuello de botella es la cantidad de avisos con salario,
  no el número de cortes.
- **Demanda de habilidades.** Con n = 213 por mes, el IC de un porcentaje cercano a 50 % mide ±6,7 puntos; con 400,
  ±4,9; con 800, ±3,5. El cambio mínimo detectable entre dos meses (p ≈ 0,30, 80 % de potencia) baja de unos 12 puntos
  (213 por mes) a unos 9 (400) y 6 (800), antes de corregir por comparaciones múltiples.
- **Mercado remoto.** La mediana internacional se calcula con n = 12: cualquier fuente remota con salario mejora ese
  dato de inmediato.
- **Roles.** Inteligencia de negocios tiene 7 avisos con salario (mínimo 20 para evaluar su prima).

### 5.2 Candidatos (robots.txt revisado el 14-nov-2026; inventario completo en `docs/portales_candidatos.md`)

| Portal | Mercado | robots.txt | Riesgo y nota | Prioridad |
|---|---|---|---|---|
| Ticjob.co | Local, tecnología | Solo restringe páginas legales | Portal colombiano de TI; publicación de salario a verificar | Alta |
| Hireline.io | Local y LatAm, tecnología | Permite listados; prohíbe búsquedas `?k=` y `/api/v1/` | Usar los listados por categoría, no el buscador | Alta |
| Remote OK | Remoto | Permite la API; `ai-train=no`, `use=reference` | Exige atribución; no enviar su texto a entrenar modelos | Media |
| Himalayas, Jobicy | Remoto | Permiten la API y declaran `ai-input=yes` | Salarios en USD; superposición con Remotive y GetOnBoard | Media |
| We Work Remotely | Remoto | Permite (RSS) | Pocos avisos de datos | Baja |
| Trabajando.com.co | Local | Permite todo; publica `llms.txt` | Leer su `llms.txt` y sus condiciones | Media |
| Servicio Público de Empleo | Local, oficial | El sitio informativo permite todo; el buscador de vacantes está en otro sistema | Alto valor para representatividad y calibración (Beręsewicz et al.); requiere ubicar el buscador y su política | Alta, exploratoria |
| Indeed Colombia | Local | Permite a un agente genérico | Sus condiciones de uso restringen el acceso automatizado: solo con permiso o API oficial | No, sin permiso |
| Jooble, Opcionempleo | Agregadores | Jooble prohíbe su buscador | Republican avisos de otros portales: mucho duplicado | No |
| LinkedIn | Local y remoto | Prohíbe sin permiso | Permiso solicitado el 10-nov-2026 | Esperar respuesta |

Antes de activar cualquiera: leer términos de uso (no solo robots.txt), User-Agent honesto (pendiente desde la
auditoría), corrida piloto de solo lectura para medir volumen, porcentaje con salario y duplicados con los portales
actuales, y registrar el alta en `CAMBIOS_DISENO_BUSQUEDA` para no comparar meses de forma engañosa.

### 5.3 Requisitos técnicos previos

1. Deduplicación entre portales en el flujo (Zhao et al.), con métrica de duplicados por mes.
2. Indicador del portal en todos los análisis (ya está en el modelo de primas) y comparaciones mes a mes solo con
   portales comparables.
3. Normalización de salario en USD con tasa fechada para las fuentes remotas.

## 5bis. Regla de comparabilidad (decisión de Juan, 26-nov-2026)

Agregar fuentes sobre la marcha impide distinguir un cambio del mercado de un cambio de lo recolectado. Regla:

| Componente | Fuentes | Regla |
|---|---|---|
| Núcleo local (series del mercado colombiano) | CompuTrabajo, ElEmpleo, Magneto, Talent.com | Diseño de búsqueda congelado; es lo único que se compara entre meses |
| Módulo internacional | GetOnBoard, Remotive (y desde enero Himalayas, Jobicy) | Serie aparte; no se mezcla con el núcleo local |
| Referencia externa | Servicio Público de Empleo | No entra en las series: cobertura y calibración |
| Cambios de diseño (fuentes nuevas, roles, páginas, dominios) | — | Solo en enero, una vez al año, con un mes de corrida en paralelo (diseño viejo y nuevo) y registro en `CAMBIOS_DISENO_BUSQUEDA` |

Aplicación inmediata: el corte del 1-dic-2026 corre con `main` sin cambios (6 portales, mismo diseño que noviembre), para
la primera comparación mes a mes limpia. Himalayas y Jobicy (rama `plan-mejora-portal`) entran en el cambio de enero.

### Alcance previsto del cambio de enero de 2027

1. Himalayas y Jobicy en el módulo internacional.
2. Búsqueda local ampliada: los tres roles de datos y más páginas (el SPE mostró que el diseño actual capta una fracción
   de lo que publican los mismos portales).
3. Ajustes de reglas de la fase P2 (NLP/LLM, estadística, años de experiencia) y, si se decide, «Inglés» y
   «Arquitecto de datos».
4. **Posible dominio nuevo: seguridad y salud en el trabajo (SST).** Es otro mercado, no una ampliación de los roles de
   datos: necesita su propio filtro de relevancia (hoy `es_oferta_relevante` solo acepta roles de datos), su
   taxonomía de requisitos (p. ej. SG-SST, Decreto 1072 de 2015, ISO 45001, licencia en SST, curso de 50 horas), su
   clasificador de roles y su contexto de mercado. Debe ser una serie y un tablero separados desde su primer mes, sin
   mezclarse con los indicadores de datos. Pendiente: definir con Juan el propósito (programa de UniCafam al que
   apoyaría), los roles objetivo y si el SPE sirve como fuente principal, ya que publica vacantes de todos los sectores
   con rango salarial.
5. Mes de corrida en paralelo: enero con el diseño viejo y el nuevo; la serie empalmada empieza en febrero.

## 6. Secuencia propuesta y decisiones pendientes de Juan

| Orden | Trabajo | Necesita |
|---|---|---|
| 1 | Guía v2 y script de casos dudosos de la referencia (P1.1–P1.2) | Nada |
| 2 | Ajustes de reglas P2 en rama, con pruebas | Nada (sin despliegue) |
| 3 | Patrones del verificador | Nada (sin despliegue) |
| 4 | Pilotos de solo lectura de Ticjob y Hireline | Autorización y lectura de sus términos |
| 5 | Muestra nueva de diciembre y anotación | Anotadores y un tercero para adjudicar |
| 6 | Medición antes/después y decisión de despliegue | Validación de Juan |
| 7 | LLM para años y roles ambiguos | Autorización de gasto en API |

Decisiones: (a) qué portales pilotear; (b) si se agregan «Inglés» y «Arquitecto de datos» a la taxonomía (cambia la
comparabilidad con sep.–nov.); (c) quién adjudica la muestra nueva; (d) si el corte del 1-dic corre con la versión
actual (recomendado, para tener un mes limpio comparable) y los cambios entran desde enero.
