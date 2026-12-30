---
title: "El multiplicador no aprende quince tecnologías: estira la que ya sabe"
pubDate: "2026-12-29"
description: "Un pasaje de «The Multiplier Mindset» le pide a las empresas que dejen de buscar expertos en una lista de diecisiete tecnologías y le aconseja al candidato «desarrollar todas las habilidades posibles». Lo primero es cierto; lo segundo es la receta del todólogo. Con lo que ya sabes, la IA no te enseña más áreas: las pone a tu alcance."
categories: [techco-e-ia]
---

Hace unos días escribí aquí sobre *The Multiplier Mindset* y su tesis de fondo: hacer 20% mejores a diez personas rinde más que hacerte 10% mejor tú. Hay una sección del libro que no toqué y que se mete con las vacantes y con lo que el autor le aconseja al ingeniero que las contesta. El pasaje es corto y me llamó la atención por una razón personal: describe con bastante precisión lo que hemos estado haciendo con IA y, al mismo tiempo, da un consejo que creo que hay que corregir.

## La vacante que pide de todo

El autor pone el ejemplo de una empresa que busca «ingenieros que sepan Java, Python, PHP, React, Angular, PostgreSQL, Redis, MongoDB, AWS, S3, administración de sistemas Unix, Git, CI/CD, TDD, Docker y Kubernetes». Son diecisiete cosas, y en la misma línea dice que es imposible que una persona sea experta en todas.

Hasta ahí, de acuerdo. Lo que añade después es lo que vale: lo que esa empresa de verdad necesita no es el experto de diecisiete tecnologías, sino un multiplicador —alguien que aprenda una tecnología nueva si hace falta, con habilidades de gente y de resolución de problemas que tenga impacto—. Y cierra con dos recomendaciones: a las empresas, que aprendan a definir mejor lo que buscan; a quien aplica, que recuerde que no necesita ser experto en todo, sino «desarrollar todas las habilidades posibles».

Del diagnóstico, de acuerdo. Del remedio, no tanto. Y creo que el diagnóstico tiene un punto ciego: la vacante con diecisiete tecnologías casi nunca nace de que la empresa no entienda qué quiere. Nace de cómo se compra talento. La escribe un comité donde caben tres puestos distintos, la recorta un filtro que cuenta palabras, y así de larga se ve. No es un retrato de lo que el puesto exige: es un formato de compra. Pedirle a Recursos Humanos que «defina mejor» es pedirle que rehaga solo el proceso de contratación; el error no está en el anuncio, está en el presupuesto que decidió fundir tres puestos en uno.

## El consejo que devuelve al todólogo

El segundo problema es más grave, porque cae del lado del que lee la vacante: «desarrolla todas las habilidades posibles». Si el error del mercado es pedirte competente en diecisiete tecnologías a la vez, la respuesta no puede ser intentar ser competente en las diecisiete. Esa es, literalmente, la definición del todólogo: el que cubre tres puestos. Lo que el libro critica arriba, lo recomienda abajo.

Lo que sí funciona es otra cosa, y es lo que sostuve aquí la semana pasada: el multiplicador trabaja en las costuras. No abarca más terreno porque sepa más de todo; abarca más porque puede sacar lo que ya sabe de su casilla y usarlo en la que sigue.

```
        MULTIPLICADOR
        una base con profundidad de verdad
                       ▲
                       │  lo que sé: criterio, operación,
                       │  y forma de saber si algo está bien
        ┌──────────────┴───────────────┐
        │       la IA hace de puente   │
        └──────────────┬───────────────┘
                       ▼
        diseño · infraestructura · datos · texto · video
        superficie: la reviso y respondo por ella
```

## Cómo se ve en un año de trabajo

Llevo alrededor de diez años operando redes de voz: IMS, señalización, core. Eso es lo que sé de verdad, y es lo que me sirve para juzgar si algo está bien hecho o solo es bonito. Con un asistente de IA, sin estudiar una carrera nueva, este año salieron cosas que solo no habría intentado:

- El blog que están leyendo: un sitio en Astro con su carrusel, su índice lateral, sus páginas privadas y sus 84 posts migrados. No soy especialista en frontend, pero sé ver cuando un enlace hereda el color del navegador y se vuelve ilegible sobre tema oscuro.
- Identik: tarjetas NFC con PWA, base de datos, servidor, túneles, DNS, correo y pagos, en producción.
- Un laboratorio de observabilidad en casa —node-exporter, Prometheus, Grafana, cAdvisor— con la serie de artículos que salió de ahí.
- Un motor de video vertical con animación a mano alzada en canvas para los shorts, el mazo y el guion de una clase de Helm, y los dos días de Advent of Code que publiqué.
- Una herramienta que lee capturas de señalización de llamadas y señala en qué paso se cayó una sesión.
- La auditoría de consumo eléctrico de mi casa, que midió el homelab en 24.7 W y descartó las sospechas caras antes de que comprara nada.

En ninguna de esas cosas soy experto. En varias, lo prudente habría sido no empezar: hace unos años me faltaban las horas o el atrevimiento. No es que la IA me haya vuelto más inteligente. Es que me quitó la parte que no era mía y me dejó la que sí: saber si lo que me propone me cuadra, y decidir con qué me comprometo.

De ahí sale la corrección al consejo del libro: no son más habilidades, es más territorio sobre la misma. Uno aprende hacia afuera solo cuando ya tiene de dónde empujar.

## La línea entre usar IA y hacerse cargo

El pasaje también separa dos cosas que conviene no confundir. El *vibe coding* —pedirle al modelo que escriba y quedarse con lo que salga— sirve para prototipos rápidos y herramientas internas, no para lo que usan los consumidores, dice. La ingeniería asistida por IA usa el modelo pero conserva lo que él llama fundamentos de ingeniería: pruebas, guías, revisión.

El corte concreto no es cuánta IA usaste ni en qué lenguaje. Es quién revisa y quién paga el error:

```
                 IA usada   quién verifica   quién paga el error
vibe coding      mucha      nadie            el usuario, en prod
IA asistida      mucha      un humano        el equipo que firma
```

La fila de abajo no es una virtud moral: es el costo de estar equivocado puesto en el lugar correcto, en la hora de la revisión y en quien firma, no al final del tubo. Por eso una guía que no entiendes no te sirve, y una que sí puedes auditar te sirve aunque de sus diecisiete tecnologías solo te suenen tres. En un mundo donde el código se abarató, lo que no se abarató fue verificar, responder por ello y decidir.

## Tres reglas que me sirven

- **Profundidad en una.** La que te deja dudar de un resultado que otro te presenta. Lo que no puedes detectar, no lo puedes firmar.
- **Que la IA cruce la frontera, no que sostenga el centro.** Le pido que traduzca lo que ya sé hacia la tecnología nueva: por qué este diseño va a fallar en mi caso, qué cambia si esto crece, dónde está la trampa conocida. El criterio no lo pide prestado; lo pongo yo.
- **Verificación por escrito.** La prueba, la medición, el número, la captura. Si no hay forma de revisar que lo hecho hace lo que dice, no se publica.

Con el peldaño de abajo encogiéndose —lo de los jóvenes y la IA que conté en el post anterior— hay una tentación que se ve como salida: cargar la lista. No. Lo que el mercado empieza a pagar es la capacidad de sacar hacia afuera lo que ya tienes, con manera de saber cuándo te equivocaste. Eso es lo que carga un multiplicador. No leyó diecisiete manuales: sabe por dónde empieza lo que le rodea.

*Nota metodológica:* la lista de tecnologías, la frase «no es necesario ser experto en todas» y el consejo de «desarrollar todas las habilidades posibles» son traducción propia de un pasaje de *The Multiplier Mindset: How to Move from Senior Engineer to Tech Leader in the Age of AI* (Gregor Ojstersek, O'Reilly Media, noviembre de 2026), en las secciones sobre el cambio en la construcción de software y el alza en las expectativas de los puestos. La distinción entre *vibe coding* —prototipos y herramientas internas— e ingeniería asistida por IA como prioridad de los fundamentos de ingeniería es del mismo pasaje. La observación de que las vacantes con listas largas son un formato de compra de talento —comités, filtros automáticos, puestos fundidos— es mía y no tiene respaldo de encuesta. Los trabajos que menciono como ejemplos propios son míos y no citan cifras de terceros; la medición del homelab (24.7 W) es de mi propia auditoría con enchufe de medición, y los 84 posts migrados son del repositorio del blog. Lo del peldaño de abajo viene del post anterior de este blog, donde está la referencia completa (Brynjolfsson, Chandar y Chen, Stanford Digital Economy Lab, agosto de 2026). No se usan datos internos de ningún operador.
