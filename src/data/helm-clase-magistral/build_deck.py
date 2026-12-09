from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

INK = RGBColor(0x28, 0x28, 0x28)
MUTED = RGBColor(0x7c, 0x6f, 0x64)
BG = RGBColor(0xfb, 0xf1, 0xc7)
CARD = RGBColor(0xf2, 0xe5, 0xbc)
CODEBG = RGBColor(0xeb, 0xdb, 0xb2)
CREAM = RGBColor(0xfb, 0xf1, 0xc7)
YEL = RGBColor(0xb5, 0x76, 0x14)
AQUA = RGBColor(0x42, 0x7b, 0x58)
ORG = RGBColor(0xaf, 0x3a, 0x03)
BLU = RGBColor(0x07, 0x66, 0x78)
RED = RGBColor(0x9d, 0x00, 0x06)

SANS = "Arial"
MONO = "Consolas"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def slide(bgc=BG):
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid()
    r.fill.fore_color.rgb = bgc
    r.line.fill.background()
    r.shadow.inherit = False
    return s


def tb(s, x, y, w, h, text, size=22, color=INK, bold=False, font=SANS,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.05):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = font
    return box


def head(s, kicker, title):
    tb(s, 0.9, 0.72, 11.5, 0.4, kicker.upper(), 13, MUTED, True)
    tb(s, 0.9, 1.12, 11.6, 1.1, title, 38, INK, True)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(1.02), Inches(1.1), Inches(0.055))
    bar.fill.solid()
    bar.fill.fore_color.rgb = YEL
    bar.line.fill.background()
    bar.shadow.inherit = False


def chip(s, x, y, w, h, label, accent=AQUA, size=20, fill=CARD, color=INK, bold=False):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.12
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = accent
    sh.line.width = Pt(1.5)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)
    tf.margin_top = 0
    tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.font.name = SANS
    r.font.bold = bold
    return sh


def code(s, x, y, w, h, text, size=16):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.05
    sh.fill.solid()
    sh.fill.fore_color.rgb = CODEBG
    sh.line.fill.background()
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.22)
    tf.margin_bottom = Inches(0.18)
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.15
        r = p.add_run()
        r.text = line if line else " "
        r.font.size = Pt(size)
        r.font.name = MONO
        r.font.color.rgb = INK


def note(s, text):
    s.notes_slide.notes_text_frame.text = text


def section(num, title, sub=""):
    s = slide(INK)
    tb(s, 0.9, 1.72, 3.2, 1.62, num, 82, YEL, True)
    tb(s, 0.9, 3.4, 11.0, 1.0, title, 42, CREAM, True)
    if sub:
        tb(s, 0.95, 4.4, 10.5, 0.6, sub, 20, MUTED)
    return s


# ---------- 1 portada ----------
s = slide(INK)
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(1.55), Inches(1.7), Inches(0.07))
bar.fill.solid()
bar.fill.fore_color.rgb = YEL
bar.line.fill.background()
bar.shadow.inherit = False
tb(s, 0.9, 1.75, 10.5, 1.9, "HELM", 112, CREAM, True)
tb(s, 0.95, 3.75, 10.5, 0.9, "Desplegar de verdad en Kubernetes", 32, YEL, True)
tb(s, 0.95, 4.75, 10.5, 0.5, "Clase magistral · nivel básico", 20, MUTED)
tb(s, 0.95, 6.35, 10.5, 0.5, "Adrián López Mendoza", 18, CREAM)
note(s, "Presentación de bienvenida. Encuadre en 30 segundos: no vamos a aprender la sintaxis completa de Helm, vamos a entender qué problema resuelve y a desplegar algo con él. Aclarar que todo lo que vean hoy lo pueden reproducir en un clúster local.")

# ---------- 2 tres actos ----------
s = slide()
head(s, "cómo está armada la sesión", "Tres actos")
for i, (num, label, color) in enumerate([("01", "El problema", ORG), ("02", "La herramienta", AQUA), ("03", "Las manos", BLU)]):
    x = 0.9 + i * 3.95
    chip(s, x, 3.0, 3.5, 0.55, num, color, 16, CARD, color, True)
    tb(s, x, 3.75, 3.5, 0.7, label, 26, INK, True)
note(s, "Primero el dolor: YAML puro y sus límites. Después Helm como respuesta, no como requisito. Al final todos despliegan. Si el grupo es muy novato, el acto 3 se recorta y se manda como tarea.")

# ---------- 3 sección 01 ----------
s = section("01", "Antes de Helm", "De dónde venimos: YAML a mano y sus límites")
note(s, "Cambio de acto. Aviso: en esta parte no se menciona Helm todavía, a propósito.")

# ---------- 4 app = cuatro objetos ----------
s = slide()
head(s, "01 · punto de partida", "Tu app son cuatro objetos")
for i, name in enumerate(["Deployment", "Service", "ConfigMap", "Ingress"]):
    chip(s, 0.9 + i * 2.95, 2.95, 2.65, 1.15, name, AQUA, 19)
tb(s, 0.9, 4.65, 11.5, 0.7, "Ninguno se llama «aplicación».", 26, MUTED, True)
note(s, "Enseñar el conjunto mínimo que hace falta para correr algo real. La idea que debe quedar: el humano ve una app, el API ve objetos sueltos. Esa brecha es la que Helm llena después.")

# ---------- 5 estado deseado ----------
s = slide()
head(s, "01 · lo que sí promete", "Kubernetes cuida el estado")
for i, (label, accent) in enumerate([("Tú declaras", BLU), ("Él compara", AQUA), ("Corrige", ORG)]):
    chip(s, 0.9 + i * 3.6, 3.0, 2.9, 1.2, label, accent, 21)
    if i < 2:
        tb(s, 3.85 + i * 3.6, 3.2, 0.6, 0.8, "→", 40, MUTED, True)
tb(s, 0.9, 4.75, 11.5, 0.7, "Eso es todo lo que promete.", 24, MUTED, True)
note(s, "Una frase de reconciliación. Insistir en que el controlador corrige contra lo declarado, no contra lo que alguien recuerda haber aplicado. Esto explica por qué el clúster puede estar sano y aun así distinto de lo esperado.")

# ---------- 6 límites del apply ----------
s = slide()
head(s, "01 · los límites", "kubectl apply no recuerda nada")
items = [["Sin inventario", "de lo que aplicaste"], ["Sin versión", "ni historial"], ["Sin orden", "entre objetos"], ["Sin desinstalar", "como unidad"]]
for i, (a, b) in enumerate(items):
    x = 0.9 + (i % 2) * 5.85
    y = 2.85 + (i // 2) * 1.75
    chip(s, x, y, 5.4, 1.35, "", MUTED, 18)
    tb(s, x + 0.3, y + 0.25, 4.9, 0.5, a, 22, INK, True)
    tb(s, x + 0.3, y + 0.75, 4.9, 0.4, b, 17, MUTED)
note(s, "Cuatro carencias concretas. Si alguien pregunta por kubectl diff o por server-side apply: sí existen, pero siguen sin resolver la noción de aplicación ni el historial de versiones de un despliegue completo.")

# ---------- 7 sección 02 ----------
s = section("02", "El problema, en vivo", "Donde el YAML a mano empieza a costar")
note(s, "Aquí va la demo del dolor. Si el grupo es grande, se hace con la carpeta de ejemplo en pantalla; si es chico, que lo hagan ellos.")

# ---------- 8 tres carpetas ----------
s = slide()
head(s, "02 · el día a día", "Tres ambientes, tres carpetas")
code(s, 0.9, 2.7, 11.5, 2.5, "dev/    deployment.yaml   service.yaml   configmap.yaml\npre/    deployment.yaml   service.yaml   configmap.yaml\nprod/   deployment.yaml   service.yaml   configmap.yaml", 17)
tb(s, 0.9, 5.55, 11.5, 0.7, "Casi idénticos: el peor tipo de idéntico.", 24, ORG, True)
note(s, "Mostrar el diff entre dos carpetas: tres líneas distintas y doscientos archivos iguales. Ahí se entiende por qué alguien eventualmente copia mal.")

# ---------- 9 drift ----------
s = slide()
head(s, "02 · deriva", "prod ≠ pre")
tb(s, 0.9, 2.6, 11.5, 1.5, "4 réplicas en producción, 2 en preproducción.", 34, INK, True)
tb(s, 0.9, 4.15, 11.5, 0.8, "Alguien lo cambió a mano. Nadie lo anotó.", 24, MUTED)
note(s, "El caso clásico: un hotfix aplicado a mano en producción que nunca bajó al repositorio. El bug que solo aparece en un ambiente tiene casi siempre esta forma.")

# ---------- 10 media actualización ----------
s = slide()
head(s, "02 · actualización", "Media actualización")
chip(s, 0.9, 2.9, 3.6, 1.3, "imagen   ✓", AQUA, 24)
chip(s, 5.0, 2.9, 3.6, 1.3, "config   ✗", RED, 24)
tb(s, 0.9, 4.7, 11.5, 0.9, "¿Cómo regresas?", 40, INK, True)
note(s, "Dos comandos a mano, el segundo falla y queda el clúster a medias. Preguntar al grupo cómo lo revertirían sin Helm: la respuesta honesta es «recordando qué había antes».")


# ---------- 11 sección 03 ----------
s = section("03", "Helm", "Un paquete, unos parámetros, un historial")
note(s, "Cambio de acto. Frase de entrada: Kubernetes no se quedó corto, se quedó mínimo a propósito. Helm no lo reemplaza, lo completa.")

# ---------- 12 modelo ----------
s = slide()
head(s, "03 · el modelo", "Chart → values → release")
data = [("Chart", "el paquete", ORG), ("Values", "los parámetros", AQUA), ("Release", "el objeto vivo", BLU)]
for i, (a, b, c) in enumerate(data):
    x = 0.9 + i * 3.7
    chip(s, x, 2.65, 3.0, 1.25, a, c, 26, CARD, INK, True)
    tb(s, x, 3.95, 3.0, 0.45, b, 17, MUTED)
    if i < 2:
        tb(s, x + 3.05, 2.95, 0.6, 0.6, "→", 34, MUTED, True)
tb(s, 0.9, 5.15, 11.5, 0.7, "El chart es la clase. El release es el objeto.", 22, MUTED)
note(s, "Analogía que hay que repetir tres veces en la sesión: clase e instancia. Un chart instalado dos veces en dos namespaces produce dos releases independientes, con historiales independientes.")

# ---------- 13 anatomía ----------
s = slide()
head(s, "03 · anatomía", "Un chart por dentro")
code(s, 0.9, 2.6, 8.4, 3.9, "demo/\n├── Chart.yaml\n├── values.yaml\n├── templates/\n│   ├── deployment.yaml\n│   ├── service.yaml\n│   └── _helpers.tpl\n└── NOTES.txt", 17)
note(s, "Recorrer esta carpeta despacio. Regla práctica: si alguien sale sabiendo qué hay en templates/ y para qué sirve values.yaml, la clase cumplió.")

# ---------- 14 helm create ----------
s = slide()
head(s, "03 · punto de partida", "helm create demo")
for i, (a, b) in enumerate([("Chart.yaml", "metadatos"), ("values.yaml", "defaults"), ("templates/", "los YAML con huecos"), ("NOTES.txt", "mensaje al instalar")]):
    x = 0.9 + (i % 2) * 5.85
    y = 2.8 + (i // 2) * 1.6
    chip(s, x, y, 5.4, 1.25, "")
    tb(s, x + 0.3, y + 0.22, 4.9, 0.45, a, 20, INK, True, MONO)
    tb(s, x + 0.3, y + 0.72, 4.9, 0.4, b, 16, MUTED)
note(s, "Hacerlo en vivo. El esqueleto que genera helm create ya trae Deployment, Service e Ingress; sirve como plantilla de estudio y como base para un servicio propio.")

# ---------- 15 dos versiones ----------
s = slide()
head(s, "03 · versiones", "Dos versiones, no una")
chip(s, 0.9, 2.8, 5.4, 1.35, "version  →  del chart", ORG, 22)
chip(s, 6.6, 2.8, 5.4, 1.35, "appVersion  →  de la app", AQUA, 22)
tb(s, 0.9, 4.55, 11.5, 0.8, "Un chart puede cambiar sin que cambie la aplicación.", 21, MUTED)
note(s, "Consecuencia práctica: --version selecciona el chart, no la imagen. Es el error más frecuente al pedir una versión por CLI.")

# ---------- 16 values precedencia ----------
s = slide()
head(s, "03 · values", "El último gana")
code(s, 0.9, 2.6, 11.5, 2.3, "values.yaml        # defaults del chart\n-f prod.yaml       # pisa los defaults\n--set replicas=4   # pisa todo", 17)
tb(s, 0.9, 5.2, 11.5, 0.8, "Y lo que quedó aplicado vive en el historial del release.", 21, MUTED)
note(s, "Advertir de --reuse-values: arrastra lo del release anterior y produce deriva silenciosa. Mejor declarar siempre los values completos por archivo.")

# ---------- 17 plantillas ----------
s = slide()
head(s, "03 · plantillas", "Cuatro cosas y ya")
code(s, 0.9, 2.6, 11.5, 2.6, "{{ .Values.replicaCount }}\n{{ .Release.Name }}\n{{ include \"demo.labels\" . }}\n{{ toYaml .Values.resources | nindent 8 }}", 18)
tb(s, 0.9, 5.45, 11.5, 0.7, "Con esto se lee el 90% de los charts que van a encontrar.", 20, MUTED)
note(s, "No enseñar Go template completo: valores, nombre del release, includes y el par toYaml + nindent. Lo demás se aprende cuando aparece.")

# ---------- 18 indentación ----------
s = slide()
head(s, "03 · la trampa", "La indentación")
tb(s, 0.9, 2.45, 5.4, 0.4, "SE ROMPE", 14, RED, True)
code(s, 0.9, 2.85, 5.4, 2.2, "resources:\n{{ toYaml .Values.resources }}", 15)
tb(s, 6.6, 2.45, 5.4, 0.4, "FUNCIONA", 14, AQUA, True)
code(s, 6.6, 2.85, 5.4, 2.2, "resources:\n{{ toYaml .Values.resources | nindent 8 }}", 15)
tb(s, 0.9, 5.5, 11.5, 0.7, "Aquí se atora todo el mundo la primera vez.", 21, MUTED)
note(s, "Demostrarlo con el error incluido: helm template falla con un mensaje de YAML inválido y la causa es visual. Es el mejor minuto de la clase.")

# ---------- 19 release / revisiones ----------
s = slide()
head(s, "03 · ciclo de vida", "Release = nombre + namespace")
for i, r in enumerate(["rev 1", "rev 2", "rev 3"]):
    chip(s, 0.9 + i * 3.6, 2.75, 2.9, 1.1, r, AQUA if i < 2 else ORG, 22)
    if i < 2:
        tb(s, 3.85 + i * 3.6, 2.95, 0.6, 0.6, "→", 34, MUTED, True)
tb(s, 0.9, 4.35, 11.5, 0.6, "Cada upgrade deja una revisión.", 22, MUTED)
tb(s, 0.9, 5.15, 11.5, 0.9, "↩  rollback a la 2", 30, ORG, True)
note(s, "El historial es el que hace posible el rollback. Decir dónde vive: por defecto, un objeto del propio clúster asociado al release.")

# ---------- 20 comandos ----------
s = slide()
head(s, "03 · comandos", "Los cinco del día a día")
code(s, 0.9, 2.55, 11.5, 3.3, "helm install demo ./demo -n lab\nhelm upgrade demo ./demo -f prod.yaml\nhelm history demo\nhelm rollback demo 2\nhelm uninstall demo", 18)
note(s, "Cinco verbos. Si el tiempo aprieta, estos y helm list -A. Todo lo demás es consulta y se aprende sobre la marcha.")

# ---------- 21 mirar antes ----------
s = slide()
head(s, "03 · antes de tocar", "Mira primero")
for i, (t, c) in enumerate([("helm template", AQUA), ("--dry-run", BLU), ("helm diff", ORG)]):
    chip(s, 0.9 + i * 3.9, 2.9, 3.4, 1.2, t, c, 20)
tb(s, 0.9, 4.65, 11.5, 0.8, "Renderizar sin aplicar. Comparar antes de cambiar.", 22, MUTED)
note(s, "helm diff es un plugin que casi debería ser estándar: muestra el cambio real contra el clúster. En pipelines, template + diff evita sorpresas en producción.")

# ---------- 22 wait y atomic ----------
s = slide()
head(s, "03 · despliegue sano", "No cantes victoria")
chip(s, 0.9, 2.85, 4.4, 1.25, "--wait", AQUA, 26)
chip(s, 5.8, 2.85, 4.4, 1.25, "--atomic", ORG, 26)
tb(s, 0.9, 4.55, 11.5, 0.6, "Espera a que esté listo. Y si falla, revierte solo.", 22, MUTED)
tb(s, 0.9, 5.35, 11.5, 0.7, "Revierte manifiestos. No revierte datos.", 22, RED, True)
note(s, "La advertencia de los datos va aquí, no en el bloque de límites: es el error que produce incidentes reales cuando alguien revierte un despliegue que incluía una migración.")


# ---------- 23 sección 04 ----------
s = section("04", "Multi-ambiente", "Un chart, varios juegos de valores")
note(s, "Cambio de acto: del ciclo de vida a la configuración por ambiente.")

# ---------- 24 un chart N values ----------
s = slide()
head(s, "04 · un chart", "N values")
code(s, 0.9, 2.55, 11.5, 2.0, "demo/values.yaml\ndemo/values-dev.yaml\ndemo/values-prod.yaml", 18)
tb(s, 0.9, 4.95, 11.5, 0.5, "helm upgrade demo ./demo -f values-prod.yaml", 18, INK, False, MONO)
tb(s, 0.9, 5.65, 11.5, 0.5, "El mismo release, otro juego de parámetros.", 20, MUTED)
note(s, "El valor está en que la estructura del chart no cambia entre ambientes. Si alguien necesita un chart distinto por ambiente, el diseño está mal.")

# ---------- 25 sí / no ----------
s = slide()
head(s, "04 · criterio", "Qué sí, qué no")
tb(s, 0.9, 2.55, 5.4, 0.4, "SÍ PARAMETRIZAR", 14, AQUA, True)
for i, t in enumerate(["imagen", "réplicas", "límites", "host"]):
    tb(s, 0.9, 3.05 + i * 0.62, 5.4, 0.5, "· " + t, 21, INK)
tb(s, 6.6, 2.55, 5.4, 0.4, "NO PARAMETRIZAR", 14, RED, True)
for i, t in enumerate(["estructura", "nombres de recursos", "lógica de negocio", "condiciones raras"]):
    tb(s, 6.6, 3.05 + i * 0.62, 5.4, 0.5, "· " + t, 21, INK)
note(s, "Regla que da el criterio: se parametriza lo que cambia entre entornos, no lo que cambia entre versiones. Si un parámetro solo tiene un valor posible en todos los entornos, no debería ser parámetro.")

# ---------- 26 tres errores ----------
s = slide()
head(s, "04 · errores", "Tres que duelen")
for i, (t, c) in enumerate([("Secretos en values.yaml", RED), ("Lógica de negocio en plantillas", ORG), ("--reuse-values por comodidad", YEL)]):
    tb(s, 0.9, 2.7 + i * 1.15, 0.7, 0.6, str(i + 1), 26, c, True)
    tb(s, 1.7, 2.62 + i * 1.15, 10.5, 0.7, t, 26, INK, True)
note(s, "Los tres se explican con consecuencia, no con regla. Secretos: quedan en el historial del release. Lógica: nadie más puede leer el chart. reuse-values: la deriva silenciosa.")

# ---------- 27 sección 05 ----------
s = section("05", "El ecosistema", "Por qué todo el mundo publica charts")
note(s, "Último acto: Helm como formato de distribución, no solo como herramienta de despliegue.")

# ---------- 28 charts ajenos ----------
s = slide()
head(s, "05 · distribución", "Lo instalas con charts ajenos")
for i, n in enumerate(["Prometheus", "Grafana", "ingress-nginx", "cert-manager"]):
    chip(s, 0.9 + (i % 2) * 5.85, 2.75 + (i // 2) * 1.55, 5.4, 1.2, n, AQUA, 20)
tb(s, 0.9, 5.85, 11.5, 0.6, "Ahí ganó Helm: es el formato de entrega.", 21, MUTED)
note(s, "Punto de ecosistema: casi todo lo que se instala de terceros en Kubernetes llega como chart versionado, hoy también por registros OCI. Helm es a Kubernetes lo que un gestor de paquetes a un sistema operativo.")

# ---------- 29 dependencias ----------
s = slide()
head(s, "05 · composición", "Dependencias")
code(s, 0.9, 2.55, 10.0, 2.3, "dependencies:\n  - name: postgresql\n    version: 15.x\n    condition: postgresql.enabled", 17)
tb(s, 0.9, 5.2, 11.5, 0.7, "Un chart puede traer otros charts, y encenderlos por parámetro.", 20, MUTED)
note(s, "El patrón enabled/condition permite el mismo chart para desarrollo (con base de datos incluida) y producción (con base de datos externa). Es el patrón de los charts de Bitnami y de casi todos los vendors.")

# ---------- 30 hooks ----------
s = slide()
head(s, "05 · hooks", "Alrededor del despliegue")
for i, (t, c) in enumerate([("pre-install", ORG), ("install", INK), ("post-install", AQUA)]):
    chip(s, 0.9 + i * 3.9, 2.85, 3.4, 1.2, t, c, 20)
tb(s, 0.9, 4.6, 11.5, 0.7, "El caso real: la migración de base de datos.", 22, MUTED)
note(s, "Los hooks permiten detener el despliegue si el job falla: con --atomic, eso significa revertir sin tocar producción. Advertir que un hook mal diseñado puede dejar el release bloqueado.")

# ---------- 31 lo que no hace ----------
s = slide()
head(s, "05 · límites", "Helm no hace todo")
for i, t in enumerate(["No reconcilia", "No guarda secretos", "Rollback ≠ datos", "No toca campos inmutables"]):
    chip(s, 0.9 + (i % 2) * 5.85, 2.8 + (i // 2) * 1.55, 5.4, 1.2, t, ORG, 20)
tb(s, 0.9, 5.9, 11.5, 0.5, "Saber dónde termina es parte de saber usarlo.", 20, MUTED)
note(s, "Cada límite con su alternativa: deriva → Argo CD o Flux; secretos → gestor externo o cifrado en el repo; datos → respaldo y migraciones reversibles; inmutables → recrear el recurso.")

# ---------- 32 cada pieza ----------
s = slide()
head(s, "05 · el mapa", "Cada pieza, su trabajo")
for i, (t, c, sub) in enumerate([("Helm", ORG, "despliega"), ("Kustomize", AQUA, "parchea"), ("Operator", BLU, "opera")]):
    x = 0.9 + i * 3.95
    tb(s, x, 2.8, 3.5, 0.8, t, 30, INK, True)
    tb(s, x, 3.5, 3.5, 0.5, sub, 22, c, True)
tb(s, 0.9, 4.9, 11.5, 0.7, "Y Argo CD o Flux vigilan la deriva.", 22, MUTED)
note(s, "Cierre conceptual: no son competidores. Helm empaqueta y despliega; Kustomize resuelve variación sin plantillas; un operator aplica conocimiento operativo de día dos; Argo CD o Flux mantienen el clúster igual al repositorio.")

# ---------- 33 qué llevarse ----------
s = slide()
head(s, "cierre", "Qué llevarse")
lines = ["Un chart es un paquete con parámetros.", "Un release es un objeto con historia.", "Helm despliega; no reconcilia.", "El rollback no revive datos."]
for i, t in enumerate(lines):
    tb(s, 0.9, 2.75 + i * 0.95, 11.5, 0.7, str(i + 1), 22, YEL, True)
    tb(s, 1.7, 2.68 + i * 0.95, 10.8, 0.7, t, 26, INK, True)
note(s, "Cerrar con estas cuatro frases. Si alguien se queda con una, que sea la segunda: el release con historia es lo que cambia la forma de trabajar.")

# ---------- 34 laboratorio ----------
s = slide()
head(s, "laboratorio", "Cinco ejercicios")
for i, t in enumerate(["helm create y desplegar el esqueleto", "Dos releases, dos namespaces", "Upgrade fallido y rollback", "ConfigMap con toYaml y nindent", "template + diff antes de aplicar"]):
    tb(s, 0.9, 2.5 + i * 0.78, 11.5, 0.6, str(i + 1) + ".  " + t, 21, INK, True if i == 2 else False)
note(s, "El tercero es el importante: provocar el fallo a propósito y revertirlo con el historial. Sin ese ejercicio, el rollback se queda en teoría.")

# ---------- 35 cierre oscuro ----------
s = slide(INK)
tb(s, 0.9, 2.3, 11.5, 1.2, "¿Preguntas?", 60, CREAM, True)
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(2.15), Inches(1.7), Inches(0.07))
bar.fill.solid()
bar.fill.fore_color.rgb = YEL
bar.line.fill.background()
bar.shadow.inherit = False
tb(s, 0.95, 4.35, 11.0, 0.5, "Adrián López Mendoza", 22, YEL, True)
tb(s, 0.95, 5.05, 11.0, 0.5, "adriantele-portafolio.pages.dev   ·   github.com/alopezm0500", 17, MUTED)
note(s, "Dejar la diapositiva mientras responde preguntas. Recordar que el repo del sitio y el blog tienen los apuntes.")

import os
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Helm-Clase-Magistral.pptx")
prs.save(out)
print(out, len(prs.slides.__iter__.__self__._sldIdLst))
