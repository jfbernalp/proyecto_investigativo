---
title: "Discurso de la ponencia — Congreso de Investigación e Innovación FESC 2026"
subtitle: "Observatorio auditable del mercado laboral en datos con inteligencia artificial generativa anclada en evidencia"
author: "Juan Felipe Bernal Peña y José Isaías Salas-Hernández · Semillero Codex · UniCafam"
lang: es
---

Sigue el póster en el formato oficial de FESC (Introducción, Metodología, Resultados, Conclusión). Todas las cifras
vienen del artículo (versión `v0.14.0-articulo`). Entre corchetes van las indicaciones de qué señalar; no se leen.

# Versión 1 · Ponencia completa (máximo 10 minutos)

Son unas 1 000 palabras: unos 8 minutos de lectura a ritmo tranquilo (120–130 palabras por minuto) y cerca de 9 con
las pausas para señalar el póster. Queda un minuto de margen antes del límite de 10.

| Parte | Sección del póster | Tiempo | Acumulado |
|---|---|---|---|
| 1. Apertura | Título | 0:35 | 0:35 |
| 2. El problema | Introducción | 1:05 | 1:40 |
| 3. Objetivo y principio de diseño | Introducción | 0:30 | 2:10 |
| 4. Cómo funciona | Metodología | 1:35 | 3:45 |
| 5. Cómo lo evaluamos | Metodología | 0:50 | 4:35 |
| 6. Resultados | Resultados | 2:30 | 7:05 |
| 7. Conclusiones y cierre | Conclusión | 1:00 | 8:05 |

Si al minuto 5:30 todavía no has empezado los resultados, salta el párrafo de extracción (marcado con ✂).

## 1. Apertura (0:35)

[Señalar el título.]

Buenos días. Mi nombre es Juan Felipe Bernal Peña. Soy estudiante de Ciencia de Datos en la Fundación Universitaria
Cafam e integrante del Semillero de Investigación Codex, que dirige el profesor José Isaías Salas-Hernández, coautor de
este trabajo.

Hoy les presento un observatorio del mercado laboral para los roles de datos que usa inteligencia artificial
generativa, pero con una regla muy clara: la inteligencia artificial no puede inventar cifras.

## 2. El problema (1:05)

[Señalar «Introducción».]

Las universidades necesitan actualizar sus programas de análisis, ciencia e ingeniería de datos a un mercado que cambia
muy rápido. La evidencia suele llegar tarde: encuestas que tardan en publicarse o informes privados que no explican su
método.

Al mismo tiempo, cada vez es más común pedirle a un modelo de lenguaje, como ChatGPT o Gemini, que proponga cambios al
currículo. El problema es que estos modelos escriben con mucha seguridad cifras que no tienen respaldo. Un estudio en
economía encontró que más del 30 % de las citas que generaba GPT-3.5 no existían.

Piensen en una propuesta curricular que diga: «SQL aparece en el 60 % de las ofertas de empleo». Esa frase solo sirve si
podemos saber de dónde salió el número. Si no, puede llevar a una institución a tomar decisiones sobre datos
inventados.

## 3. Objetivo y principio de diseño (0:30)

Por eso, nuestro objetivo fue diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos, con
inteligencia artificial generativa anclada en evidencia, para apoyar la actualización curricular de UniCafam.

La idea central cabe en una frase: el modelo no aporta cifras, solo las copia de un contexto de mercado que nosotros
calculamos, y un verificador independiente comprueba que lo haga.

## 4. Cómo funciona (1:35)

[Señalar «Metodología».]

El sistema tiene dos partes.

La primera es completamente auditable. Cada mes recolecta avisos de empleo de portales públicos. Con reglas explícitas
extrae de cada aviso las habilidades que pide, el rol, el nivel y los años de experiencia. Guarda el texto original en
un histórico que no se puede modificar, y con eso calcula qué porcentaje de las ofertas pide cada habilidad y cuánto se
asocia cada rol o habilidad con el salario, siempre con intervalos de confianza.

Todo eso se resume en un contexto de mercado: un documento con fecha de corte en el que cada cifra lleva su tamaño de
muestra.

La segunda parte es la inteligencia artificial. El modelo, en nuestro caso Gemini, recibe ese contexto como única fuente
de cifras, junto con reglas de evidencia: copiar las cifras tal cual y responder «dato no disponible» cuando no exista el
dato. Después, un verificador que no depende del modelo revisa cada porcentaje, monto y conteo de ofertas del texto
generado: comprueba que exista en el contexto y que corresponda a la habilidad o al rol correcto. Si no, lo marca.
Finalmente, una persona revisa las marcas y decide si aprueba la propuesta. La máquina marca; la persona decide.

## 5. Cómo lo evaluamos (0:50)

Seguimos la investigación en ciencia del diseño, que propone construir un artefacto y evaluarlo con rigor. La
evaluación tuvo tres rondas: pruebas automáticas, comparación contra etiquetas hechas por personas y la operación real
durante tres meses.

Usamos 472 avisos únicos de siete portales, entre septiembre y noviembre de 2026. Anotamos a mano 105 avisos para medir
la extracción y generamos 36 propuestas curriculares en tres condiciones: con el contexto, solo con las reglas de
evidencia y sin ningún anclaje.

En lo ético, revisamos el archivo robots.txt de cada fuente. LinkedIn prohíbe el acceso automatizado, así que la
excluimos del estudio y le pedimos permiso.

## 6. Resultados (2:30)

[Señalar el gráfico E5.]

El resultado principal está en este gráfico. Las barras muestran qué porcentaje de las cifras marcó el verificador como
sin respaldo. Con el contexto de mercado, marcó entre el 0 % y el 0,7 %; por eso esas barras casi no se ven. Sin
anclaje, marcó entre el 93,8 % y el 100 %. Pasamos de casi todas las cifras sin respaldo a casi ninguna.

Hubo un hallazgo que nos pareció muy valioso: cuando le dimos al modelo solo las reglas de evidencia, sin datos, no
inventó cifras. Respondió «dato no disponible». Las reglas evitan que invente; el contexto es lo que le permite decir
algo útil.

[Señalar «Verificador (E4)».]

¿Qué tan confiable es el verificador? Personas etiquetaron 234 cifras generadas. Cuando el verificador marca una cifra,
acierta en el 91 % de los casos. En la muestra no se le escapó ninguna cifra sin respaldo, pero lo reportamos con
honestidad: su exhaustividad estimada es de 0,74, con un intervalo amplio, y hoy revisa el 69 % de las cifras de
mercado. Ampliar esa cobertura es nuestra principal mejora pendiente.

✂ [Señalar «Extracción».] En la extracción comparamos nuestras reglas con un modelo de lenguaje que recibió la misma
guía. En habilidades, las reglas alcanzaron 0,85 y el modelo 0,89; en el rol, 0,75 frente a 0,80. Donde el modelo sí
fue claramente mejor fue en los años de experiencia. Como las reglas se pueden auditar decisión por decisión,
proponemos una arquitectura híbrida.

[Señalar «Mercado».]

Y sobre el mercado: en noviembre, SQL apareció en casi el 60 % de las ofertas, Python en el 55 % y ETL en el 40 %.
Frente a un analista de datos, un ingeniero de datos tiene una prima salarial de alrededor del 70 % y un científico de
datos de alrededor del 52 %. Ninguna habilidad por sí sola mostró una prima concluyente, y el observatorio lo dice así,
en lugar de mostrar un número que parezca exacto.

## 7. Conclusiones y cierre (1:00)

[Señalar «Conclusión».]

Me quedo con tres ideas. Primera: si a la inteligencia artificial le damos un contexto versionado y le pedimos no
inventar, cita cifras que se pueden verificar. Segunda: un verificador independiente del modelo es una forma práctica
de auditar lo que el modelo escribe, aunque todavía debemos ampliar su cobertura. Tercera: decir «no hay evidencia
suficiente» es parte del producto, no un fracaso.

También somos claros con el alcance: demostramos que el enfoque es técnicamente viable; todavía no medimos su efecto
sobre decisiones curriculares reales. Ese es el siguiente paso, junto con sumar fuentes que publiquen salario, como el
Servicio Público de Empleo.

El observatorio se puede consultar en jfbernalp.dev y el código es abierto.

Muchas gracias. Con gusto respondo sus preguntas.

# Versión 2 · Frente al póster (2 minutos)

Hola, soy Juan Felipe Bernal, de UniCafam. [Señalar el título.] Construimos un observatorio del mercado laboral para
roles de datos que usa inteligencia artificial para proponer cambios al currículo, con una regla: la IA no puede
inventar cifras.

[Señalar «Metodología».] El sistema recolecta avisos de empleo cada mes, calcula la demanda de habilidades y los salarios
con sus intervalos, y le entrega eso al modelo como única fuente. Después, un verificador que no depende del modelo
revisa cada cifra que escribe, y una persona decide.

[Señalar el gráfico.] Con el contexto, el verificador marcó menos del 1 % de las cifras; sin él, casi todas. Y cuando el
modelo no tenía datos pero sí las reglas, respondió «dato no disponible» en vez de inventar.

Cuando el verificador marca algo, acierta el 91 % de las veces; su punto débil es que todavía no revisa todos los
formatos de cifras.

Del mercado: SQL y Python dominan, y ser ingeniero o científico de datos paga bastante más que ser analista, pero
ninguna habilidad por sí sola mostró una prima concluyente.

La conclusión: con anclaje y verificación, la IA puede apoyar decisiones curriculares con cifras auditables. ¿Tienen
alguna pregunta?

# Preguntas probables

**¿Por qué no usar solo el modelo de lenguaje para extraer las habilidades, si fue mejor?**
La diferencia en habilidades fue pequeña (0,89 frente a 0,85) y en el rol no fue concluyente. Las reglas son
reproducibles mes a mes y cada decisión se puede rastrear; el modelo cambia con cada versión y hay que volver a
validarlo. Por eso proponemos usar el modelo donde sí aporta mucho, que es en los años de experiencia.

**¿Los avisos de empleo representan todo el mercado?**
No. Los avisos en línea no son una muestra representativa y dependen de los términos de búsqueda; lo decimos en las
limitaciones. Por eso estamos explorando el Servicio Público de Empleo, que es la bolsa oficial y sirve para comparar.

**¿Por qué excluyeron LinkedIn?**
Su robots.txt prohíbe el acceso automatizado sin permiso. Lo excluimos de todos los análisis del estudio y le
escribimos pidiendo autorización; hasta recibirla no se consulta.

**¿Cómo saben que el verificador funciona?**
Se etiquetaron 234 cifras generadas sin saber en qué condición ni con qué modelo se habían producido, y una segunda
persona auditó una parte a ciegas, con un acuerdo sustancial (kappa de 0,80). Así medimos su precisión (0,91) y su
exhaustividad. Reportamos el intervalo de la exhaustividad porque es amplio.

**¿Quién etiquetó las cifras?**
Una anotadora, con apoyo de una herramienta de IA. Por eso hicimos una auditoría humana ciega de una muestra, sin IA, y
lo declaramos en el artículo.

**¿Qué significa que una prima sea «concluyente»?**
Que su intervalo de confianza del 95 % no incluye el cero y que sigue siendo significativa después de corregir por
comparaciones múltiples (valor q ≤ 0,10). Además, usamos una prueba de equivalencia para no confundir «no hay prima»
con «no tenemos datos suficientes».

**¿Ya se usó para cambiar un programa?**
Todavía no lo medimos. El sistema genera propuestas que una persona aprueba o rechaza, pero evaluar su efecto en
decisiones curriculares reales, con expertos, es el siguiente paso.
