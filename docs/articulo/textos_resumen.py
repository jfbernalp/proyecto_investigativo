TITULO_ES = ("Observatorio auditable del mercado laboral en datos con IA generativa anclada en evidencia: diseño y "
             "evaluación")
TITULO_EN = ("An auditable observatory of the data job market with evidence-grounded generative AI: design and "
             "evaluation")
RESUMEN = (
    'Las instituciones de educación superior necesitan ajustar sus programas en datos a un mercado laboral '
    'cambiante, y los modelos de lenguaje propuestos para el diseño curricular producen cifras sin respaldo. El '
    'objetivo fue diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos que integra '
    'inteligencia artificial generativa anclada en evidencia, desarrollado para la actualización curricular de la '
    'Fundación Universitaria Cafam (UniCafam). Siguiendo la investigación en ciencia del diseño, se construyó un '
    'sistema que recolecta cada mes avisos de portales de empleo, extrae habilidades, rol y experiencia con reglas '
    'explícitas, estima la demanda y las primas salariales con intervalos de confianza y pruebas de equivalencia, y '
    'entrega a un modelo de lenguaje un contexto de mercado versionado como única fuente de cifras. Un verificador '
    'determinista revisa los porcentajes, montos y conteos generados, y una persona aprueba cada propuesta. La '
    'evaluación usó 472 avisos únicos de siete fuentes, de septiembre a noviembre de 2026, y 36 generaciones '
    'controladas. Con el contexto, el verificador marcó entre 0 % y 0,7 % de las cifras revisadas; sin anclaje, '
    'entre 93,8 % y 100 %. Sus marcas tuvieron una precisión de 0,91 y su exhaustividad estimada fue de 0,74, con '
    'un intervalo amplio. Frente a 105 avisos anotados, las reglas alcanzaron un F1 de 0,85 en habilidades y una '
    'exactitud de 0,75 en el rol; un modelo de lenguaje con la misma guía obtuvo 0,89 y 0,80. Con 176 ofertas con '
    'salario, las primas de los roles de ingeniería y ciencia de datos frente al analista fueron concluyentes, pero '
    'ninguna por habilidad. En condiciones controladas, el contexto versionado se asoció con muchas menos cifras '
    'sin respaldo, lo que respalda la factibilidad técnica del enfoque, no su efecto curricular; declarar la '
    'ausencia de evidencia es una función central del observatorio.')
ABSTRACT = (
    'Higher education institutions need to align their data programs with a fast-changing labor market, and the '
    'language models proposed to support curriculum design produce unsupported figures. This study aimed to design '
    'and evaluate an auditable observatory of the labor market for data roles that integrates evidence-grounded '
    'generative artificial intelligence, developed for curriculum updating at Fundación Universitaria Cafam '
    '(UniCafam), Colombia. Following design science research, we built a system that collects job postings monthly '
    'from online job boards, extracts skills, role and experience with explicit rules, estimates demand and wage '
    'premiums with confidence intervals, multiple-comparison correction and equivalence tests, and provides a '
    'language model with a versioned market context as its only source of figures. A deterministic verifier checks '
    'the generated percentages, amounts and counts, and a person approves each proposal. The evaluation used 472 '
    'unique postings from seven sources, from September to November 2026, and 36 controlled generations. With the '
    'context, the verifier flagged between 0% and 0.7% of the checked figures; without grounding, between 93.8% and '
    '100%. Its flags had a precision of 0.91 and its estimated recall was 0.74, with a wide interval. Against 105 '
    'annotated postings, the rules reached an F1 of 0.85 for skills and an accuracy of 0.75 for role; a language '
    'model given the same guide obtained 0.89 and 0.80. With 176 postings reporting salary, the premiums of data '
    'engineering and data science roles over the analyst role were conclusive, while no skill premium was. We '
    'conclude that, under controlled conditions, the versioned context was associated with far fewer unsupported '
    'figures, which supports the technical feasibility of the approach, not its effect on curriculum decisions, and '
    'that reporting the absence of evidence is a core function of the observatory.')
PALABRAS = ("mercado laboral, ciencia de datos, avisos de empleo, inteligencia artificial generativa, alucinación, "
            "verificación de datos, diseño curricular, investigación en ciencia del diseño.")
KEYWORDS = ("labor market, data science, job postings, generative artificial intelligence, hallucination, fact "
            "verification, curriculum design, design science research.")
AFILIACION = ("Estudiante de Ciencia de Datos, Fundación Universitaria Cafam (UniCafam), Facultad de Ingeniería, "
              "Semillero de Investigación Codex, ORCID https://orcid.org/0009-0005-2327-8974, Bogotá, Colombia, "
              "juan.bernal@unicafam.edu.co.")
AUTORES = ("Juan Felipe Bernal Peña", "José Isaías Salas-Hernández")
AFILIACION_2 = ("Doctor en Ciencias de la Educación, Fundación Universitaria Cafam (UniCafam), Facultad de Ingeniería, "
                "Semillero de Investigación Codex (director), ORCID https://orcid.org/0000-0002-6601-2720, Bogotá, "
                "Colombia, jose.salas@unicafam.edu.co.")
CORREO_2 = "jose.salas@unicafam.edu.co"

if __name__ == "__main__":
    for n, t in (("título es", TITULO_ES), ("título en", TITULO_EN), ("resumen", RESUMEN), ("abstract", ABSTRACT)):
        print(n, len(t.split()))
