---
title: "El paper que enterró la ingeniería de software y el dato que lo desmiente"
pubDate: "2026-10-31"
description: "Un paper de junio de 2026 sostiene que los agentes de IA eliminan al software como intermediario. Su título cambió en seis días y su propio benchmark muestra una caída de más del 80% al 38% cuando el trabajo no es escribir código, sino mantenerlo."
categories: [tech-humano]
---

Un colega me mandó el enlace con un «wow, ¿qué opinas?». El título era difícil de ignorar: *The End of Software Engineering*. La tesis también: los agentes de inteligencia artificial no son una herramienta nueva dentro del oficio, son el fin del oficio tal como lo conocemos. El código deja de ser el sistema y se vuelve un recurso desechable que un modelo genera y tira sobre la marcha.

Lo leí completo. Y lo primero que llamó mi atención no está en el texto, sino en los metadatos de arXiv: la primera versión se subió el 4 de junio de 2026 y la segunda el 10 de junio, seis días después. En ese intervalo el autor cambió el título por uno mucho más prudente —*Agentic Software: How AI Agents Are Restructuring the Software Paradigm*— y borró de su resumen la frase sobre la «inevitabilidad por primeros principios». Cuando alguien se baja solo del titular y del argumento fuerte en menos de una semana, conviene leer el resto con los ojos abiertos.

Los ojos abiertos, además, es lo que el propio paper termina pidiendo.

## Qué propone, en serio

No es un artículo de opinión vacío; tiene una estructura clara y una idea que merece discutirse. Su definición es limpia: un sistema de software tradicional es una tupla de cómputo, reglas de decisión escritas en código y un entorno que las ejecuta. Lo decisivo es que esas reglas son estáticas: alguien las escribió antes de que llegara la primera petición real. Un sistema agéntico, en cambio, decide en tiempo de ejecución; el modelo es el motor de razonamiento y el código que produce es instrumental.

De ahí salta a una escala histórica que me parece la parte más honesta del texto: del software con licencia que el cliente instalaba, al SaaS que se lo quitó de encima, a lo que llama *Agent-as-a-Service*, donde el cliente ya no especifica cómo se produce un resultado, solo qué resultado quiere. Cada salto le quitó complejidad operativa al usuario. Este, dice, le quita también la complejidad de decidir.

Y de ahí a la parte que más me interesa: si eso es cierto, el trabajo humano cambia de sitio. El valor deja de estar en escribir código correcto y se muda a articular intención con precisión, diseñar la evaluación que le dice al agente si va bien, vigilar el sistema completo y responder por él. Esta persona nueva no es un mejor programador: es un arquitecto de intención y un auditor de resultados.

Hasta aquí, buena conversación.

## El experimento que el propio paper cita

Aquí está el problema. El paper necesita evidencia y la busca en tres lugares: SWE-bench Verified, un piloto de LangChain con enjambres de agentes en flujos de depuración empresarial, y un benchmark llamado EvoClaw. Los dos primeros le sirven; el tercero lo contradice, y no lo esconde, aunque lo trata como un detalle menor.

EvoClaw no mide si un agente resuelve un issue aislado en un repositorio conocido. Mide si puede hacer evolución continua de software: trabajar sobre una historia de commits, donde cada cambio debe preservar la integridad del sistema y donde los errores se acumulan en vez de desaparecer. El resultado, citando a los autores del benchmark: el desempeño cae de más del 80% en tareas aisladas a un máximo de 38% en escenarios continuos. Una caída de más de la mitad, medida sobre doce modelos de frontera y cuatro marcos de agentes.

Ese número no es un detalle. Es la descripción exacta de en qué consiste el software en producción. Escribir una función nueva es la parte divertida y, muchas veces, la más pequeña. Lo que ocupa los años de un sistema es el mantenimiento: corregir sin romper, entender por qué algo que funcionaba dejó de hacerlo, decidir si un cambio de tres líneas va a cobrarse seis meses después en un incidente a las tres de la mañana.

El paper reconoce la brecha y la etiqueta como «no fundamental», un asunto de gestión de contexto y verificación que se resolverá en unos años. Puede ser. Pero mientras tanto, el titular que vendió —el fin de la ingeniería de software— descansa sobre la parte del oficio que el agente todavía no puede sostener.

## El problema del argumento de primeros principios

Hay un segundo problema, y es de forma. El paper presume de un argumento formal. Su proposición central dice que, en un sistema con n componentes donde cualquiera puede interactuar con cualquiera, el número de grafos de dependencia posibles crece de forma exponencial. Es cierto, y es trivial: el conjunto de todos los grafos posibles sobre n nodos es enorme por definición. La conclusión que se extrae —que la complejidad del software crece sin límite mientras la capacidad cognitiva humana es constante, digamos O(1)— no se sigue de ahí.

La ingeniería de software existe precisamente para no construir el grafo completo. Tipos, interfaces, módulos con contratos, pruebas automatizadas, revisiones: todo eso reduce la superficie de interacción que un humano tiene que sostener en la cabeza. Y la capacidad humana tampoco es una constante: es una constante más una pila de herramientas que la amplifican, y esa pila lleva sesenta años creciendo. El compilador también externalizó razonamiento que antes hacía una persona.

Más aún: el argumento, tal como está construido, serviría para justificar cualquier cosa que traiga más cómputo, independientemente de que funcione mejor o peor. Eso no es un argumento, es una forma elegante de decir «hay más cómputo».

## De dónde sale el paper

Dos cosas más, que no invalidan el texto pero sí ayudan a leerlo.

La primera: la «nueva disciplina» que anuncia no la define con literatura, la define citando una entrada de blog corporativa de LangChain de abril de 2026. Un blog de proveedor no instituye un campo de estudio. Es perfectamente válido citarlo como propuesta industrial —de hecho, es interesante como propuesta—, pero convertirlo en la definición fundacional de una disciplina es poner el marketing en el lugar de la evidencia.

La segunda: los datos del framework que presenta como prueba de vida. Afirma que Hermes Agent, de Nous Research, supera las 179,000 estrellas en GitHub y que sus «skills» se auto-parchean cuando se quedan cortas. Lo segundo es plausible como mecanismo de producto; lo primero lo dejo marcado: 179,000 estrellas colocarían a ese repositorio por encima de casi todo el ecosistema de código abierto global, y no verifiqué esa cifra (verificar).

Hay un detalle que no es acusación pero sí contexto: el autor firma desde una firma de inversión en Shenzhen. Un paper de posición escrito desde ahí no es necesariamente peor, pero explica el tono de inevitabilidad. Los papeles que justifican una tesis de inversión tienden a describir el futuro como si ya hubiera ocurrido.

## Qué sí me llevo

Después de todo lo anterior, hay tres ideas que me parecen buenas y que sí uso.

La primera es el desplazamiento del trabajo: si el código se vuelve barato, lo escaso es la intención bien articulada y la capacidad de decir «esto está bien» o «esto no». Eso ya lo veo en mi propio trabajo de operación: cuando el problema está mal planteado, ninguna cantidad de ejecución lo salva.

La segunda es la observabilidad como infraestructura de primera clase. Un sistema de agentes no se diagnostica con los mismos tableros que un servicio web: hay que poder reconstruir la cadena de razonamiento, ver qué herramientas tocó, qué descartó y por qué. Quien haya estado de guardia sabe que un sistema sin trazas es un sistema que no se puede operar. Eso aplica igual a un agente.

La tercera es el modelo de negocio, y coincide con lo que ya pensaba: si el resultado es lo que se entrega, cobrar por resultado tiene sentido para el cliente y para el proveedor. En mi caso, la consecuencia práctica es la misma de siempre: la implementación se cobra una vez, lo que sostiene el negocio es el acompañamiento, y el modelo no se cobra porque el modelo es una commodity.

## Cómo se ve todo esto en el trabajo real

Tengo la suerte de tener un banco de pruebas propio: un asistente que corre 24/7 en una laptop de mi casa y que mantiene dos proyectos en producción, uno de ellos con pagos, tags NFC y usuarios reales.

Lo que me ha enseñado no es lo que dice el paper, sino algo más terco. Cuando hay especificación escrita, pruebas y alguien auditando, el agente rinde a un nivel que no esperaba hace dos años: construye, mide y verifica solo. Cuando la sesión se alarga, cuando el contexto se llena de historia y el problema se vuelve de mantenimiento puro, rinde peor y empieza a inventar continuidad donde no la hay. Es exactamente la curva de EvoClaw: brillante en la tarea acotada, frágil en la evolución sostenida.

Y la mitigación tampoco es magia. Es un spec antes de tocar código; pruebas que digan si algo se rompió; bitácoras con fecha; versiones y tags; commits pequeños. Ese andamiaje no es burocracia de ingeniero viejo: es precisamente lo que hace que un agente pueda trabajar sin arrastrar errores hacia adelante. El paper lo llama «verificación» en la lista de pendientes de investigación. Yo lo llamo el trabajo.

## Lo que de verdad está cambiando

No creo que se esté acabando la ingeniería de software. Creo que se está moviendo el cuello de botella, y eso es distinto y más interesante.

Durante cincuenta años el cuello de botella fue escribir: entender el problema, traducirlo a instrucciones exactas, depurarlas. Ese trabajo se está abaratando rápido y sin vuelta atrás. El nuevo cuello de botella es anterior y posterior a la vez: saber qué queremos, y poder demostrar que lo que salió es lo que queríamos. Decidir y verificar.

El riesgo real no es que los agentes escriban nuestro código. Es que nadie sepa leer lo que escribieron, ni pueda explicar por qué un sistema se comporta como se comporta cuando algo falla un domingo. Un oficio que se vuelve incapaz de auditar sus propios artefactos no se transforma: se apaga.

Por eso el paper me parece valioso a pesar de sus costuras. Acierta en la pregunta, se equivoca en el veredicto y —esto es lo mejor— publica en su propia tabla el dato que lo deja en pausa. Ya me gustaría que más titulares trajeran su contraevidencia incluida.

## Nota metodológica

Este texto analiza *The End of Software Engineering* (v1, 4 de junio de 2026) y su versión revisada *Agentic Software: How AI Agents Are Restructuring the Software Paradigm* (v2, 10 de junio de 2026), de Zhenfeng Cao, en arXiv:2606.05608, un paper de posición sin arbitraje y sin experimentos propios. Las cifras de SWE-bench Verified, del piloto de LangChain y del benchmark EvoClaw se citan tal como las reporta el propio paper; no replico sus mediciones. La referencia a EvoClaw remite a arXiv:2603.13428 según la bibliografía del texto. La cifra de estrellas de GitHub del framework Hermes Agent no la verifiqué y va marcada como tal. La idea de que el mantenimiento domina el costo de un sistema es experiencia de operación, no una medición de este artículo.
