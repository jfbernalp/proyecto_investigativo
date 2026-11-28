"""
Llena la plantilla de presentación del Congreso FESC 2026 (PLANTILLA.pptx, 16:9) siguiendo el discurso
(discurso_fesc2026.md): una diapositiva por parte del discurso, con el texto de esa parte en las notas del orador.
Cifras: manuscrito_aibi.md (v0.14.0-articulo).

    python docs/articulo/poster/llenar_presentacion_fesc.py     (requiere python-pptx 1.0)
"""
import copy
import io
import re
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches, Pt

AQUI = Path(__file__).resolve().parent
SALIDA_DIR = AQUI.parent / "salida"
PLANTILLA = SALIDA_DIR / "PLANTILLA.pptx"
SALIDA = SALIDA_DIR / "Presentacion_FESC2026_JuanFelipeBernal.pptx"
DISCURSO = AQUI / "discurso_fesc2026.md"
FIGURA = AQUI.parent / "figuras" / "arquitectura.png"
QR = AQUI / "qr_sitio.png"

AZUL = RGBColor(0x1B, 0x2F, 0x63)
ROJO = RGBColor(0xD9, 0x1E, 0x1E)
TEXTO = RGBColor(0x26, 0x2B, 0x33)
GRIS = RGBColor(0x5B, 0x66, 0x76)
SUAVE = RGBColor(0xEE, 0xF2, 0xF8)
NBSP = " "


def sin_cortes(t: str) -> str:
    t = t.replace(" %", NBSP + "%").replace("n = ", f"n{NBSP}={NBSP}")
    return re.sub(r"\[([^\]]+?); ([^\]]+?)\]", lambda m: f"[{m.group(1)};{NBSP}{m.group(2)}]", t)


def caja(slide, x, y, w, h, bloques, tam=20, color=TEXTO, alinear=PP_ALIGN.LEFT, ancla=MSO_ANCHOR.TOP, nombre=None,
         espacio=6):
    """bloques: lista de párrafos; cada uno es texto o lista de (texto, {negrita, color, tam}). «• » = viñeta."""
    sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if nombre:
        sh.name = nombre
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = ancla
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, b in enumerate(bloques):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alinear
        p.space_after = Pt(espacio)
        runs = [(b, {})] if isinstance(b, str) else b
        if runs[0][0].startswith("• "):
            runs = [(runs[0][0][2:], runs[0][1])] + runs[1:]
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(Inches(0.3)))
            pPr.set("indent", str(-Inches(0.3)))
            bu = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buChar", {"char": "•"})
            pPr.append(bu)
        for texto, fmt in runs:
            r = p.add_run()
            r.text = sin_cortes(texto)
            r.font.size = Pt(fmt.get("tam", tam))
            r.font.bold = fmt.get("negrita", False)
            r.font.color.rgb = fmt.get("color", color)
    return sh


def tarjeta(slide, x, y, w, h, color=SUAVE):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def titulo(slide, texto):
    caja(slide, 0.7, 2.25, 11.9, 0.7, [[(texto, {"negrita": True, "color": AZUL})]], tam=30, nombre="Título")


def estilo_grafico(graf, titulo_txt=None, leyenda=True):
    graf.font.size = Pt(14)
    graf.font.color.rgb = TEXTO
    graf.has_title = bool(titulo_txt)
    if titulo_txt:
        graf.chart_title.text_frame.text = titulo_txt
        run = graf.chart_title.text_frame.paragraphs[0].runs[0]
        run.font.size, run.font.bold, run.font.color.rgb = Pt(16), True, AZUL
    graf.has_legend = leyenda
    if leyenda:
        graf.legend.position = XL_LEGEND_POSITION.BOTTOM
        graf.legend.include_in_layout = False
        graf.legend.font.size = Pt(14)


def secciones_discurso():
    """Texto hablado de cada parte de la versión 1, sin indicaciones entre corchetes."""
    t = DISCURSO.read_text(encoding="utf-8")
    v1 = t[t.index("## 1. Apertura"):t.index("# Versión 2")]
    partes = {}
    for bloque in re.split(r"^## ", v1, flags=re.M)[1:]:
        cab, cuerpo = bloque.split("\n", 1)
        partes[int(cab.split(".")[0])] = cuerpo.strip()
    return partes


def limpiar(t):
    t = re.sub(r"\[[^\]]*\]\s*", "", t).replace("✂ ", "(Opcional si falta tiempo) ")
    return re.sub(r"\n(?!\n)", " ", t).strip()


prs = Presentation(PLANTILLA)
portada, base = prs.slides[0], prs.slides[1]
banner = next(sh for sh in base.shapes if sh.shape_type == 13)
banner_blob = banner.image.blob
recorte = (banner.crop_left, banner.crop_right, banner.crop_top, banner.crop_bottom)
blanco = next(l for l in prs.slide_layouts if l.name == "En blanco")
discurso = secciones_discurso()


def nueva(notas):
    s = prs.slides.add_slide(blanco)
    pic = s.shapes.add_picture(io.BytesIO(banner_blob), banner.left, banner.top, banner.width, banner.height)
    pic.name = "Encabezado FESC"
    # La plantilla recorta la imagen del encabezado; sin el mismo recorte se ve aplastada
    pic.crop_left, pic.crop_right, pic.crop_top, pic.crop_bottom = recorte
    s.notes_slide.notes_text_frame.text = notas
    return s


# ── 1. Portada ──────────────────────────────────────────────────────────────
cuadro = next(sh for sh in portada.shapes if sh.name == "CuadroTexto 6")
cuadro.left, cuadro.top, cuadro.width, cuadro.height = Inches(0.97), Inches(2.75), Inches(9.8), Inches(3.6)
tf = cuadro.text_frame
tf.auto_size = MSO_AUTO_SIZE.NONE
tf.word_wrap = True
valores = [
    ("Observatorio auditable del mercado laboral en datos con inteligencia artificial generativa anclada en evidencia", 30, True, AZUL),
    ("", 12, False, TEXTO),
    ("Juan Felipe Bernal Peña · Coautor: José Isaías Salas-Hernández", 20, True, TEXTO),
    ("Semillero de Investigación Codex · Programa de Ciencia de Datos, Facultad de Ingeniería", 18, False, TEXTO),
    ("Fundación Universitaria Cafam (UniCafam), Bogotá", 18, False, TEXTO),
]
for p, (texto, tam, negrita, color) in zip(tf.paragraphs, valores):
    for r in list(p.runs)[1:]:
        r._r.getparent().remove(r._r)
    r = p.runs[0] if p.runs else p.add_run()
    r.text = texto
    r.font.size, r.font.bold, r.font.color.rgb = Pt(tam), negrita, color
# El recuadro del logo se retira: el logo de UniCafam se pega en su lugar en PowerPoint
logo = next(sh for sh in portada.shapes if sh.name == "Rectángulo 5")
logo._element.getparent().remove(logo._element)
portada.notes_slide.notes_text_frame.text = limpiar(discurso[1])

# La diapositiva base de la plantilla se elimina; todas las de contenido se crean con su encabezado
lista = prs.slides._sldIdLst
prs.part.drop_rel(lista[1].rId)
lista.remove(lista[1])

# ── 2. Problema ─────────────────────────────────────────────────────────────
s = nueva(limpiar(discurso[2]))
titulo(s, "El problema: cifras que nadie puede verificar")
caja(s, 0.7, 3.25, 6.3, 3.6, [
    "Las universidades deben actualizar sus programas de datos a un mercado que cambia rápido.",
    "Cada vez se usan modelos de lenguaje para proponer cambios al currículo…",
    [("…pero escriben con seguridad cifras sin respaldo.", {"negrita": True, "color": ROJO})],
], tam=22, espacio=14)
tarjeta(s, 7.6, 3.2, 5.05, 1.9)
caja(s, 7.95, 3.35, 4.4, 1.7, [[("30 %", {"negrita": True, "color": ROJO, "tam": 54})],
                               "de las citas generadas por GPT-3.5 no existían (Buchanan et al., 2024)"], tam=16, espacio=2)
tarjeta(s, 7.6, 5.35, 5.05, 1.6)
caja(s, 7.95, 5.5, 4.4, 1.4, [[("«SQL aparece en el 60 % de las ofertas»", {"negrita": True, "color": AZUL, "tam": 20})],
                              "¿De dónde sale ese número?"], tam=16, espacio=4)

# ── 3. Objetivo ─────────────────────────────────────────────────────────────
s = nueva(limpiar(discurso[3]))
titulo(s, "Objetivo y principio de diseño")
caja(s, 0.7, 3.2, 11.9, 1.3, [[("Objetivo: ", {"negrita": True, "color": AZUL}),
     ("diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos, con IA generativa anclada en "
      "evidencia, para apoyar la actualización curricular de UniCafam.", {})]], tam=22)
tarjeta(s, 0.7, 4.75, 11.95, 2.2, RGBColor(0xFB, 0xF1, 0xDF))
caja(s, 1.2, 4.9, 10.95, 1.9, [[("El modelo no aporta cifras: las copia de un contexto de mercado versionado, "
                                 "y un verificador independiente comprueba que lo haga.", {"negrita": True, "color": AZUL})]],
     tam=26, ancla=MSO_ANCHOR.MIDDLE, alinear=PP_ALIGN.CENTER)

# ── 4. Cómo funciona ────────────────────────────────────────────────────────
s = nueva(limpiar(discurso[4]))
titulo(s, "Cómo funciona")
alto = 4.3
s.shapes.add_picture(str(FIGURA), Inches(0.7), Inches(3.0), height=Inches(alto)).name = "Arquitectura"
ancho = alto * 2400 / 1488
xd = 0.7 + ancho + 0.4
caja(s, xd, 3.1, 13.33 - xd - 0.5, 4.2, [
    [("Parte auditable", {"negrita": True, "color": AZUL})],
    "Recolección mensual, reglas explícitas, histórico protegido y estadística con intervalos.",
    [("Parte de IA", {"negrita": True, "color": AZUL})],
    "El modelo solo usa el contexto; el verificador revisa cada cifra.",
    [("La máquina marca; la persona decide.", {"negrita": True, "color": ROJO})],
], tam=16, espacio=8)

# ── 5. Evaluación ───────────────────────────────────────────────────────────
s = nueva(limpiar(discurso[5]))
titulo(s, "Cómo lo evaluamos: ciencia del diseño en tres rondas")
for i, (r, d) in enumerate([("Automática", "Efecto del anclaje y poder explicativo de la taxonomía"),
                            ("Humana", "Extracción frente a 105 avisos anotados y verificador frente a 234 cifras etiquetadas"),
                            ("Caso real", "Tres cortes mensuales en operación, sep.–nov. 2026")]):
    x = 0.7 + i * 4.05
    tarjeta(s, x, 3.15, 3.8, 2.15)
    caja(s, x + 0.3, 3.3, 3.2, 1.9, [[(r, {"negrita": True, "color": AZUL, "tam": 22})], d], tam=16, espacio=6)
for i, (n, d) in enumerate([("472", "avisos únicos de 7 portales"), ("105", "avisos anotados a mano"),
                            ("36", "propuestas generadas en 3 condiciones"), ("234", "cifras etiquetadas por personas")]):
    x = 0.7 + i * 3.05
    caja(s, x, 5.55, 2.9, 0.75, [[(n, {"negrita": True, "color": ROJO})]], tam=36)
    caja(s, x, 6.3, 2.8, 0.6, [d], tam=14, color=GRIS)
caja(s, 0.7, 6.95, 11.9, 0.4, ["Legal y ético: Ley 1581 de 2012 (correos y teléfonos enmascarados; solo agregados). robots.txt "
                               "como línea base: LinkedIn se excluyó y se le pidió permiso."], tam=12, color=GRIS)

# Resultados: el discurso de la parte 6 se reparte por indicación [Señalar …]
texto6 = discurso[6].replace("✂ [Diapositiva", "[Diapositiva")
notas_e5, notas_e4, notas_ext, notas_merc = [limpiar(p) for p in re.split(r"(?=\[(?:Señalar|Diapositiva))", texto6)
                                             if limpiar(p)]
notas_ext = "(Diapositiva de respaldo: solo si preguntan por la extracción) " + notas_ext

# ── 6. Anclaje (E5) ─────────────────────────────────────────────────────────
s = nueva(notas_e5)
titulo(s, "Con contexto, casi ninguna cifra sin respaldo")
datos = CategoryChartData(number_format='0.0" %"')
datos.categories = ["Gemini 4 Argon", "Gemini 3.8 Flash", "Gemini 4 Argon ", "Gemini 3.8 Flash "]
datos.add_series("Con contexto", (0.7, 0.0, None, None))
datos.add_series("Sin anclaje", (None, None, 100, 93.8))
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(3.0), Inches(7.6), Inches(4.3), datos)
g.name = "Gráfico E5"
graf = g.chart
estilo_grafico(graf, "Cifras marcadas sin respaldo (%)")
graf.value_axis.maximum_scale = 115
graf.value_axis.visible = False
graf.value_axis.has_major_gridlines = False
graf.category_axis.tick_labels.font.size = Pt(13)
plot = graf.plots[0]
plot.overlap, plot.gap_width = 100, 60
plot.has_data_labels = True
plot.data_labels.number_format, plot.data_labels.number_format_is_linked = '0.0" %"', False
plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.font.size = Pt(14)
for serie, color in zip(plot.series, (AZUL, ROJO)):
    serie.format.fill.solid()
    serie.format.fill.fore_color.rgb = color
tarjeta(s, 8.6, 3.2, 4.1, 3.8)
caja(s, 8.9, 3.4, 3.5, 3.5, [
    [("0–0,7 %", {"negrita": True, "color": AZUL, "tam": 30})], "con el contexto de mercado",
    [("93,8–100 %", {"negrita": True, "color": ROJO, "tam": 30})], "sin anclaje",
    [("Solo con reglas, sin datos:", {"negrita": True})], "«dato no disponible», en vez de inventar",
], tam=15, espacio=4)

# ── 7. Verificador (E4) ─────────────────────────────────────────────────────
s = nueva(notas_e4)
titulo(s, "¿Qué tan confiable es el verificador?")
for i, (n, d, nota) in enumerate([("0,91", "precisión", "de cada 100 marcas, 91 son cifras realmente sin respaldo"),
                                  ("0,74", "exhaustividad estimada", "intervalo amplio: [0,32; 0,98]"),
                                  ("69 %", "cobertura", "de las cifras de mercado que revisa hoy")]):
    x = 0.7 + i * 4.05
    tarjeta(s, x, 3.2, 3.8, 3.0)
    caja(s, x + 0.3, 3.4, 3.2, 2.7, [[(n, {"negrita": True, "color": AZUL, "tam": 54})],
                                     [(d, {"negrita": True})], nota], tam=16, espacio=4)
caja(s, 0.7, 6.45, 11.9, 0.7, ["234 cifras etiquetadas por personas, sin conocer la condición ni el modelo. "
                               "Mejora pendiente: ampliar la cobertura (sobre todo los tamaños de muestra, «n = 43»)."],
     tam=15, color=GRIS)

# ── 8. Extracción (opcional) ────────────────────────────────────────────────
s = nueva(notas_ext)
titulo(s, "Extracción: reglas explicables frente a un modelo de lenguaje")
datos = CategoryChartData(number_format="0.00")
datos.categories = ["Habilidades (F1)", "Rol", "Nivel", "Años de experiencia"]
datos.add_series("Reglas", (0.854, 0.752, 0.714, 0.639))
datos.add_series("LLM con la misma guía", (0.888, 0.800, 0.819, 0.833))
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(3.0), Inches(8.2), Inches(4.3), datos)
g.name = "Gráfico extracción"
graf = g.chart
estilo_grafico(graf, "Frente a 105 avisos anotados a mano")
graf.value_axis.maximum_scale, graf.value_axis.minimum_scale = 1.0, 0
graf.value_axis.visible = False
graf.value_axis.has_major_gridlines = False
plot = graf.plots[0]
plot.gap_width = 60
plot.has_data_labels = True
plot.data_labels.number_format, plot.data_labels.number_format_is_linked = "0.00", False
plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.font.size = Pt(14)
for serie, color in zip(plot.series, (AZUL, RGBColor(0xD9, 0x93, 0x2F))):
    serie.format.fill.solid()
    serie.format.fill.fore_color.rgb = color
tarjeta(s, 9.2, 3.2, 3.5, 3.8)
caja(s, 9.5, 3.4, 2.9, 3.5, ["Diferencias pequeñas en habilidades y rol.", "El LLM gana claramente en años de experiencia.",
                             [("Propuesta: arquitectura híbrida, con reglas auditables donde la ventaja del modelo es pequeña.",
                               {"negrita": True, "color": AZUL})]], tam=16, espacio=10)

# ── 9. Mercado (E7) ─────────────────────────────────────────────────────────
s = nueva(notas_merc)
titulo(s, "Lo que dice el mercado (noviembre de 2026)")
datos = CategoryChartData(number_format='0.0" %"')
datos.categories = ["SQL", "Python", "ETL", "Estadística", "Power BI"]
datos.add_series("% de ofertas", (59.6, 54.9, 40.4, 36.6, 30.0))
g = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(3.0), Inches(6.6), Inches(4.3), datos)
g.name = "Gráfico demanda"
graf = g.chart
estilo_grafico(graf, "Habilidades más pedidas (% de 213 ofertas)", leyenda=False)
graf.category_axis.reverse_order = True
graf.category_axis.tick_labels.font.size = Pt(15)
graf.value_axis.visible = False
graf.value_axis.has_major_gridlines = False
graf.value_axis.maximum_scale = 75
plot = graf.plots[0]
plot.gap_width = 50
plot.has_data_labels = True
plot.data_labels.number_format, plot.data_labels.number_format_is_linked = '0.0" %"', False
plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.font.size = Pt(14)
plot.series[0].format.fill.solid()
plot.series[0].format.fill.fore_color.rgb = AZUL
tarjeta(s, 7.6, 3.2, 5.1, 3.8)
caja(s, 7.95, 3.35, 4.5, 3.6, [
    [("Primas salariales frente a analista de datos", {"negrita": True, "color": AZUL})],
    [("Ingeniero de datos  ", {"negrita": True}), ("+69,5 % [44,6; 98,8]", {})],
    [("Científico de datos  ", {"negrita": True}), ("+52,1 % [30,4; 77,4]", {})],
    [("Ninguna prima por habilidad fue concluyente.", {"negrita": True, "color": ROJO})],
    [("176 ofertas locales con salario; asociación, no causalidad.", {"color": GRIS, "tam": 13})],
], tam=17, espacio=10)

# ── 10. Conclusiones ────────────────────────────────────────────────────────
conclusion = limpiar(discurso[7])
s = nueva(conclusion.split("Muchas gracias")[0].strip())
titulo(s, "Conclusiones")
for i, (n, t) in enumerate([("1", "Con un contexto versionado y la orden de no inventar, el modelo cita cifras verificables."),
                            ("2", "Un verificador independiente del modelo permite auditar lo que escribe; falta ampliar su cobertura."),
                            ("3", "Decir «no hay evidencia suficiente» es parte del producto, no un fracaso.")]):
    y = 3.15 + i * 1.05
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.7), Inches(y), Inches(0.75), Inches(0.75))
    circ.fill.solid()
    circ.fill.fore_color.rgb = AZUL
    circ.line.fill.background()
    circ.text_frame.text = n
    circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    circ.text_frame.paragraphs[0].runs[0].font.size = Pt(24)
    circ.text_frame.paragraphs[0].runs[0].font.bold = True
    caja(s, 1.7, y + 0.05, 10.9, 0.8, [t], tam=21, ancla=MSO_ANCHOR.MIDDLE)
caja(s, 0.7, 6.35, 11.9, 0.9, [[("Alcance: ", {"negrita": True, "color": AZUL}),
     ("demostramos la viabilidad técnica, no el efecto sobre decisiones curriculares. Próximo paso: fuentes con salario "
      "(Servicio Público de Empleo) y validación con expertos curriculares.", {})]], tam=16, color=GRIS)

# ── 11. Cierre ──────────────────────────────────────────────────────────────
s = nueva("Muchas gracias. Con gusto respondo sus preguntas. (Respuestas preparadas en el documento del discurso.)")
caja(s, 0.7, 2.6, 8.6, 1.0, [[("¡Gracias!", {"negrita": True, "color": AZUL})]], tam=44)
caja(s, 0.7, 3.7, 8.6, 3.2, [
    [("Juan Felipe Bernal Peña", {"negrita": True})], "juan.bernal@unicafam.edu.co",
    [("José Isaías Salas-Hernández", {"negrita": True})], "jose.salas@unicafam.edu.co",
    [("Observatorio: ", {"negrita": True, "color": AZUL}), ("jfbernalp.dev", {})],
    [("Código: ", {"negrita": True, "color": AZUL}), ("github.com/jfbernalp/proyecto_investigativo", {})],
], tam=18, espacio=4)
s.shapes.add_picture(str(QR), Inches(9.9), Inches(3.0), Inches(2.8), Inches(2.8)).name = "QR jfbernalp.dev"
caja(s, 9.9, 5.9, 2.8, 0.5, ["Escanee para ver el observatorio"], tam=12, color=GRIS, alinear=PP_ALIGN.CENTER)

# La extracción queda como diapositiva de respaldo, después del cierre
orden = prs.slides._sldIdLst
respaldo = orden[7]
orden.remove(respaldo)
orden.append(respaldo)

prs.save(SALIDA)
print("Presentación:", SALIDA, "·", len(prs.slides), "diapositivas")
