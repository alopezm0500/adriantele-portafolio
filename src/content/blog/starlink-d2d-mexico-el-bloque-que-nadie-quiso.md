---
title: "Starlink probará celular-satélite en México con el bloque de espectro que en 2021 nadie quiso comprar"
pubDate: "2026-12-25"
description: "La CRT autorizó a Starlink dos años de pruebas de conectividad directa a teléfonos en 15 estados, con 5+5 MHz en la banda PCS: exactamente el Bloque D1 que la licitación IFT-10 dejó desierto en 2021. El experimento es pequeño a propósito y mide tres cosas que no se pueden comprar con dinero."
categories: [sociedad-y-telecom]
heroImage: "../../assets/blog/starlink-d2d-mexico-el-bloque-que-nadie-quiso.jpg"
---

El título de autorización tiene fecha del Pleno del 30 de octubre de 2026 y notificación formal el 6 de noviembre. Permite a Starlink Satellite Systems México transmitir hacia teléfonos celulares convencionales —sin modificaciones físicas ni de software— desde satélites no geoestacionarios, durante dos años prorrogables que en la práctica llegan hasta noviembre de 2028.

Hay un detalle que se lee mejor si uno lo busca: las frecuencias que la Comisión Reguladora de Telecomunicaciones le asignó para el experimento son dos tramos de 5 MHz en la banda PCS, **1,910–1,915 MHz para el enlace ascendente y 1,990–1,995 MHz para el descendente**. Ese par tiene nombre en el mercado mexicano: es el Bloque D1 del concurso IFT-10 de 2021, la única pieza de 5+5 MHz con cobertura nacional que el regulador ofreció ese año… y que **quedó sin una sola postura**.

Cinco años después, el mismo par de frecuencias es lo que SpaceX necesita para que un teléfono común, el que la gente ya tiene en la bolsa, hable con un satélite.

## Qué autorizó exactamente, en sus palabras

- **Espectro:** 1,910–1,915 MHz (subida) y 1,990–1,995 MHz (bajada), dentro de la banda PCS. Diez megahercios en total.
- **Servicios a ensayar:** mensajería corta (SMS), aplicaciones de datos y voz.
- **Territorio:** 15 entidades en dos bloques. **Norte:** Baja California, Baja California Sur, Chihuahua, Coahuila, Nuevo León, Sonora y Tamaulipas. **Sur:** Campeche, Chiapas, Guerrero, Michoacán, Oaxaca, Quintana Roo, Tabasco y Yucatán.
- **Frontera norte:** cualquier prueba dentro de una franja de 72 kilómetros deberá sujetarse a los protocolos bilaterales vigentes con Estados Unidos.
- **Modalidad A:** pruebas internas con entre 10 y 100 dispositivos estándar de mercado masivo, operados solo por personal técnico de la empresa, con inventario estricto y habilitación o deshabilitación remota, **sin** infraestructura ni líneas de operadores comerciales.
- **Modalidad B:** hasta **1,000 equipos simultáneos por entidad** autorizada, ahora de **usuarios reales** de operadores móviles. Para arrancar, Starlink debe presentar el convenio firmado con cada operador y la arquitectura de integración entre la red terrestre y la satelital.
- **No exclusividad:** obligación de probar con cualquier otro operador que lo solicite, siempre que sea técnicamente factible.
- **Candados:** prohibido comercializar, promocionar o meter la conectividad en paquetes y beneficios; toda mención pública debe aclarar que es experimental; los usuarios de la Modalidad B otorgan consentimiento formal y **no pueden recibir cobros, cargos extra, consumo de saldo ni cambios de plan**.
- **Obligaciones técnicas:** no causar interferencia perjudicial, canal de contacto abierto 24 horas para mitigar o suspender emisiones, límites mexicanos de exposición a radiación no ionizante, informes trimestrales con latencia, velocidad y tasa de éxito de conexión, y una memoria técnica final 30 días antes de que venza el plazo.
- **Sin arranque automático:** el permiso no habilita a transmitir. Con el inventario o los convenios en mano, la CRT tiene hasta 20 días hábiles para autorizar por escrito el inicio.

Leído en conjunto, el documento no se parece a una concesión comercial. Se parece a un sandbox: un espacio acotado donde se puede medir la convivencia de un satélite con una red terrestre sin que haya todavía un mercado, clientes ni tarifas de por medio.

## Cómo funciona el enlace

```
   teléfono común                satélite LEO              pasarela terrena
   (4G, sin app extra)   ⇅   (haz celular)   ⇅   (estación + eNodeB/gNB)   →   core IMS/VoLTE
        1910–1915 MHz ↑           1990–1995 MHz ↓                 del operador móvil

   --- dentro de cobertura terrestre: manda la torre ------------------------
   --- fuera de cobertura: el enlace sube al satélite ----------------------
```

Lo importante es que el teléfono **no sabe** que está hablando con un satélite: usa el mismo protocolo de su red 4G y la misma identificación de suscriptor. Lo único que cambia es el último tramo. Por eso el permiso exige convenios con los operadores: sin su core, sin su IMS, sin su SIM, no hay llamada, ni SMS, ni datos.

## El bloque que nadie quiso

En octubre de 2021, la licitación IFT-10 puso 41 bloques en el mercado. Se recibieron posturas para tres: dos de 800 MHz y uno de 2.5 GHz, que terminaron en AT&T (bloques A1 y A9.01) y Telcel (bloque C1). **37 de los 41 quedaron desiertos.** Entre ellos, el D1: 1,910–1,915 / 1,990–1,995 MHz.

El titular de la Unidad de Espectro Radioeléctrico de entonces lo dijo sin adornos: los altos costos establecidos en la Ley Federal de Derechos «se convierten en una barrera artificial a la entrada de nuevos participantes». El bloque PCS venía con una obligación atractiva —cubrir con 4G o superior **100 localidades de más de 300 habitantes sin servicio móvil en Chiapas, Guerrero, Oaxaca y Veracruz**— y aun así no hubo comprador.

Tampoco es una banda rara. En Estados Unidos ese mismo par se conoce como **bloque G**, y es el que SpaceX arrienda a T-Mobile para operar su Direct to Cell. El regulador mexicano está prestando, en modo experimental, la misma porción de espectro que la industria ya validó: 5+5 MHz es el mínimo con el que se puede montar un canal celular, y en satélite también es el mínimo que sirve.

## La aritmética de la capacidad

Aquí conviene bajar a números, porque el asombro del anuncio se acaba rápido.

SpaceX presentó ante la FCC un pico teórico de **18.3 Mbps de bajada por haz de 5 MHz**; análisis de terceros sobre esa misma documentación sitúan el sistema de primera generación en torno a **10 Mbps por haz** (verificar). Con el codec de voz que usa hoy la red —AMR-WB, unos 12 kbps de carga útil, entre 20 y 25 kbps con cabeceras y control— la cuenta es esta:

- 10 Mbps ÷ 25 kbps ≈ **400 llamadas simultáneas** por haz.
- 10 Mbps ÷ 16 kbps ≈ **625 llamadas simultáneas** por haz.

Ese haz cubre una zona de decenas de kilómetros de diámetro. Y no se puede densificar como una red terrestre: se pueden añadir satélites, pero el espectro sigue siendo el mismo par de 5 MHz, compartido entre todo lo que caiga dentro de la huella. La red terrestre, en cambio, gana capacidad dividiendo el territorio en celdas cada vez más pequeñas; sobre el cielo no hay celdas que achicar.

La conclusión no es un juicio, es aritmética: **esto no es una red de capacidad, es una red de cobertura**. Sirve para tres cosas que la red terrestre no cubre —un SMS de emergencia, un mensaje de WhatsApp, una ubicación de mapas, una voz corta— y deja de servir en cuanto hay cien personas colgando del mismo haz. De ahí que el permiso prohíba comercializarla: no hay forma honesta de vender «tu plan de siempre» con un canal que se agota con un pueblo.

## Quién le paga a quién

El modelo tiene una sola respuesta empresa por empresa: **Starlink no le vende al usuario, le vende al operador**. El usuario conserva su SIM, su número, su plan y su operador; el operador conserva la relación comercial y el ingreso; SpaceX cobra en mayoreo por el terminal habilitado.

Ese arreglo lo confirma la experiencia regional:

- **Chile:** Entel lanzó el servicio con Starlink en mayo de 2025 con SMS gratis y equipos compatibles; el periodo gratuito corría hasta junio de 2026. Desde **marzo de 2026** habilitó aplicaciones: WhatsApp, Google Maps, Mapas, X, AccuWeather, Apple Music y AllTrails. Hoy pide plan habilitado o «bolsa satelital» activa, y el consumo se descuenta de una cuota aparte.
- **Perú:** Entel lo lanzó en diciembre de 2025. Una sola fuente regional afirma «más de 450,000 usuarios en el primer mes» entre Chile y Perú (verificar).
- **Brasil:** Anatel autorizó en octubre de 2026 el uso de la banda de 2 GHz para Direct-to-Device, además de ampliar espectro Ku, Ka y Q/V para los satélites V3.
- **Estados Unidos:** SpaceX obtuvo espectro de 2 GHz el mismo octubre. El 21 de diciembre, la empresa conjunta que formaron **AT&T, T-Mobile y Verizon** para eliminar sus zonas muertas anunció que eligió a **AST SpaceMobile** como su primer socio satelital de D2D.

Esa última línea es la que conviene subrayar. Los operadores estadounidenses están pagando por dos proveedores, no por uno: T-Mobile —el socio de Starlink— entró a la misma empresa conjunta que acaba de aliar a sus otros dos competidores con AST. La simetría no la dicta la tecnología, la dicta el precio que llega después: el operador que firma hoy la prueba fija mañana la tarifa de mayoreo de toda su base fuera de cobertura.

La **cláusula de no exclusividad** del permiso mexicano apunta exactamente ahí. Sin ella, el primer operador en firmar podría negociar exclusividad —y el arma de negociación de SpaceX sobre el siguiente sería un mercado cerrado—. Con ella, los tres operadores del país pueden calcular el mayoreo sobre la misma oferta.

## Los tres calendarios que se cruzan

```
2025 ── mayo: Entel Chile lanza SMS con Starlink
2026 ── mar: Entel suma apps    ·  oct: CRT aprueba en Pleno    ·  6-nov: notifica  ·  dic: anuncio
2027 ── Q1: cierre venta AT&T → Televisa/Fintech   ·  sep: apagón 3G de AT&T
2028 ── nov: vence el permiso experimental de Starlink
```

El experimento vive años que ya están escritos en otros dos procesos: la venta de AT&T México debe cerrar en el primer trimestre de 2027, y el apagado del 3G de AT&T está programado para septiembre de 2027. El hueco que va a dejar el apagado —que nadie pueda llamar en el último 5% del país— es justo el que este tipo de conectividad aspira a llenar.

Y ese hueco es grande, aunque no se note en los folletos. El Reporte Nacional de Cobertura Móvil del extinto IFT, cuarto trimestre de 2024, da 95% de cobertura de banda ancha móvil y 52.6% en 5G; con alrededor de 130 millones de personas, ese 5% sin banda ancha móvil son del orden de **seis millones y medio de personas** (aritmética propia sobre datos de cobertura). No es un mercado menor de usuarios: es un mercado disperso, que es más difícil y más caro.

## Los números a vigilar

- **Los convenios de la Modalidad B.** Es el documento más relevante de los próximos meses: dice qué operador (o cuáles) entró y con qué arquitectura. Sin firmas, el experimento se queda en los 100 teléfonos de la Modalidad A.
- **La tasa de éxito de conexión de los informes trimestrales.** Latencia, velocidad y tasa de éxito son los tres datos que la CRT va a publicar —o a filtrar— y los que permiten comparar el experimento con la cobertura terrestre de los mismos estados.
- **Si el D1 sale otra vez a licitación.** Es la pregunta de fondo. Un bloque que no compró por precio en 2021 podría reasignarse a quien ahora lo necesita; si se hace, con qué obligaciones de cobertura y con qué contraprestación.
- **Si aparece la palabra «comercial».** El permiso lo prohíbe. Si algún operador mexicano anuncia un paquete satelital antes de noviembre de 2028, la realidad habrá cambiado o alguien está corriendo el límite.
- **El precio de las bolsas satelitales.** Con Chile como laboratorio, la tarifa chilena es el proyectil que va a caer en la mesa mexicana; medirla antes vale más que cualquier pronóstico de capacidad.

## Cierre

El experimento de Starlink en México es pequeño a propósito y eso es lo mejor que tiene. Mide tres cosas que no se compran con dinero en la puerta de la regulatoria: si un satélite convive con una red celular en la banda PCS sin interferir a nadie, si la integración entre una red terrestre y una satelital se puede sostener con un core real, y cuánto vale un usuario que deja de estar incomunicado cuando se le cae la torre.

El espectro para hacerlo estaba ahí desde 2021, sin postor, con obligación de cobertura en cuatro estados. Nadie lo quiso porque cien localidades sin servicio no pagan una contraprestación de 20 años. Tal vez desde el espacio la cuenta cambie. Si cambia, el ganador no es el que tiene satélites: es quien logra que el bloque que quedó vacío en un concurso de espectro termine sirviendo a la gente que ese concurso quería cubrir.

*Nota metodológica:* los términos de la autorización —fechas de aprobación y notificación, bloque de 1,910–1,995 MHz, entidades federativas, Modalidades A y B, cláusula de no exclusividad, candados comerciales, reportes e informe previo de 20 días hábiles— provienen del documento de la CRT según su reproducción en DPL News (9 de diciembre de 2026) y de Infobae México (11 de diciembre de 2026). La historia del Bloque D1 y su obligación de cobertura en 100 localidades proviene de las bases y efectos de la licitación IFT-10 del IFT (2021) y del reporte de DPL News del 4 de octubre de 2021 sobre los bloques desiertos; la identidad del bloque G en Estados Unidos es de la página de la FCC sobre la banda PCS. Los datos de Entel Chile (lanzamiento de mayo de 2025, periodo gratuito hasta junio de 2026, aplicaciones desde marzo de 2026, Apps compatibles, requisitos y condiciones del servicio) son del blog público de Entel actualizado el 17 de diciembre de 2026 y de DPL News. La cifra de «450,000 usuarios en el primer mes» entre Chile y Perú pertenece a El Diario 24 y no pudo corroborarse con una fuente primaria: se marca para verificar. Los 18.3 Mbps por haz de 5 MHz son presentados por SpaceX ante la FCC según análisis de terceros, y los 10 Mbps del sistema de primera generación son una estimación de terceros, no un dato oficial: se marcan para verificar. El cálculo de llamadas simultáneas (400 a 625 por haz) es aritmética propia a partir de esos supuestos y de un consumo de 16 a 25 kbps por llamada con codec AMR-WB; no incluye sobrecarga de señalización ni la repartición real de la capacidad, por lo que es una cota superior. El anuncio del 21 de diciembre de 2026 de la empresa conjunta de AT&T, T-Mobile y Verizon sobre AST SpaceMobile proviene del comunicado difundido por GlobeNewswire y lo reporta Satellite Today. Los porcentajes de cobertura (95% y 52.6%) son del Reporte Nacional de Cobertura Móvil del cuarto trimestre de 2024 del IFT tal como lo cita Expansión en su reportaje de julio de 2026. La estimación de población sin banda ancha móvil es aritmética propia sobre esa cobertura y una base de ~130 millones de habitantes. No se usan datos internos de ningún operador.
