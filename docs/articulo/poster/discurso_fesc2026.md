---
title: "Discurso de la ponencia — Congreso de Investigación e Innovación FESC 2026"
subtitle: "Observatorio auditable del mercado laboral en datos con inteligencia artificial generativa anclada en evidencia"
author: "Juan Felipe Bernal Peña y José Isaías Salas-Hernández · Semillero Codex · UniCafam"
lang: es
---

Todas las cifras vienen del artículo (versión `v0.14.0-articulo`). Entre corchetes van las indicaciones de qué señalar
en el póster; no se leen.

# Versión 1 · Video pregrabado (8 a 9 minutos)

Ritmo de referencia: unas 130 palabras por minuto. El congreso permite máximo 10 minutos.

## 1. Apertura (40 s)

Buenos días. Mi nombre es Juan Felipe Bernal Peña. Soy estudiante de Ciencia de Datos en la Fundación Universitaria
Cafam e integrante del Semillero de Investigación Codex, que dirige el profesor José Isaías Salas-Hernández, coautor de
este trabajo.

Les voy a presentar un observatorio del mercado laboral para los roles de datos que usa inteligencia artificial
generativa, pero con una condición: la inteligencia artificial no puede inventar cifras.

## 2. El problema (1 min)

[Señalar «Problema».]

Las universidades necesitan actualizar sus programas de análisis, ciencia e ingeniería de datos a un mercado que cambia
muy rápido. Una idea cada vez más común es pedirle a un modelo de lenguaje, como ChatGPT o Gemini, que proponga cambios
al currículo.

El problema es que estos modelos escriben con mucha seguridad cifras que no tienen respaldo. Un estudio en economía
encontró que más del 30 % de las citas que generaba GPT-3.5 no existían. Si un modelo nos dice que «SQL aparece en el
60 % de las ofertas de empleo», esa frase solo sirve si podemos verificar de dónde salió el número.

Esa es la pregunta de fondo: ¿cómo usar la inteligencia artificial para apoyar decisiones curriculares sin que invente
los datos?

## 3. Objetivo y preguntas (40 s)

[Señalar «Objetivo».]

Nuestro objetivo fue diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos, con
inteligencia artificial generativa anclada en evidencia, para apoyar la actualización curricular de UniCafam.

Nos hicimos cuatro preguntas: qué tan exacta es la extracción de información de los avisos; si el anclaje reduce las
cifras sin respaldo; qué tan bien las detecta nuestro verificador; y qué nos dice el observatorio sobre el mercado, con
qué incertidumbre.

## 4. Cómo funciona (1 min 30 s)

[Señalar la figura «Cómo funciona», de arriba hacia abajo.]

El sistema tiene dos mitades. La de arriba es determinista y auditable. Cada mes recolecta avisos de empleo de portales
públicos; con reglas explícitas extrae las habilidades, el rol y la experiencia; guarda el texto original en un
histórico protegido, y calcula la demanda de habilidades y las primas salariales con intervalos de confianza y
corrección por comparaciones múltiples.

Con eso se construye un contexto de mercado versionado: un documento con identificador y fecha de corte, donde cada
cifra lleva su tamaño de muestra.

La mitad de abajo es la inteligencia artificial. El modelo recibe ese contexto como única fuente de cifras, junto con
reglas de evidencia: copiar las cifras tal cual y responder «dato no disponible» cuando no exista el dato. Luego un
verificador determinista, que no depende del modelo, revisa cada porcentaje, monto y conteo de ofertas y comprueba que
esté en el contexto y que corresponda a la habilidad o al rol correcto. Al final, una persona revisa las marcas y
decide si aprueba la propuesta.

## 5. Datos y evaluación (50 s)

[Señalar «Datos» y «Evaluación».]

Usamos 472 avisos únicos de siete fuentes entre septiembre y noviembre de 2026. Construimos a mano una referencia de 105
avisos, con una parte anotada por dos personas, y generamos 36 propuestas curriculares en condiciones controladas.

La evaluación siguió la investigación en ciencia del diseño, en tres rondas: pruebas automáticas, comparación contra
etiquetas humanas y la operación real durante tres cortes mensuales.

En lo ético, revisamos el archivo robots.txt de cada fuente. LinkedIn prohíbe el acceso automatizado, así que la
excluimos del estudio y le pedimos permiso. Los correos y teléfonos se enmascararon, y solo se publican agregados.

## 6. Resultados (2 min 30 s)

[Señalar el gráfico E5.]

El resultado principal está en este gráfico. Con el contexto de mercado, el verificador marcó entre el 0 % y el 0,7 %
de las cifras. Sin anclaje, marcó entre el 93,8 % y el 100 %. Es decir, pasamos de casi todas las cifras sin respaldo a
casi ninguna.

Hubo un hallazgo que nos pareció muy interesante: cuando le dimos al modelo solo las reglas de evidencia, pero sin
datos, no inventó cifras. Respondió «dato no disponible». Las reglas evitan que invente; el contexto es lo que le
permite decir algo útil.

[Señalar E4.]

¿Y qué tan confiable es el verificador? Personas etiquetaron 234 cifras generadas. Cuando el verificador marca una
cifra, acierta en el 91 % de los casos. En la muestra no se le escapó ninguna cifra sin respaldo, pero lo reportamos con
honestidad: su exhaustividad estimada es de 0,74, con un intervalo amplio, y hoy sus patrones no revisan cerca de un
tercio de las cifras de mercado, sobre todo los tamaños de muestra. Esa es nuestra principal mejora pendiente.

[Señalar E1 y E6.]

En la extracción comparamos nuestras reglas con un modelo de lenguaje que recibió la misma guía. En habilidades, las
reglas alcanzaron un F1 de 0,85 y el modelo 0,89; en el rol, 0,75 frente a 0,80. El modelo fue claramente mejor en los
años de experiencia. Las reglas son casi tan buenas en habilidades y rol, y tienen una ventaja: cada decisión se puede
rastrear. Por eso proponemos, como hipótesis, una arquitectura híbrida.

[Señalar E7.]

Sobre el mercado: en noviembre, SQL apareció en casi el 60 % de las ofertas, Python en el 55 % y ETL en el 40 %. Frente
a un analista de datos, un ingeniero de datos tiene una prima salarial de alrededor del 70 % y un científico de datos
de alrededor del 52 %. En cambio, ninguna prima por habilidad fue concluyente. Y el observatorio lo dice así, en lugar
de mostrar un número que parezca exacto.

## 7. Conclusiones y cierre (1 min)

[Señalar «Conclusiones».]

Tres ideas para llevarse. Primero: si a la inteligencia artificial le damos un contexto versionado y le prohibimos
inventar, cita cifras verificables. Segundo: un verificador independiente del modelo es una forma práctica de auditar
lo que el modelo escribe, aunque todavía debemos mejorar su cobertura. Tercero: decir «no hay evidencia suficiente» es
parte del producto, no un fracaso.

Somos claros con el alcance: demostramos la factibilidad técnica, no el efecto sobre las decisiones curriculares. Ese
es el siguiente paso, junto con sumar fuentes que publiquen salario, como el Servicio Público de Empleo.

El código es abierto y el observatorio se puede consultar en jfbernalp.dev; el código QR del póster lleva allí.

Muchas gracias.

# Versión 2 · Frente al póster (2 minutos)

Hola, soy Juan Felipe Bernal, de UniCafam. [Señalar el título.] Construimos un observatorio del mercado laboral para
roles de datos que usa inteligencia artificial para proponer cambios al currículo, con una regla: la IA no puede
inventar cifras.

[Señalar la figura.] El sistema recolecta avisos de empleo cada mes, calcula la demanda de habilidades y los salarios
con sus intervalos, y le entrega eso al modelo como única fuente. Después, un verificador que no depende del modelo
revisa cada cifra que escribe.

[Señalar E5.] Con el contexto, el verificador marcó menos del 1 % de las cifras; sin él, casi todas. Y cuando el modelo
no tenía datos pero sí las reglas, respondió «dato no disponible» en vez de inventar.

[Señalar E4.] Cuando el verificador marca algo, acierta el 91 % de las veces; su punto débil es que aún no revisa todos
los formatos de cifras.

[Señalar E7.] Del mercado: SQL y Python dominan, y ser ingeniero o científico de datos paga bastante más que ser
analista, pero ninguna habilidad por sí sola mostró una prima concluyente.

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
Personas etiquetaron 234 cifras generadas, sin saber en qué condición ni con qué modelo se habían generado, y una
segunda persona auditó una parte. Así medimos su precisión (0,91) y su exhaustividad. Reportamos el intervalo de la
exhaustividad porque es amplio.

**¿Qué significa que una prima sea «concluyente»?**
Que su intervalo de confianza del 95 % no incluye el cero y que sigue siendo significativa después de corregir por
comparaciones múltiples (valor q ≤ 0,10). Además, usamos una prueba de equivalencia para no confundir «no hay prima»
con «no tenemos datos suficientes».

**¿Ya se usó para cambiar un programa?**
Todavía no lo medimos. El sistema genera propuestas que una persona aprueba o rechaza, pero evaluar su efecto en
decisiones curriculares reales, con expertos, es el siguiente paso.
