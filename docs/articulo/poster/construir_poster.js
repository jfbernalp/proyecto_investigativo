// Póster del Congreso de Investigación e Innovación FESC 2026 (70 × 100 cm, vertical).
// Cifras: manuscrito_aibi.md (v0.14.0-articulo). Uso:
//   NODE_PATH=<carpeta con pptxgenjs y qrcode>/node_modules node docs/articulo/poster/construir_poster.js
const path = require("path");
const pptxgen = require("pptxgenjs");
const QRCode = require("qrcode");

const RAIZ = path.resolve(__dirname, "../../..");
const SALIDA = path.join(RAIZ, "docs/articulo/salida/Poster_FESC2026_JuanFelipeBernal.pptx");
const FIGURA = path.join(RAIZ, "docs/articulo/figuras/arquitectura.png");

const COLOR = {
  tinta: "1F2A44", texto: "2B2F36", gris: "5B6676", suave: "EEF3F8", blanco: "FFFFFF",
  teal: "0E7C86", ambar: "D9932F", ambarSuave: "FBF1DF", rojo: "B5443A",
};
const FUENTE_TITULO = "Cambria";
const FUENTE = "Calibri";

const W = 27.56, H = 39.37;          // 70 × 100 cm
const M = 1.1;                       // margen
const CW = W - 2 * M;                // ancho útil
const GAP = 0.6;

const pres = new pptxgen();
pres.defineLayout({ name: "POSTER_70x100", width: W, height: H });
pres.layout = "POSTER_70x100";
pres.title = "Observatorio auditable del mercado laboral en datos";
pres.author = "Juan Felipe Bernal Peña; José Isaías Salas-Hernández";
pres.theme = { headFontFace: FUENTE_TITULO, bodyFontFace: FUENTE };

const s = pres.addSlide();
s.background = { color: COLOR.blanco };

const texto = (t, o) => s.addText(t, { isTextBox: true, fontFace: FUENTE, color: COLOR.texto, valign: "top", margin: 0, ...o });
const encabezado = (t, x, y, w, color = COLOR.tinta) =>
  texto(t, { x, y, w, h: 0.75, fontFace: FUENTE_TITULO, fontSize: 38, bold: true, color });
const panel = (x, y, w, h, fill = COLOR.suave) =>
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.25 });
const viñetas = (items, o) => texto(items.map((it, i) => ({
  text: it, options: { bullet: { indent: 28 }, breakLine: i < items.length - 1, paraSpaceAfter: 10 } })), o);

// ── Encabezado ──────────────────────────────────────────────────────────────
s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: W, h: 5.4, fill: { color: COLOR.tinta }, line: { color: COLOR.tinta } });
texto("Observatorio auditable del mercado laboral en datos con inteligencia artificial generativa anclada en evidencia",
  { x: M, y: 0.6, w: CW, h: 2.8, fontFace: FUENTE_TITULO, fontSize: 64, bold: true, color: COLOR.blanco, valign: "middle" });
texto([
  { text: "Juan Felipe Bernal Peña", options: { bold: true } }, { text: "¹  ·  " },
  { text: "José Isaías Salas-Hernández", options: { bold: true } }, { text: "²" },
], { x: M, y: 3.6, w: CW, h: 0.7, fontSize: 34, color: COLOR.blanco });
texto("¹ Programa de Ciencia de Datos · ² Facultad de Ingeniería · Semillero de Investigación Codex · Fundación Universitaria Cafam (UniCafam), Bogotá, Colombia",
  { x: M, y: 4.35, w: CW, h: 0.6, fontSize: 24, color: "C9D3E3" });

// ── Mensaje central ─────────────────────────────────────────────────────────
let y = 5.9;
panel(M, y, CW, 2.0, COLOR.ambarSuave);
texto([
  { text: "Idea central: ", options: { bold: true, color: COLOR.ambar } },
  { text: "el modelo de lenguaje no aporta cifras, solo las copia de un contexto de mercado versionado, y un verificador independiente comprueba que lo haga. Con ese anclaje, las cifras marcadas como sin respaldo pasaron de casi todas a casi ninguna." },
], { x: M + 0.5, y: y + 0.2, w: CW - 1.0, h: 1.6, fontSize: 30, valign: "middle" });

// ── Fila 1: problema, objetivo, datos ───────────────────────────────────────
y = 8.4;
const c3 = (CW - 2 * GAP) / 3;
const x1 = M, x2 = M + c3 + GAP, x3 = M + 2 * (c3 + GAP);

encabezado("Problema", x1, y, c3);
texto([
  { text: "Los modelos de lenguaje que se proponen para diseñar programas académicos producen cifras sin respaldo: en economía, más del 30 % de las citas generadas por GPT-3.5 no existían (Buchanan et al., 2024).", options: { breakLine: true, paraSpaceAfter: 14 } },
  { text: "Una propuesta curricular que afirma que «SQL aparece en el 60 % de las ofertas» solo es útil si esa cifra se puede verificar." },
], { x: x1, y: y + 0.95, w: c3, h: 5.2, fontSize: 27 });

encabezado("Objetivo", x2, y, c3);
texto("Diseñar y evaluar un observatorio auditable del mercado laboral en roles de datos, con IA generativa anclada en evidencia, para la actualización curricular de UniCafam.",
  { x: x2, y: y + 0.95, w: c3, h: 2.3, fontSize: 25 });
viñetas([
  "PI1 · ¿Qué tan exacta es la extracción con reglas?",
  "PI2 · ¿El anclaje reduce las cifras sin respaldo?",
  "PI3 · ¿Qué tan bien las detecta el verificador?",
  "PI4 · ¿Qué informa el observatorio y con qué incertidumbre?",
], { x: x2, y: y + 3.35, w: c3, h: 2.9, fontSize: 22, color: COLOR.gris });

panel(x3, y, c3, 6.2);
encabezado("Datos", x3 + 0.45, y + 0.35, c3 - 0.9);
const cifras = [["472", "avisos únicos de 7 fuentes, sep.–nov. 2026"], ["105", "avisos anotados a mano (37 con doble anotación)"],
  ["36", "propuestas curriculares generadas en condiciones controladas"], ["234", "cifras generadas etiquetadas por personas"]];
cifras.forEach(([n, d], i) => {
  const yy = y + 1.25 + i * 1.2;
  texto(n, { x: x3 + 0.45, y: yy, w: 2.2, h: 1.0, fontFace: FUENTE_TITULO, fontSize: 48, bold: true, color: COLOR.teal, valign: "middle" });
  texto(d, { x: x3 + 2.75, y: yy, w: c3 - 3.2, h: 1.0, fontSize: 21, valign: "middle" });
});

// ── Fila 2: arquitectura y evaluación ───────────────────────────────────────
y = 14.9;
const anchoFig = 16.3, altoFig = anchoFig * 1488 / 2400;
encabezado("Cómo funciona", M, y, anchoFig);
s.addImage({ path: FIGURA, x: M, y: y + 0.95, w: anchoFig, h: altoFig,
  altText: "Arquitectura del observatorio: recolección, limpieza, histórico, análisis, contexto de mercado, LLM, verificador y revisión humana" });
const xe = M + anchoFig + GAP, we = CW - anchoFig - GAP;
panel(xe, y, we, altoFig + 0.95);
encabezado("Evaluación", xe + 0.45, y + 0.35, we - 0.9);
texto("Investigación en ciencia del diseño, en tres rondas:", { x: xe + 0.45, y: y + 1.25, w: we - 0.9, h: 0.9, fontSize: 21, color: COLOR.gris });
const rondas = [["Automática", "E3 poder explicativo de la taxonomía · E5 efecto del anclaje"],
  ["Humana", "E1–E2 extracción y rol · E6 línea base con LLM · E4 verificador"],
  ["Caso real", "E7 tres cortes mensuales en operación"]];
rondas.forEach(([r, d], i) => {
  const yy = y + 2.3 + i * 1.95;
  texto(r, { x: xe + 0.45, y: yy, w: we - 0.9, h: 0.6, fontSize: 26, bold: true, color: COLOR.teal });
  texto(d, { x: xe + 0.45, y: yy + 0.6, w: we - 0.9, h: 1.3, fontSize: 21 });
});
texto("Ética", { x: xe + 0.45, y: y + 8.25, w: we - 0.9, h: 0.6, fontSize: 26, bold: true, color: COLOR.teal });
texto("Se revisó el robots.txt de cada fuente: LinkedIn, que prohíbe el acceso automatizado, se excluyó y se le pidió permiso. Correos y teléfonos enmascarados; solo se publican agregados.",
  { x: xe + 0.45, y: y + 8.85, w: we - 0.9, h: 2.0, fontSize: 19 });

// ── Fila 3: resultados ──────────────────────────────────────────────────────
y = 26.45;
encabezado("Resultados", M, y, CW);
y += 0.95;
const altoR = 6.8;
const ejes = () => ({ catAxisLabelColor: COLOR.gris, valAxisLabelColor: COLOR.gris, catAxisLabelFontFace: FUENTE, valAxisLabelFontFace: FUENTE,
  dataLabelFontFace: FUENTE, titleFontFace: FUENTE, catAxisLabelFontSize: 18, valAxisLabelFontSize: 16, dataLabelFontSize: 18,
  titleFontSize: 22, titleColor: COLOR.tinta, valGridLine: { color: "D5DCE5", size: 1 }, catGridLine: { style: "none" } });

// E5: anclaje
panel(x1, y, c3, altoR);
s.addChart(pres.charts.BAR, [
  { name: "Con contexto", labels: ["Argon", "Flash", "Argon ", "Flash "], values: [0.7, 0.0, null, null] },
  { name: "Sin anclaje", labels: ["Argon", "Flash", "Argon ", "Flash "], values: [null, null, 100, 93.8] },
], { x: x1 + 0.3, y: y + 0.3, w: c3 - 0.6, h: 4.5, barDir: "col", barGrouping: "clustered", barOverlapPct: 100, barGapWidthPct: 60,
  chartColors: [COLOR.teal, COLOR.rojo], showValue: true, dataLabelPosition: "outEnd", dataLabelColor: COLOR.texto,
  dataLabelFormatCode: '0.0" %"', valAxisMaxVal: 110, valAxisMinVal: 0, valAxisLabelFormatCode: '0" %"',
  showLegend: true, legendPos: "b", legendFontSize: 18, legendFontFace: FUENTE, legendColor: COLOR.texto,
  showTitle: true, title: "E5 · Cifras marcadas sin respaldo", ...ejes() });
texto([
  { text: "Con contexto, el verificador marcó entre 0 % y 0,7 % de las cifras; sin anclaje, entre 93,8 % y 100 %. ", options: {} },
  { text: "Solo con reglas de evidencia, el modelo respondió «dato no disponible» en lugar de inventar.", options: { bold: true } },
], { x: x1 + 0.45, y: y + 4.95, w: c3 - 0.9, h: 1.75, fontSize: 20 });

// E4 y E1/E6: verificador y extracción
panel(x2, y, c3, altoR);
const stats = [["0,91", "precisión de las marcas"], ["0,74", "exhaustividad estimada\nIC 0,32–0,98"], ["69 %", "de las cifras de mercado revisadas"]];
texto("E4 · Verificador", { x: x2 + 0.45, y: y + 0.3, w: c3 - 0.9, h: 0.5, fontSize: 22, bold: true, color: COLOR.tinta });
stats.forEach(([n, d], i) => {
  const xx = x2 + 0.45 + i * ((c3 - 0.9) / 3);
  texto(n, { x: xx, y: y + 0.85, w: (c3 - 0.9) / 3, h: 0.9, fontFace: FUENTE_TITULO, fontSize: 44, bold: true, color: COLOR.teal });
  texto(d, { x: xx, y: y + 1.75, w: (c3 - 0.9) / 3 - 0.2, h: 1.0, fontSize: 17, color: COLOR.gris });
});
s.addChart(pres.charts.BAR, [
  { name: "Reglas", labels: ["Habilidades", "Rol", "Nivel", "Años"], values: [0.854, 0.752, 0.714, 0.639] },
  { name: "LLM", labels: ["Habilidades", "Rol", "Nivel", "Años"], values: [0.888, 0.800, 0.819, 0.833] },
], { x: x2 + 0.3, y: y + 2.8, w: c3 - 0.6, h: 3.85, barDir: "col", barGrouping: "clustered", barGapWidthPct: 50,
  chartColors: [COLOR.tinta, COLOR.ambar], showValue: true, dataLabelPosition: "outEnd", dataLabelColor: COLOR.texto,
  dataLabelFormatCode: "0.00", dataLabelFontSize: 14, valAxisMaxVal: 1, valAxisMinVal: 0, valAxisLabelFormatCode: "0.0",
  showLegend: true, legendPos: "b", legendFontSize: 18, legendFontFace: FUENTE, legendColor: COLOR.texto,
  showTitle: true, title: "E1 y E6 · Extracción frente a 105 avisos anotados", ...ejes(), dataLabelFontSize: 14 });

// E7: mercado
panel(x3, y, c3, altoR);
s.addChart(pres.charts.BAR, [
  { name: "Noviembre de 2026", labels: ["SQL", "Python", "ETL", "Estadística", "Power BI"], values: [59.6, 54.9, 40.4, 36.6, 30.0] },
], { x: x3 + 0.3, y: y + 0.3, w: c3 - 0.6, h: 3.9, barDir: "bar", catAxisOrientation: "maxMin", barGapWidthPct: 45,
  chartColors: [COLOR.teal], showValue: true, dataLabelPosition: "outEnd", dataLabelColor: COLOR.texto,
  dataLabelFormatCode: '0.0" %"', valAxisMaxVal: 75, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" },
  showLegend: false, showTitle: true, title: "E7 · Habilidades más pedidas (% de 213 ofertas, nov.)",
  ...ejes(), valGridLine: { style: "none" } });
texto("Primas salariales frente a analista de datos (176 ofertas con salario):", { x: x3 + 0.45, y: y + 4.3, w: c3 - 0.9, h: 0.7, fontSize: 19, bold: true, color: COLOR.tinta });
texto([
  { text: "Ingeniero de datos  +69,5 % [44,6; 98,8]", options: { breakLine: true } },
  { text: "Científico de datos  +52,1 % [30,4; 77,4]", options: { breakLine: true } },
  { text: "Ninguna prima por habilidad fue concluyente.", options: { bold: true } },
], { x: x3 + 0.45, y: y + 5.0, w: c3 - 0.9, h: 1.8, fontSize: 20 });

// ── Fila 4: conclusiones y contacto ─────────────────────────────────────────
y = 34.7;
const wc = CW - 6.4 - GAP;
encabezado("Conclusiones", M, y, wc);
viñetas([
  "El contexto versionado hace que el modelo cite cifras verificables; sin datos, las reglas de evidencia lo llevan a abstenerse.",
  "Un verificador determinista marca con precisión las cifras sin respaldo, pero su exhaustividad aún es incierta y no revisa un tercio de las cifras.",
  "Declarar «no concluyente» es parte del producto. El alcance es técnico: falta evaluar el efecto sobre decisiones curriculares.",
  "Próximo paso: más fuentes con salario (Servicio Público de Empleo y APIs de empleo remoto) y validación con expertos curriculares.",
], { x: M, y: y + 0.9, w: wc, h: 3.4, fontSize: 23 });

const xq = M + wc + GAP;
// QR al sitio público del observatorio
const qr = path.join(RAIZ, "docs/articulo/poster/qr_sitio.png");
(async () => {
  await QRCode.toFile(qr, "https://jfbernalp.dev", { width: 600, margin: 1, color: { dark: "#1F2A44", light: "#FFFFFF" } });
  s.addImage({ path: qr, x: xq, y: y + 0.15, w: 2.6, h: 2.6, altText: "Código QR a jfbernalp.dev" });
  texto([
    { text: "jfbernalp.dev", options: { bold: true, breakLine: true } },
    { text: "Código: github.com/jfbernalp/", options: { breakLine: true } },
    { text: "proyecto_investigativo", options: { breakLine: true } },
    { text: "juan.bernal@unicafam.edu.co" },
  ], { x: xq + 2.85, y: y + 0.2, w: 3.55, h: 2.6, fontSize: 15, color: COLOR.gris });
  texto("Agradecimientos: Eva María Bernal (anotación). Investigación con recursos propios. Versión evaluada v0.14.0-articulo.",
    { x: xq, y: y + 2.95, w: 6.4, h: 1.0, fontSize: 14, color: COLOR.gris });

  await pres.writeFile({ fileName: SALIDA });
  console.log("Póster:", SALIDA);
})();
