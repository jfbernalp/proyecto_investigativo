"""
Llena el formato oficial de póster del Congreso FESC 2026 («Formato poster.pptx», 7,5 × 10 in) con el contenido del
póster del observatorio, conservando el encabezado institucional, los títulos de sección y los cuadros de la plantilla.
Cifras: manuscrito_aibi.md (v0.14.0-articulo).

    python docs/articulo/poster/llenar_formato_fesc.py     (requiere python-pptx 1.0)
"""
import re
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches, Pt

SALIDA_DIR = Path(__file__).resolve().parent.parent / "salida"
PLANTILLA = SALIDA_DIR / "Formato poster.pptx"
SALIDA = SALIDA_DIR / "Poster_FESC2026_formato_oficial.pptx"

AZUL = RGBColor(0x1B, 0x2F, 0x63)
ROJO = RGBColor(0xEA, 0x00, 0x00)
TEXTO = RGBColor(0x26, 0x2B, 0x33)
GRIS = RGBColor(0x5B, 0x66, 0x76)


def sin_cortes(texto: str) -> str:
    """Espacios no separables para que una cifra no quede partida entre líneas («30 %», «n = 176», «[0,32; 0,98]»)."""
    nbsp = "\u00a0"
    texto = texto.replace(" %", nbsp + "%").replace("n = ", f"n{nbsp}={nbsp}").replace(" vs. ", f"{nbsp}vs.{nbsp}")
    return re.sub(r"\[([^\]]+?); ([^\]]+?)\]", lambda m: f"[{m.group(1)};{nbsp}{m.group(2)}]", texto)


def parrafos(tf, bloques, tam=9.0, interlineado=2):
    """bloques: lista de párrafos; cada uno es una lista de (texto, {negrita, color, tam}) o un texto simple.
    Un párrafo que empieza con «• » se escribe como viñeta con sangría francesa."""
    tf.clear()
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    for i, bloque in enumerate(bloques):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(interlineado)
        runs = [(bloque, {})] if isinstance(bloque, str) else bloque
        if runs[0][0].startswith("• "):
            p.level = 0
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(Inches(0.13)))
            pPr.set("indent", str(-Inches(0.13)))
        for texto, fmt in runs:
            r = p.add_run()
            r.text = sin_cortes(texto)
            r.font.size = Pt(fmt.get("tam", tam))
            r.font.bold = fmt.get("negrita", False)
            r.font.color.rgb = fmt.get("color", TEXTO)


def margenes(tf, sup=0.06, lat=0.08):
    tf.margin_top = tf.margin_bottom = Inches(sup)
    tf.margin_left = tf.margin_right = Inches(lat)


prs = Presentation(PLANTILLA)
slide = prs.slides[0]
cuadro = {sh.name: sh for sh in slide.shapes}

# ── Título y autores ────────────────────────────────────────────────────────
titulo = cuadro["CuadroTexto 64"]
titulo.left, titulo.top, titulo.width, titulo.height = Inches(0.25), Inches(2.5), Inches(7.0), Inches(0.78)
tf = titulo.text_frame
margenes(tf, 0, 0)
parrafos(tf, [
    [("Observatorio auditable del mercado laboral en datos con inteligencia artificial generativa anclada en evidencia",
      {"negrita": True, "color": AZUL, "tam": 12.5})],
    [("Juan Felipe Bernal Peña", {"negrita": True}), (" (Ciencia de Datos, juan.bernal@unicafam.edu.co) · ", {}),
     ("José Isaías Salas-Hernández", {"negrita": True}), (" (Facultad de Ingeniería, jose.salas@unicafam.edu.co) · "
     "Semillero de Investigación Codex, Fundación Universitaria Cafam (UniCafam)", {})],
], tam=7.5, interlineado=1)
for p in tf.paragraphs:
    p.alignment = PP_ALIGN.CENTER

# ── Introducción ────────────────────────────────────────────────────────────
tf = cuadro["CuadroTexto 65"].text_frame
margenes(tf)
parrafos(tf, [
    "Los modelos de lenguaje que se proponen para diseñar programas académicos producen cifras sin respaldo: en "
    "economía, más del 30 % de las citas generadas por GPT-3.5 no existían (Buchanan et al., 2024).",
    [("Objetivo: ", {"negrita": True, "color": AZUL}),
     ("diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos que integra IA generativa "
      "anclada en evidencia, para apoyar la actualización curricular de UniCafam.", {})],
    [("Principio de diseño: ", {"negrita": True, "color": AZUL}),
     ("el modelo no aporta cifras; las copia de un contexto de mercado versionado y un verificador independiente "
      "comprueba que lo haga.", {})],
], tam=9, interlineado=4)

# ── Metodología ─────────────────────────────────────────────────────────────
tf = cuadro["CuadroTexto 67"].text_frame
margenes(tf)
parrafos(tf, [
    [("Investigación en ciencia del diseño ", {"negrita": True, "color": AZUL}),
     ("(Hevner et al., 2004), evaluada en tres rondas: automática, humana y caso real.", {})],
    "• Datos: 472 avisos únicos de 7 portales de empleo, septiembre a noviembre de 2026.",
    "• Extracción con reglas explícitas: 31 habilidades, rol, nivel y años de experiencia.",
    "• Primas salariales: MCO sobre log(salario), errores HC3, IC 95 %, corrección de Benjamini–Hochberg y prueba de "
    "equivalencia (±15 %).",
    "• IA: el LLM (Gemini) recibe el contexto versionado como única fuente; un verificador determinista revisa "
    "porcentajes, montos y conteos, y una persona aprueba.",
    "• Evaluación: 105 avisos anotados a mano; 36 propuestas generadas (con contexto, solo reglas, sin anclaje); 234 "
    "cifras etiquetadas por personas (Min et al., 2023).",
], tam=7.5, interlineado=2)

# ── Resultados: gráfico E5 arriba y cifras clave abajo ─────────────────────
caja = cuadro["CuadroTexto 69"]
datos = CategoryChartData(number_format='0.0" %"')
datos.categories = ["Argon", "Flash", "Argon ", "Flash "]
datos.add_series("Con contexto", (0.7, 0.0, None, None))
datos.add_series("Sin anclaje", (None, None, 100, 93.8))
marco = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, caja.left + Inches(0.05), caja.top + Inches(0.05),
                               caja.width - Inches(0.1), Inches(1.5), datos)
marco.name = "Gráfico E5"
graf = marco.chart
graf.has_title = True
graf.chart_title.text_frame.text = "E5 · % de cifras marcadas sin respaldo"
graf.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(8)
graf.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
graf.chart_title.text_frame.paragraphs[0].runs[0].font.color.rgb = AZUL
graf.has_legend = True
graf.legend.position = XL_LEGEND_POSITION.RIGHT
graf.legend.include_in_layout = False
graf.legend.font.size = Pt(7)
graf.font.size = Pt(7)
graf.value_axis.maximum_scale = 115
graf.value_axis.has_major_gridlines = False
graf.value_axis.visible = False
graf.category_axis.tick_labels.font.size = Pt(7)
plot = graf.plots[0]
plot.overlap = 100
plot.gap_width = 60
plot.has_data_labels = True
plot.data_labels.number_format = '0.0" %"'
plot.data_labels.number_format_is_linked = False
plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.font.size = Pt(7)
for serie, color in zip(plot.series, (AZUL, ROJO)):
    serie.format.fill.solid()
    serie.format.fill.fore_color.rgb = color

tf = caja.text_frame
margenes(tf)
tf.margin_top = Inches(1.6)
parrafos(tf, [
    [("Anclaje (E5): ", {"negrita": True, "color": AZUL}),
     ("con contexto se marcó el 0–0,7 % de las cifras; sin anclaje, el 93,8–100 %. Solo con reglas de evidencia, el "
      "modelo respondió «dato no disponible» en lugar de inventar.", {})],
    [("Verificador (E4): ", {"negrita": True, "color": AZUL}),
     ("precisión 0,91; exhaustividad estimada 0,74 [0,32; 0,98]; revisa el 69 % de las cifras de mercado.", {})],
    [("Extracción (E1, E6), reglas frente a LLM: ", {"negrita": True, "color": AZUL}),
     ("F1 de habilidades 0,85 vs. 0,89; rol 0,75 vs. 0,80; años de experiencia 0,64 vs. 0,83.", {})],
    [("Mercado (E7, nov., n = 213): ", {"negrita": True, "color": AZUL}),
     ("SQL 59,6 %, Python 54,9 %, ETL 40,4 %. Frente a analista, ingeniero de datos +69,5 % [44,6; 98,8] y científico "
      "+52,1 % [30,4; 77,4]; ninguna prima por habilidad fue concluyente (n = 176).", {})],
], tam=8.5, interlineado=5)

# ── Conclusión ──────────────────────────────────────────────────────────────
tf = cuadro["CuadroTexto 71"].text_frame
margenes(tf)
parrafos(tf, [
    "• Con un contexto versionado, el modelo cita cifras verificables; sin datos, las reglas lo llevan a abstenerse.",
    "• Un verificador independiente del modelo marca con precisión las cifras sin respaldo; falta ampliar su cobertura.",
    "• Declarar «no concluyente» es parte del producto. Se demostró la factibilidad técnica, no el efecto sobre "
    "decisiones curriculares.",
    [("Observatorio: jfbernalp.dev · Código: github.com/jfbernalp/proyecto_investigativo (v0.14.0-articulo)",
      {"color": GRIS, "tam": 7})],
], tam=8.5, interlineado=3)

# ── Referencias (la plantilla no trae cuadro bajo el título) ─────────────────
ref = slide.shapes.add_textbox(Inches(0), Inches(9.34), Inches(3.58), Inches(0.64))
ref.name = "Referencias"
tf = ref.text_frame
margenes(tf, 0.02, 0.08)
parrafos(tf, [
    "Buchanan, J., Hill, S. y Shapoval, O. (2024). ChatGPT hallucinates non-existent citations: Evidence from "
    "economics. The American Economist, 69(1), 80–87.",
    "Hevner, A. R., March, S. T., Park, J. y Ram, S. (2004). Design science in information systems research. MIS "
    "Quarterly, 28(1), 75–106.",
    "Min, S. et al. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text "
    "generation. EMNLP 2023, 12076–12100.",
], tam=5.5, interlineado=1)

for nombre in ("CuadroTexto 65", "CuadroTexto 67", "CuadroTexto 69", "CuadroTexto 71"):
    cuadro[nombre].text_frame.vertical_anchor = MSO_ANCHOR.TOP

prs.save(SALIDA)
print("Póster en formato FESC:", SALIDA)
