# Helm — clase magistral: el mazo, el guion y el generador

Material de trabajo de la clase de Helm que estoy preparando para gente que nunca lo ha usado: el contenido tal como aparece en pantalla, el guion de cada diapositiva y el script que genera el archivo de PowerPoint. Sirve para ensayar, para rearmar el mazo y para reaprovechar el temario en una segunda sesión más avanzada.

## Cómo está armado el mazo

- **35 diapositivas en 16:9**, cinco actos, una idea por pantalla y frases de tres a seis palabras.
- **Siete diapositivas oscuras**: portada, las cinco portadas de acto y el cierre. El resto va en papel crema, que se proyecta mejor que el fondo oscuro en aulas con luz.
- **Casi sin texto**: título corto, chips, bloques de código de una o dos líneas y una frase de cierre. La explicación completa vive en las notas del orador, no en la pantalla.
- **Notas en las 35**: qué decir, qué demostrar y qué advertir. Las tres advertencias que no se pueden saltar son la indentación con `nindent`, el `--atomic` que revierte manifiestos pero no datos, y el `--reuse-values` que produce deriva silenciosa.
- **Sin imágenes**: todo son formas, tipografía y bloques de texto, así que el archivo no depende de assets externos y se puede editar en PowerPoint sin perder nada.

## El contenido, diapositiva por diapositiva

### Apertura

**01 · HELM — Desplegar de verdad en Kubernetes**

En pantalla: HELM · Desplegar de verdad en Kubernetes · Clase magistral, nivel básico · Adrián López Mendoza

> Presentación de bienvenida. Encuadre en 30 segundos: no vamos a aprender la sintaxis completa de Helm, vamos a entender qué problema resuelve y a desplegar algo con él. Aclarar que todo lo que vean hoy lo pueden reproducir en un clúster local.

**02 · CÓMO ESTÁ ARMADA LA SESIÓN — Tres actos**

En pantalla: 01 · El problema · 02 · La herramienta · 03 · Las manos

> Primero el dolor: YAML puro y sus límites. Después Helm como respuesta, no como requisito. Al final todos despliegan. Si el grupo es muy novato, el acto 3 se recorta y se manda como tarea.

---

### Acto 1 — Antes de Helm

**03 · 01 — Antes de Helm**

En pantalla: De dónde venimos: YAML a mano y sus límites

> Cambio de acto. Aviso: en esta parte no se menciona Helm todavía, a propósito.

**04 · 01 · PUNTO DE PARTIDA — Tu app son cuatro objetos**

En pantalla: Deployment · Service · ConfigMap · Ingress · Ninguno se llama «aplicación».

> Enseñar el conjunto mínimo que hace falta para correr algo real. La idea que debe quedar: el humano ve una app, el API ve objetos sueltos. Esa brecha es la que Helm llena después.

**05 · 01 · LO QUE SÍ PROMETE — Kubernetes cuida el estado**

En pantalla: Tú declaras · Él compara · Corrige · Eso es todo lo que promete.

> Una frase de reconciliación. Insistir en que el controlador corrige contra lo declarado, no contra lo que alguien recuerda haber aplicado. Esto explica por qué el clúster puede estar sano y aun así distinto de lo esperado.

**06 · 01 · LOS LÍMITES — kubectl apply no recuerda nada**

En pantalla: Sin inventario · de lo que aplicaste · Sin versión · ni historial · Sin orden · entre objetos · Sin desinstalar · como unidad

> Cuatro carencias concretas. Si alguien pregunta por kubectl diff o por server-side apply: sí existen, pero siguen sin resolver la noción de aplicación ni el historial de versiones de un despliegue completo.

### Acto 2 — El problema, en vivo

**07 · 02 — El problema, en vivo**

En pantalla: Donde el YAML a mano empieza a costar

> Aquí va la demo del dolor. Si el grupo es grande, se hace con la carpeta de ejemplo en pantalla; si es chico, que lo hagan ellos.

**08 · 02 · EL DÍA A DÍA — Tres ambientes, tres carpetas**

En pantalla: dev/ deployment.yaml service.yaml configmap.yaml pre/ deployment.yaml service.yaml configmap.yaml prod/ deployment.yaml service.yaml configmap.yaml · Casi idénticos: el peor tipo de idéntico.

> Mostrar el diff entre dos carpetas: tres líneas distintas y doscientos archivos iguales. Ahí se entiende por qué alguien eventualmente copia mal.

**09 · 02 · DERIVA — prod ≠ pre**

En pantalla: 4 réplicas en producción, 2 en preproducción. · Alguien lo cambió a mano. Nadie lo anotó.

> El caso clásico: un hotfix aplicado a mano en producción que nunca bajó al repositorio. El bug que solo aparece en un ambiente tiene casi siempre esta forma.

**10 · 02 · ACTUALIZACIÓN — Media actualización**

En pantalla: imagen ✓ · config ✗ · ¿Cómo regresas?

> Dos comandos a mano, el segundo falla y queda el clúster a medias. Preguntar al grupo cómo lo revertirían sin Helm: la respuesta honesta es «recordando qué había antes».

### Acto 3 — Helm

**11 · 03 — Helm**

En pantalla: Un paquete, unos parámetros, un historial

> Cambio de acto. Frase de entrada: Kubernetes no se quedó corto, se quedó mínimo a propósito. Helm no lo reemplaza, lo completa.

**12 · 03 · EL MODELO — Chart → values → release**

En pantalla: Chart · el paquete · Values · los parámetros · Release · el objeto vivo · El chart es la clase. El release es el objeto.

> Analogía que hay que repetir tres veces en la sesión: clase e instancia. Un chart instalado dos veces en dos namespaces produce dos releases independientes, con historiales independientes.

**13 · 03 · ANATOMÍA — Un chart por dentro**

En pantalla: demo/ ├── Chart.yaml ├── values.yaml ├── templates/ │ ├── deployment.yaml │ ├── service.yaml │ └── _helpers.tpl └── NOTES.txt

> Recorrer esta carpeta despacio. Regla práctica: si alguien sale sabiendo qué hay en templates/ y para qué sirve values.yaml, la clase cumplió.

**14 · 03 · PUNTO DE PARTIDA — helm create demo**

En pantalla: Chart.yaml · metadatos · values.yaml · defaults · templates/ · los YAML con huecos · NOTES.txt · mensaje al instalar

> Hacerlo en vivo. El esqueleto que genera helm create ya trae Deployment, Service e Ingress; sirve como plantilla de estudio y como base para un servicio propio.

**15 · 03 · VERSIONES — Dos versiones, no una**

En pantalla: version → del chart · appVersion → de la app · Un chart puede cambiar sin que cambie la aplicación.

> Consecuencia práctica: --version selecciona el chart, no la imagen. Es el error más frecuente al pedir una versión por CLI.

**16 · 03 · VALUES — El último gana**

En pantalla: values.yaml # defaults del chart -f prod.yaml # pisa los defaults --set replicas=4 # pisa todo · Y lo que quedó aplicado vive en el historial del release.

> Advertir de --reuse-values: arrastra lo del release anterior y produce deriva silenciosa. Mejor declarar siempre los values completos por archivo.

**17 · 03 · PLANTILLAS — Cuatro cosas y ya**

En pantalla: {{ .Values.replicaCount }} {{ .Release.Name }} {{ include "demo.labels" . }} {{ toYaml .Values.resources | nindent 8 }} · Con esto se lee el 90% de los charts que van a encontrar.

> No enseñar Go template completo: valores, nombre del release, includes y el par toYaml + nindent. Lo demás se aprende cuando aparece.

**18 · 03 · LA TRAMPA — La indentación**

En pantalla: SE ROMPE · resources: {{ toYaml .Values.resources }} · FUNCIONA · resources: {{ toYaml .Values.resources | nindent 8 }} · Aquí se atora todo el mundo la primera vez.

> Demostrarlo con el error incluido: helm template falla con un mensaje de YAML inválido y la causa es visual. Es el mejor minuto de la clase.

**19 · 03 · CICLO DE VIDA — Release = nombre + namespace**

En pantalla: rev 1 · rev 2 · rev 3 · Cada upgrade deja una revisión. · ↩ rollback a la 2

> El historial es el que hace posible el rollback. Decir dónde vive: por defecto, un objeto del propio clúster asociado al release.

**20 · 03 · COMANDOS — Los cinco del día a día**

En pantalla: helm install demo ./demo -n lab helm upgrade demo ./demo -f prod.yaml helm history demo helm rollback demo 2 helm uninstall demo

> Cinco verbos. Si el tiempo aprieta, estos y helm list -A. Todo lo demás es consulta y se aprende sobre la marcha.

**21 · 03 · ANTES DE TOCAR — Mira primero**

En pantalla: helm template · --dry-run · helm diff · Renderizar sin aplicar. Comparar antes de cambiar.

> helm diff es un plugin que casi debería ser estándar: muestra el cambio real contra el clúster. En pipelines, template + diff evita sorpresas en producción.

**22 · 03 · DESPLIEGUE SANO — No cantes victoria**

En pantalla: --wait · --atomic · Espera a que esté listo. Y si falla, revierte solo. · Revierte manifiestos. No revierte datos.

> La advertencia de los datos va aquí, no en el bloque de límites: es el error que produce incidentes reales cuando alguien revierte un despliegue que incluía una migración.

### Acto 4 — Multi-ambiente

**23 · 04 — Multi-ambiente**

En pantalla: Un chart, varios juegos de valores

> Cambio de acto: del ciclo de vida a la configuración por ambiente.

**24 · 04 · UN CHART — N values**

En pantalla: demo/values.yaml demo/values-dev.yaml demo/values-prod.yaml · helm upgrade demo ./demo -f values-prod.yaml · El mismo release, otro juego de parámetros.

> El valor está en que la estructura del chart no cambia entre ambientes. Si alguien necesita un chart distinto por ambiente, el diseño está mal.

**25 · 04 · CRITERIO — Qué sí, qué no**

En pantalla: SÍ PARAMETRIZAR · · imagen · · réplicas · · límites · · host · NO PARAMETRIZAR · · estructura · · nombres de recursos · · lógica de negocio · · condiciones raras

> Regla que da el criterio: se parametriza lo que cambia entre entornos, no lo que cambia entre versiones. Si un parámetro solo tiene un valor posible en todos los entornos, no debería ser parámetro.

**26 · 04 · ERRORES — Tres que duelen**

En pantalla: 1 · Secretos en values.yaml · 2 · Lógica de negocio en plantillas · 3 · --reuse-values por comodidad

> Los tres se explican con consecuencia, no con regla. Secretos: quedan en el historial del release. Lógica: nadie más puede leer el chart. reuse-values: la deriva silenciosa.

### Acto 5 — El ecosistema

**27 · 05 — El ecosistema**

En pantalla: Por qué todo el mundo publica charts

> Último acto: Helm como formato de distribución, no solo como herramienta de despliegue.

**28 · 05 · DISTRIBUCIÓN — Lo instalas con charts ajenos**

En pantalla: Prometheus · Grafana · ingress-nginx · cert-manager · Ahí ganó Helm: es el formato de entrega.

> Punto de ecosistema: casi todo lo que se instala de terceros en Kubernetes llega como chart versionado, hoy también por registros OCI. Helm es a Kubernetes lo que un gestor de paquetes a un sistema operativo.

**29 · 05 · COMPOSICIÓN — Dependencias**

En pantalla: dependencies: - name: postgresql version: 15.x condition: postgresql.enabled · Un chart puede traer otros charts, y encenderlos por parámetro.

> El patrón enabled/condition permite el mismo chart para desarrollo (con base de datos incluida) y producción (con base de datos externa). Es el patrón de los charts de Bitnami y de casi todos los vendors.

**30 · 05 · HOOKS — Alrededor del despliegue**

En pantalla: pre-install · install · post-install · El caso real: la migración de base de datos.

> Los hooks permiten detener el despliegue si el job falla: con --atomic, eso significa revertir sin tocar producción. Advertir que un hook mal diseñado puede dejar el release bloqueado.

**31 · 05 · LÍMITES — Helm no hace todo**

En pantalla: No reconcilia · No guarda secretos · Rollback ≠ datos · No toca campos inmutables · Saber dónde termina es parte de saber usarlo.

> Cada límite con su alternativa: deriva → Argo CD o Flux; secretos → gestor externo o cifrado en el repo; datos → respaldo y migraciones reversibles; inmutables → recrear el recurso.

**32 · 05 · EL MAPA — Cada pieza, su trabajo**

En pantalla: Helm · despliega · Kustomize · parchea · Operator · opera · Y Argo CD o Flux vigilan la deriva.

> Cierre conceptual: no son competidores. Helm empaqueta y despliega; Kustomize resuelve variación sin plantillas; un operator aplica conocimiento operativo de día dos; Argo CD o Flux mantienen el clúster igual al repositorio.

**33 · CIERRE — Qué llevarse**

En pantalla: 1 · Un chart es un paquete con parámetros. · 2 · Un release es un objeto con historia. · 3 · Helm despliega; no reconcilia. · 4 · El rollback no revive datos.

> Cerrar con estas cuatro frases. Si alguien se queda con una, que sea la segunda: el release con historia es lo que cambia la forma de trabajar.

**34 · LABORATORIO — Cinco ejercicios**

En pantalla: 1. helm create y desplegar el esqueleto · 2. Dos releases, dos namespaces · 3. Upgrade fallido y rollback · 4. ConfigMap con toYaml y nindent · 5. template + diff antes de aplicar

> El tercero es el importante: provocar el fallo a propósito y revertirlo con el historial. Sin ese ejercicio, el rollback se queda en teoría.

**35 · ¿Preguntas?**

En pantalla: Diapositiva de cierre con firma y contacto.

> Dejar la diapositiva mientras responde preguntas. Recordar que el repo del sitio y el blog tienen los apuntes.
## El generador: cómo se armó y cómo se rehace

El mazo no está hecho a mano en PowerPoint: hay un script de Python que lo construye completo. La razón es simple —cuando cambias el temario, tocar treinta diapositivas a mano es media hora de trabajo y una inconsistencia segura. Con el script, el mismo cambio son dos líneas y un comando.

### Piezas

- **`python-pptx` 1.0.2** genera el `.pptx` desde cero, sin plantilla externa. Todas las diapositivas usan el layout en blanco y se dibujan con formas.
- **LibreOffice en modo headless** convierte a PDF para revisar el resultado y para tener una versión que se abre en cualquier equipo.
- **`pdftoppm`** saca las páginas a imagen, que es como verifico que nada se salga de su caja.

### Lienzo y rejilla

- Diapositiva de 13.333 × 7.5 pulgadas, es decir 16:9 real.
- Margen izquierdo fijo de 0.9 pulgadas para todo; el contenido nunca pasa de 12.4, así que ningún título se pega al borde.
- Cada diapositiva de contenido repite la misma estructura: antetítulo en mayúsculas a 13 pt, título a 38 pt, una barra amarilla de 1.1 × 0.055 pulgadas debajo. Es lo que hace que el mazo se sienta uno solo aunque cada slide tenga contenido distinto.

### Paleta

Los colores están tomados de Gruvbox, pero en su versión clara y con los acentos oscurecidos para que pasen contraste sobre papel crema:

- Fondo `#fbf1c7`, tarjetas `#f2e5bc`, bloques de código `#ebdbb2`.
- Tinta `#282828`, secundario `#7c6f64`.
- Acentos: amarillo quemado `#b57614`, verde `#427b58`, naranja `#af3a03`, azul `#076678`, rojo `#9d0006`.

El naranja y el rojo están reservados para lo que duele —los errores y las advertencias—, así que en la clase se leen como señal y no como decoración.

### Tipografías

Arial para texto y Consolas para lo técnico, a propósito: existen en Windows, y en Linux se sustituyen por equivalentes con las mismas métricas. El mazo no cambia de forma según el equipo donde se abra.

### Las cinco funciones que hacen todo el trabajo

- `slide(bgc)`: fondo a pantalla completa y devuelve la diapositiva.
- `head(kicker, title)`: antetítulo, título y barra. Un solo lugar para la jerarquía.
- `chip(x, y, w, h, label, accent)`: la caja redondeada que se usa para todo lo que no es párrafo —etapas, banderas, comandos sueltos.
- `code(...)`: bloque de código con tipografía monoespaciada y sin ajuste de línea, para que los comandos no se rompan feo.
- `note(text)`: escribe las notas del orador. Es la que permite que la diapositiva esté casi vacía sin que la clase pierda contenido.

### Rehacer el mazo

1. Editar `build_deck.py` (contenido, orden o colores).
2. `python3 build_deck.py` → escribe `Helm-Clase-Magistral.pptx`.
3. `soffice --headless --convert-to pdf Helm-Clase-Magistral.pptx` para el PDF.
4. Opcional, para revisar: `pdftoppm -r 55 -png Helm-Clase-Magistral.pdf pg`.

El script completo va abajo, plegado. Son unas 330 líneas con contenido y estilo mezclados a propósito: en un mazo de una sola sesión, separar tema y contenido cuesta más de lo que ahorra.

## Archivos

- `Helm-Clase-Magistral.pptx` — el mazo editable, 35 diapositivas con notas.
- `Helm-Clase-Magistral.pdf` — la misma cosa para proyectar sin depender de fuentes ni versiones.
- `build_deck.py` — el generador.

Los tres viven en el bastión, en `presentaciones/helm-clase/`. El artículo público que acompaña la clase está en `/blog/que-hace-helm-si-ya-existe-kubernetes/`, y el apunte de comandos en `/lectura/helm-intro-y-comandos-esenciales/`.
