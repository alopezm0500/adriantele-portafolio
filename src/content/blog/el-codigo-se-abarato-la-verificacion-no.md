---
title: "Generar código se volvió barato; la verificación no: lo que O'Reilly publicó en 2026"
pubDate: "2026-12-29"
description: "Un repaso independiente del catálogo 2026 de O'Reilly —192 libros, 131 dentro del tema, los 55 mejores leídos en prefacio y primer capítulo— encuentra el mismo argumento en casi todos los títulos fuertes: el código dejó de ser el cuello de botella. La verificación, la intención y la rendición de cuentas, no."
categories: [techco-e-ia]
---

De todo lo que salió en 2026 sobre ingeniería de software hay una frase que no es cifra y que vale más que varias: «el tema principal del catálogo 2026 no es cómo usar un agente, sino cómo verificar y dirigir su trabajo dentro de una organización grande. Generar código se volvió barato; la verificación, la intención y la rendición de cuentas, no».

La escribió Alexander Polomodov, que lleva el canal Knizhny kub y reseña libros de O'Reilly desde hace años, en un repaso publicado el 5 de diciembre. Lo que la sostiene es el método: 192 libros del catálogo con fecha de 2026 o posterior —la mitad todavía en Early Release, es decir, escribiéndose capítulo por capítulo—, 61 descartados por tema, 131 candidatos, y los 55 mejor rankeados leídos en descripción, tabla de contenido, prefacio y primer capítulo. El propio autor advierte lo que falta: nadie leyó los libros completos, el ranking es personal y las fichas se revisaron contra el catálogo el 25 de diciembre.

Con esas reservas, el documento sirve para algo que ningún informe de tendencias patrocinado hace bien: ver hacia dónde se mueve una editorial técnica, que es donde acaban documentándose las prácticas que después se vuelven manual.

## Del «cómo funciona» al «cómo se opera»

El contraste con el catálogo de hace dos años es el hallazgo más limpio. En 2024 los libros preguntaban cómo funciona un modelo de lenguaje, cómo se arma recuperación y cómo se escribe un prompt. En 2026 la gravedad se movió a operar agentes: *harness*, contexto, memoria, permisos, confiabilidad y plataformas para muchos equipos.

Los títulos fuertes del año, con lo que aporta cada uno:

- **Evals for AI Engineers** (Shreya Shankar y Hamel Husain, octubre). Evalúa al revés de como se enseña: empieza leyendo trazas y analizando errores con métodos cualitativos, y solo después decide qué contar. Luego vienen acuerdos entre anotadores, jueces automáticos con validación y evaluación dentro de la tubería de entrega.
- **AI Agents: The Definitive Guide** (Nicole Koenigstein, septiembre). El agente como un modelo en un ciclo de razonar, actuar y recibir retroalimentación; contratos y salida estructurada, sandboxes, control de herramientas —«los prompts de sistema no son contención»— y evaluación sobre trazas reales.
- **AI Agent Governance** (Kesha Williams, Early Release, previsto para diciembre de 2027). Cuatro pilares: registro de agentes y de sus corridas, un punto de control entre la decisión y la acción, mecanismo de reversa, e identidad separada para cada agente.
- **Agent Memory** (Benjamin Labaschin, Early Release). La memoria como tubería de ingeniería: qué escribir, qué corregir, qué olvidar.
- **Enterprise Agentic Engineering** (Chris Ford, Early Release, julio de 2027). Los casos de éxito con agentes vienen de individuos sin código legado, sin restricciones de arquitectura y sin dueños de sistema; una empresa grande tiene las tres cosas, así que su éxito se ve distinto. El primer capítulo va de ingeniería inversa: usar al agente primero para entender el sistema viejo, y solo después para cambiarlo.
- **Architecture as Code** (Neal Ford, Mark Richards y Jonathan Johnson, Early Release). Un lenguaje compacto de definición de arquitectura que personas y agentes pueden leer, y que alimenta funciones de aptitud: comprobaciones automáticas. La frase que resume la idea: un agente no va a leer el wiki, pero no puede pasar por encima de una comprobación que falla.
- **Code Governance for AI-Native Software Development** (Matt Stine e Itamar Friedman, informe). Un capítulo y una idea: cuando el código se escribía a mano, la calidad no la aseguraban los procedimientos de revisión sino la lentitud humana —las pausas en las que el código se pensaba—. La IA quitó ese mecanismo invisible, así que la calidad no se revisa al final: se construye a lo largo del ciclo.
- **Observability Engineering, 2a edición** (Charity Majors, Liz Fong-Jones y George Miranda, junio). Reescrito casi desde cero: eventos estructurados anchos en lugar de tres señales separadas, y una tesis que encaja con el año: la observabilidad es la comprobación de la intención y la última línea de defensa del código que escribió un agente.
- **Agentic Reliability Engineering** (Dávid Jámbor, diciembre). El paso después de SRE: SRE automatiza acciones; esta disciplina automatiza decisiones. Las rutinarias y reversibles se diseñan una vez y se entregan a agentes dentro de límites; las nuevas y las irreversibles se quedan con personas. Cuatro planos: señales, razonamiento, ejecución y gobierno.

A eso se suman las segundas ediciones de los clásicos —*Designing Data-Intensive Applications* (Martin Kleppmann y Chris Riccomini, febrero), *Site Reliability Engineering* (Google, septiembre) y el libro nuevo de Sam Newman sobre sistemas distribuidos resilientes (septiembre)—. Son, con diferencia, los libros maduros del año; entre los de agentes hay pocos terminados. Y una advertencia de método que sirve para cualquier tema en movimiento: la editorial escribe más lento que la práctica. El libro de MCP salió en septiembre ya advirtiendo que la versión de julio de la especificación había cambiado el transporte.

## La idea que atraviesa el año

El argumento que se repite en casi todos los títulos fuertes se rastrea hasta 1986. Chris Ford lo toma de «No Silver Bullet», de Fred Brooks: los agentes eliminan complejidad accidental —la del lenguaje, la del *boilerplate*—, no la complejidad esencial: qué se requiere, cómo se comprueba, quién responde. La intención, las restricciones de arquitectura y la rendición de cuentas se quedan del lado humano.

```
  ANTES  (lento por diseño)               AHORA  (rápido por diseño)
  idea ─► pausa ─► código ─► revisión     idea ─► agente ─► código ─► ¿quién firma?
  la pausa pensaba y verificaba           la pausa se fue: hay que ponerla
```

Del diagrama se desprende todo lo demás. Si la pausa desapareció, la verificación tiene que aparecer en otro lado, y ese otro lado cuesta: es lectura, es comprobación, es alguien con nombre dispuesto a decir «esto no va». Por eso el año pasado las métricas de confianza no mejoraron tanto como las de generación.

## Verificar es otro trabajo, y los datos lo muestran

Tres mediciones de 2025 y 2026 apuntan a lo mismo y ninguna viene de una editorial:

- **Experimento aleatorizado de METR (julio de 2025).** A 16 desarrolladores experimentados de proyectos abiertos se les asignaron tareas reales de su propio código, con y sin herramientas de IA. Con IA tardaron **19% más**. Antes del estudio esperaban una reducción de tiempo de hasta 24%; al terminar estimaban que la IA los había hecho **20% más rápidos**. Es un estudio pequeño y sus autores lo dicen: no generaliza. Lo que mide es la brecha entre percepción y reloj.
- **Encuesta DORA 2025 (septiembre de 2025, cerca de 5,000 profesionales).** Adopción de IA en 90% y más de 80% que reporta mejor productividad. Pero la adopción de IA se asocia a **más velocidad de entrega y más inestabilidad en producción**; probaron si la recuperación rápida compensaba los fallos extra y no. Además, **30% de los desarrolladores** dice tener poca o ninguna confianza en el código que genera la IA, contra 24% que confía mucho. La confianza baja y la adopción sube: esa es la brecha de 2026.
- **«Balancing AI tensions» (DORA, marzo de 2026, mil 110 respuestas abiertas de ingenieros de Google).** Le puso nombre al costo: el **impuesto de la verificación**. El tiempo que se ahorra escribiendo se va en verificar y en reformular, porque verificar es una tarea cognitiva distinta de crear. El revisor que lee por encima un cambio que se ve plausible es el mecanismo por el que entran los bugs sutiles, la deuda técnica y la documentación hueca.
- **El informe de ROI de DORA (abril de 2026).** Puso modelo: la curva en J de la adopción, con su baja temporal antes de la subida —el «costo de colegiatura» de la transformación, que invita a cancelar el programa justo antes de que empiece a rendir— y un impuesto por inestabilidad, con un ejemplo ilustrativo en el que la tasa de fallos sube de 5% a 6%.

## Lo que eso deja en un área de operación

En operación de red, la intención y la rendición de cuentas no son conceptos nuevos: tienen nombre. Un SLO dice qué promete el servicio; una ventana de cambio dice cuándo se puede tocar; la guardia dice quién responde a las tres de la mañana; el visto bueno dice quién firmó. El agente no inventó el problema; lo rompió de otra forma. Si el cambio llega generado y nadie puede leer el diff, el control de cambios se vuelve liturgia.

Nada de eso se arregla comprando licencias. El libro de Peter Bell sobre adopción de IA en ingeniería (Early Release) abre con dos casos compuestos: en el primero se repartieron licencias desde arriba y el piloto no produjo nada; en el segundo la adopción se trató como un cambio de proceso. Su tesis: **la IA amplifica lo que la organización ya tiene** —cultura, confianza, disciplina de ingeniería, experiencia de desarrollo—; si eso falta, amplifica su ausencia.

Con los libros del año en la mano, estas son las cinco piezas que yo pondría en pie antes de dejar que un agente toque algo que puede llegar a producción:

1. **Reversa a la mano.** Qué se deshace, cómo y en cuánto tiempo. Un mecanismo de rollback que sea botón y no trámite.
2. **El punto de control.** La decisión del agente no es la acción: entre una y otra hay una compuerta.
3. **Identidad propia por agente.** Un agente que actúa con la credencial de una persona destruye la auditoría: se necesita identidad y registro de a nombre de quién corre.
4. **La comprobación automática.** Lo que se puede expresar como propiedad del sistema —funciones de aptitud, arquitectura como código— se verifica en la tubería antes de fusionar, no en el wiki.
5. **La traza y el error real.** Antes de las métricas, leer trazas y clasificar errores; después, medir costo por tarea completada, no precio por token.

## La lectura incómoda

Hay dos formas de leer todo esto y conviene decirlas. La primera es la que se anuncia en LinkedIn: los agentes escriben el código, entonces la verificación es el nuevo empleo. La segunda es más aburrida y coincide con los libros: la verificación **siempre** fue el trabajo; lo que pasó fue que la lentitud humana la garantizaba gratis mientras el código se escribía a mano. Al quitar la pausa, todo lo que dependía de ella —pensar la intención, verificar, responder— quedó a la vista como lo que siempre fue: un trabajo, con costo y con nombre.

De ahí sale la pregunta que hoy tiene sentido llevar a cualquier equipo, en especial en mercados pequeños donde la tentación es comprar herramientas y sueldos sin cambiar el proceso. No es cuánto código escribió tu agente. Es **quién responde por el que llegó a producción**, con nombre y apellido, y si esa persona puede comprobarlo. Si la respuesta es «el equipo», la siguiente pregunta es con qué: con trazas, con registro, con reversa, con comprobaciones que no se pueden saltar. Si la respuesta es «nadie», no hay verificación: hay confianza ciega con mejor marketing.

Y la parte que conecta con el trabajo de ingeniería es que este es el primer año en que verificar deja de ser una frase y se vuelve inventario: evals, registro de agentes, compuertas, identidad, rollback, observabilidad por eventos. El que aprende a montar eso no está escribiendo menos código. Está escribiendo el que funciona.

*Nota metodológica:* la frase citada y las cifras del repaso del catálogo —192 libros de O'Reilly con fecha de 2026 o posterior, 61 descartados, 131 candidatos, los 55 mejores leídos en descripción, índice y primer capítulo, fichas verificadas el 25 de diciembre de 2026— provienen del artículo «O'Reilly books of 2026: a reading list for engineering leaders over the holidays», de Alexander Polomodov (polomodov.tech, 5 de diciembre de 2026), y son su opinión y su método, no datos de la editorial. Las fechas, nombres de autores y estados —publicado o Early Release— de los libros reseñados provienen de ese mismo repaso; varios están en borrador y su contenido puede cambiar. La interpretación de «No Silver Bullet» de Fred Brooks vía Chris Ford, la frase sobre el wiki y las comprobaciones, la descripción de la lentitud humana que eliminó la IA y la tesis de la observabilidad como última línea de defensa son del repaso, que resume prefacios y primeros capítulos. El experimento de METR es «Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity» (julio de 2025): 16 desarrolladores, 19% más de tiempo con IA, expectativa inicial de reducción de 24% y estimación posterior de 20% de reducción; los autores limitan su alcance. Las cifras de DORA son de la encuesta State of AI-assisted Software Development 2025 (cerca de 5,000 profesionales; adopción de 90%; más de 80% que reporta productividad; 30% con poca o ninguna confianza frente a 24% con mucha), del artículo «Balancing AI tensions» (DORA, 10 de marzo de 2026, con mil 110 respuestas abiertas de ingenieros de Google en el tercer trimestre de 2025) y del informe The ROI of AI-Assisted Software Development (DORA, 2026, con notas de prensa de mayo de 2026), del que se cita como ilustrativo el ejemplo de la tasa de fallos de 5% a 6%; son encuestas y modelos, no mediciones experimentales. La observación de que el catálogo de 2024 preguntaba otras cosas es del autor del repaso, a partir de su memoria del catálogo. La lista de cinco piezas es propia y no aparece junta en ninguno de los libros: se apoya en las propuestas de Architecture as Code, AI Agent Governance, Code Governance, Observability Engineering y Evals for AI Engineers, que son las fuentes de cada pieza. La afirmación de que los SRE son menos de 4% de los ingenieros de Google proviene del repaso de la segunda edición de SRE. No se usan datos internos de ningún operador.
