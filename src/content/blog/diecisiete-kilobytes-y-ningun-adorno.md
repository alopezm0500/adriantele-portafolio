---
title: "Diecisiete kilobytes y ningún adorno: lo que Advent of Code hace bien y casi nadie copia"
pubDate: "2026-12-01"
description: "La página de Advent of Code se ve como una terminal de 1998 y carga antes de que sueltes el enlace. Medí lo que pesa, revisé su hoja de estilos y encontré una lección incómoda para cualquiera que publique en la web: el diseño que mejor funciona es el que se quita de en medio."
categories: [techco-e-ia, tech-humano]
---

Hoy abrió Advent of Code 2026, el calendario de puzzles de programación que cada diciembre publica dos retos diarios hasta el día 25. Entré a la página del día, resolví el primero y me quedé más tiempo mirando el diseño que el enunciado. No por bonito: por lo que revela.

La página se ve como una terminal vieja. Fondo casi negro, texto gris, tipografía monoespaciada, líneas de asteriscos y un árbol de Navidad dibujado en ASCII. No hay animaciones de entrada, no hay carrusel, no hay banner de cookies, no hay botón que brille. Y carga antes de que sueltes el enlace.

## Lo que realmente pesa

Medí la página con `curl` esta mañana, sin adornos:

- HTML de la portada del evento: **7.4 KB**.
- Hoja de estilos completa del sitio: **9.7 KB**.
- JavaScript: unos **2.5 KB** repartidos en tres bloques insertados en el propio HTML.
- Una sola fuente, autoalojada, un solo peso: Source Code Pro Light, 92 KB de archivo `.woff`.

Todo lo demás —el logo, el árbol, los separadores, los iconos de estrella— es texto. No hay imágenes en la portada del evento porque no hacen falta. Diecisiete kilobytes de HTML, CSS y JS explican el sitio completo, y ahí dentro caben un calendario de 25 días, el sistema de cuentas, la clasificación privada y el texto de cada puzzle.

Vale la pena ver lo que **no** tiene. Ni una sola regla `@media`: cero puntos de quiebre, cero diseño adaptable declarado. La columna mide 45 `em` y el cuerpo del documento pide un ancho mínimo de 60 `em`, así que en un teléfono el sitio no se reacomoda; se desplaza. Es una decisión explícita de no participar en la conversación sobre responsive, y aun así cientos de miles de personas lo usan cada año desde el teléfono.

## Dónde se gastó el criterio

Que sea sencillo no significa que sea descuidado. Los detalles delatan a alguien que pensó cada línea:

- El fondo es `#0f0f23` y el texto `#cccccc`: contraste suficiente para leer horas sin fatiga, sin llegar al blanco puro sobre negro que deslumbra de noche.
- El verde `#99ff99` está reservado para acciones y enlaces. Por eso, cuando aparece, sabes exactamente qué es clicable.
- La tipografía es monoespaciada a 14 puntos, no por estética retro, sino porque el contenido son bloques de código y listas de números: así el ejemplo del puzzle se alinea solo.
- Uno de los tres bloques de JavaScript está ahí para que un triple clic seleccione el bloque de código completo. Eso es todo lo que hace. Es la única función "de producto" del sitio y existe para que copies y pegues mejor.

El tercer bloque es el único tercero que entra a la página: un analytics de Google con IP anonimizada. Ni un framework, ni un CDN de iconos, ni un gestor de etiquetas.

## La consistencia como marca

Advent of Code se ve prácticamente igual desde sus primeros años. Cada diciembre, el mismo encabezado, el mismo verde, la misma estrella al resolver. Eso significa que nadie tiene que reaprender la interfaz: quien vuelve después de tres años encuentra el sitio donde lo dejó, y eso produce una confianza que ninguna animación de scroll puede comprar.

Ahí está el punto que me interesa: el diseño no es la marca. La marca es el ritual —diciembre, dos estrellas por día, la clasificación entre amigos— y la interfaz solo se aparta para que el ritual ocurra.

## El contraste que incomoda

Los patrocinadores de este año son Sony Interactive Entertainment, Shopify, Brex, CGI o Fullscript, entre otros. Dinero grande de la industria, servido en una página que parece escrita a mano en los noventa y que funciona en una laptop de 2013 con conexión mala.

Esa combinación es una tesis silenciosa: la calidad de un producto no se mide por la envoltura. Y es incómoda porque la mayoría de los sitios que visito —esta casa incluida— hacemos lo contrario. Mi portada, con todo y que la construí buscando velocidad, entrega unos 21 KB de HTML más 4.9 KB de CSS y 2 KB de JavaScript, antes de las portadas de los artículos. No está mal para estándares actuales: un sitio corporativo típico pasa del megabyte con mucha facilidad. Pero contra esos 17 KB no hay defensa posible.

No estoy proponiendo que todo se vea como una terminal. Un blog ilustrado, una tienda o una landing de producto necesitan imágenes, jerarquía y algo de color. Lo que sí me llevo es el orden de las preguntas: antes de preguntar "qué le agrego", preguntar "qué le quito y sigue funcionando".

## Diseñar es decidir qué se tira

La página de Advent of Code no es buena porque sea austera. Es buena porque cada elemento que quedó tiene un trabajo, y lo que no lo tenía nunca entró. Eso requiere más criterio que agregar cosas: quitar obliga a saber qué es esencial y a defenderlo frente a la tentación de que algo "se vea más moderno".

En un año en que medio internet se rediseña para parecerse al mismo panel de tarjetas con degradado, hay algo casi político en un sitio que decide no moverse. No es nostalgia: es resistencia al ruido. Y para un proyecto que quiere que la gente lea, piense y resuelva, el ruido es el enemigo, no la estética.

Me quedé con una pregunta práctica: si mi blog abriera en un tercio del peso que tiene hoy y siguiera leyéndose igual de cómodo, ¿alguien lo notaría? Probablemente no. Y eso, en diseño, suele ser el elogio más alto.

*Cómo medí: pesos de HTML, CSS, JS y fuente obtenidos con `curl -w '%{size_download}'` contra adventofcode.com y contra mi propio sitio el 1 de diciembre de 2026, en la primera carga de cada página; los valores son bytes de transferencia sin comprimir por parte del cliente, tal como los reportó el servidor. Las reglas de estilo citadas salen del archivo `style.css` del sitio, leído directamente.*
