---
title: "Todo mundo habla de Rust: qué hay de real en la fiebre por reescribirlo todo"
pubDate: "2026-12-15"
description: "En el índice TIOBE de diciembre de 2026 Rust está en el puesto 9, con 1.69% de uso, mientras Python lidera con 22.49%. No es el lenguaje más usado y aun así es el tema del año. El movimiento es real, pero la razón de fondo no es solo técnica: en 2026 reescribir dejó de costar un año de equipo."
categories: [techco-e-ia, technical]
---

Rust ocupó el puesto número 9 del índice TIOBE de diciembre de 2026, con 1.69% de cuota: su mejor posición histórica. Arriba está Python, que lidera con 22.49%. Un lenguaje que no es el más usado y que, sin embargo, es el del que más se habla.

En los repositorios de GitHub «reescribir en Rust» dejó de ser una sugerencia para volverse un chiste recurrente: alguien abre un issue en un proyecto en C y propone migrarlo por seguridad y rendimiento. En 2026 ese chiste se volvió, también, una decisión de presupuesto.

La pregunta es justa: ¿es real o es la moda de turno? La respuesta corta es que sí, es real. La larga es más útil, porque se sostiene sobre dos cosas distintas que conviene separar: una razón técnica de veinte años y una razón económica de este año. Y porque trae costos que casi nadie menciona cuando te vende la idea.

## Lo que ya corre en aparatos que usas todos los días

Antes de discutir si el movimiento va a durar, vale ver qué ya se movió. Hay tres clases de reescritura y en las tres hay ejemplos en producción.

Los reemplazos directos buscan ser idénticos al original: cambias el binario y nada más cambia. Ahí están `uutils coreutils` (las utilidades básicas de Unix, en Rust), `sudo-rs` (el `sudo`), `youki` como runtime de contenedores y Arti, la reimplementación del cliente de Tor. Son miles, desde bibliotecas de formato de archivo —la crate de PNG sustituyendo a libpng— hasta infraestructura con financiamiento de comunidad y empresa.

Las alternativas resuelven el mismo problema con otras decisiones: ripgrep en lugar de grep, bat en lugar de cat, Typst en lugar de LaTeX, Polars en lugar de pandas. No intentan ser clones; buscan ser mejores o más cómodas.

Y las auto-reescrituras son las que pesan: Firefox, la infraestructura de Cloudflare, el shell fish, el kernel de Linux y Windows. Según el recuento que hicieron los mantenedores de cot.rs para su charla en Rustikon 2026, el experimento de Rust en el kernel de Linux ya no está marcado como experimental: los mantenedores lo declararon exitoso en el Maintainer Summit de 2025. Entre Linux y Windows, Rust corre en miles de millones de dispositivos. Es, con diferencia, la validación más grande que ha recibido la idea.

En 2026 se le sumó la anécdota local: un port comunitario de VS Code a Rust, RScode, sobre el toolkit GPUI. Nació el 25 de noviembre, ya tiene unas 5,200 estrellas, corre las extensiones sin cambios vía Open VSX y es Apache-2.0. En Linux va como preview, requiere glibc 2.39 o superior, y no tiene Remote-SSH ni actualización automática. Vale la pena señalarlo porque es la clase de noticia que se resume como «VS Code ahora en Rust»: no es el editor oficial, es un port de terceros, con cobertura auto-reportada por su autor. Esa distancia —entre lo que se anuncia y lo que hace el código— es justo la que hay que saber leer.

## Por qué llama tanto la atención: tres motivos viejos y uno nuevo

Los motivos por los que la gente voltea a ver Rust son tres y se repiten en casi cualquier conversación: seguridad de memoria, rendimiento y concurrencia.

**Seguridad de memoria.** Los errores de memoria en C y C++ son desbordes de búfer, uso después de liberar, doble liberación: el programa escribe en una dirección que ya no le pertenece. Chrome contaba ya en 2021 que alrededor del 70% de sus fallos graves de seguridad eran de esa familia, y el equipo de seguridad de Android publica desde 2024 la otra mitad del argumento: al bajar el código nuevo escrito en lenguajes inseguros y subir el escrito en lenguajes seguros, las vulnerabilidades de memoria bajan en línea recta. Rust no «arregla» la memoria a base de dedicación: el compilador rechaza el programa que la maneja mal.

**Rendimiento.** Rust no tiene recolector de basura ni máquina virtual: se compila a código nativo y la gestión de memoria se resuelve en tiempo de compilación. El resultado no es magia, pero se nota. En una prueba que los mantenedores de cot.rs hicieron sobre un directorio de compilación de 37 GB buscando la misma palabra, grep tardó 52 segundos y ripgrep seis. La crate de PNG es casi el doble de rápida que libpng, en buena medida porque el compilador genera instrucciones SIMD por sí solo a partir de un ciclo normal, cosa que en C obliga a escribir la SIMD a mano. Y la utilidad `sort` de uutils corre casi cuatro veces más rápido que la de GNU gracias a un ordenamiento paralelo que, con el modelo de concurrencia de Rust, es razonablemente fácil de escribir sin romper nada.

**Concurrencia.** El mismo modelo que te impide liberar dos veces la misma memoria te impide pasar datos entre hilos sin protección. El eslogan «concurrencia sin miedo» describe algo concreto: si el programa compila, ciertas clases de carrera de datos simplemente no están ahí. Es la razón por la que los equipos de infraestructura lo miran con interés: hay mucho software en el mundo cuya función es atender diez mil conexiones a la vez, y ahí los bugs de concurrencia son los más caros de diagnosticar.

Y uno nuevo, que es el que explica 2026: **el compilador como revisor**. Un modelo de lenguaje puede reintentar mil veces; un revisor humano no. El compilador responde con un error exacto, en el lugar exacto, todas las veces. Jarred Sumner, creador de Bun, lo resumió así al anunciar el puerto de su runtime a Rust: los errores del compilador son un mejor bucle de retroalimentación que una guía de estilo.

Conviene repartir culpas también aquí. Rust ha sido el lenguaje «más admirado» en la encuesta de Stack Overflow varios años seguidos, así que parte del movimiento existe simple y sencillamente porque a la gente le gusta escribirlo. Eso es honesto y no resta argumentos; solo aclara que la afinidad también empuja.

Lo que Rust da y lo que no:

```
LO QUE DA                             LO QUE NO DA
memoria segura sin recolector        velocidad mágica (compara peras con manzanas)
carreras de datos detectadas          garantía de que el programa sea correcto
sin runtime: arranque y uso predecibles  exención de bugs nuevos
errores del compilador como guía       curva de aprendizaje corta
```

## El año en que reescribir dejó de ser un año sabático

Todo lo anterior es cierto desde hace veinte años. Lo que cambió en 2026 es la aritmética.

**Bun.** El runtime de JavaScript pasó de Zig a Rust. El original eran 535,496 líneas de Zig sin contar comentarios. El trabajo duró 11 días con unos 50 flujos de trabajo automáticos corriendo a la vez, con hasta 64 instancias de Claude en paralelo atendiendo, entre otras cosas, unos 16,000 errores de compilación. El resultado: la suite de pruebas completa pasando al 100% en todas las plataformas, un binario más pequeño (6.8 MB menos en Linux, 5.5 en macOS, 3.8 en Windows) y un problema de memoria que vale la pena ver con números.

Cada compilación en proceso filtraba unos 3 MB, para siempre. Después del puerto, la memoria se aplana:

```
Compilaciones seguidas   v1.3.14 (Zig)   v1.4.0 (Rust)
  500                    1,914 MB         526 MB
1,000                    3,506 MB         586 MB
1,500                    5,097 MB         608 MB
2,000                    6,745 MB         609 MB
```

El costo fue de 5.9 mil millones de tokens de entrada sin caché, 690 millones de salida y 72 mil millones de lectura de caché: alrededor de 165,000 dólares a precio de API. La estimación de hacerlo a mano: tres ingenieros que ya conocían el código, un año completo.

**El runtime de GitHub Copilot.** El motor que sostiene el Copilot CLI, la app, el SDK y lo que hay dentro de VS Code y de Office estaba en TypeScript sobre Node y V8. Se reescribió en más de 800,000 líneas de Rust de producción —unas 830,000 en la gráfica oficial— más cerca de 469,000 líneas de pruebas unitarias en Rust, en 128 pull requests que aterrizaron en main de forma incremental, sin congelar las entregas. Lo condujo un solo desarrollador: el trabajo se acabó en pocos meses, donde antes habría significado un equipo completo un año o dos. La motivación era concreta: cada consumidor del SDK en C#, Python, Go, Java o Rust cargaba su propio Node con V8, del orden de 100 MB de memoria por cliente, más un proceso extra que arrancar, monitorear y depurar. Ahora es una biblioteca con interfaz C que se embebe dentro del proceso de la aplicación.

El viejo cálculo y el nuevo:

```
REESCRITURA, 2005   costo = equipo x 12 meses + producto congelado
REESCRITURA, 2026   costo = 1 ingeniero x semanas + tokens + SUITE DE PRUEBAS

La suite de pruebas no es un detalle del presupuesto: es el presupuesto.
```

Ese último renglón es lo más importante del artículo. Lo que hizo viable al puerto de Bun es que su suite de pruebas está escrita en TypeScript, o sea que no depende del lenguaje del runtime: era una lista de verificación lista para usarse y no se saltó ni borró una sola prueba. Cada instancia que escribía código tenía al menos dos revisores en contextos separados que solo veían el diff y recibían la instrucción de asumir que estaba mal. Allá del otro lado, en GitHub, la regla era que las pruebas no se tocaban sin permiso.

Y hay letras chicas que conviene leer. Anthropic compró Bun en diciembre de 2025 y Sumner trabaja ahí; usó una versión preliminar del modelo. GitHub y Anthropic venden los agentes que alaban, así que sus cifras son informes de proveedor. El creador de Zig, Andrew Kelley, objetó el puerto con un argumento que no se cae: la suite de pruebas ya había dejado pasar bugs cuando Bun era Zig, así que tampoco puede avalar un millón de líneas que nadie leyó línea por línea. Incluso la frase de RustConf que corrió ese mes lo señalaba: el compilador impide que un agente escriba código inseguro, pero no impide que escriba, correctamente, el programa equivocado. De eso se encargan las pruebas.

## Dónde duele: los que no lo lograron y lo que sí se rompe

Un artículo sobre Rust que solo menciona victorias es propaganda. Los fracasos existen y son de tres tipos.

**Proyectos que volvieron.** Prisma migró su motor de consultas de Rust de regreso a TypeScript por huecos de equipo, complejidad de despliegue y problemas de ejecución. El estudio de videojuegos Loglog Games abandonó Rust después de tres años: lo encontró excelente para refactorizar y malo para iterar rápido, y describió una comunidad de juego más enfocada en la técnica de los motores que en publicar juegos terminados. La integración de curl con hyper llegó al 95% y se cerró: el último 5% fue más caro que el primero 95, y el impulso comunitario no alcanzó.

**Bugs nuevos.** Cada reescritura introduce errores que el original no tenía; no es un problema de Rust, es un problema de escribir código desde cero. Cloudflare metió un `unwrap` en un componente de puntuación de peticiones; uutils formateaba fechas con un desfase que rompió actualizaciones desatendidas; sudo-rs llegó a mostrar en pantalla la contraseña a medio escribir; TARmageddon fue una vulnerabilidad de ejecución remota de código en async-tar por parsear mal el formato `.tar`; y el primer CVE de código Rust en el kernel de Linux salió de una condición de carrera dentro de un bloque `unsafe` en el driver *binder* de Android. Financiamiento y equipos con experiencia no te libran de eso.

**Tamaño y plataformas.** Los binarios de Rust son grandes por razones reales: manejo de pánicos, implementaciones de `Debug`, la biblioteca estándar compilada dentro, monomorfización de genéricos, enlazado estático. uutils lo resolvió con un binario multicllamada al estilo BusyBox: 73 MB en binarios sueltos se volvieron 13.8 MB —menos que los 18.4 MB de la instalación estándar de GNU— y con compresión UPX baja a 5 MB. Solucionable, sí, pero con trabajo.

Y una advertencia final sobre expectativas: un reescrito chico toma meses, uno mediano entre uno y dos años, uno grande de dos a cinco. Casi siempre más de lo que se estimó. Además Rust no es el único destino sensato: el compilador de TypeScript se está reescribiendo en Go, no en Rust, porque el modelo de programación de Go se parece más al de TypeScript y el código base iba a convivir con ambos lenguajes un buen rato. NTPsec también eligió Go. Son decisiones razonables, no fracasos de imaginación.

## Y a ti, que no programas, ¿qué te toca?

Lo que te va a llegar, si no ha llegado ya, es software que consume menos memoria y se cierra menos seguido. Los números de Bun en 2,000 compilaciones seguidas —de 6,745 MB a 609 MB— y el arreglo de un proceso extra por cliente en Copilot se traducen en aplicaciones que puedes dejar abiertas todo el día sin que la computadora pida auxilio. No es un cambio de estética: es la clase de arreglo que notas cuando tu equipo de ocho años alcanza para una herramienta más.

Y te toca convivir con «reescrito en Rust» como etiqueta de mercadeo. Cuando la veas, tres preguntas sencillas, las mismas que aplican a casi cualquier promesa de software:

- ¿Contra qué suite de pruebas se validó que hace lo mismo que antes?
- ¿Qué número cambió, y de cuánto a cuánto? (memoria, tiempo de arranque, tamaño)
- ¿Quién lo mantiene y con qué licencia? Porque la licencia también es una decisión: restrictiva o permisiva cambia quién puede usarlo.

Si alguna de las tres no se puede responder, la etiqueta es un adjetivo, no un dato.

Hay, por último, una lectura que me interesa más que la técnica. Lo que pasó este año en Bun y en Copilot muestra que el trabajo que los agentes todavía no se llevan es el que define qué significa «está bien». Escribir un millón de líneas se volvió barato; que el compilador te diga que el código no miente sobre la memoria también. Decidir qué pruebas tiene que pasar el programa, y negarse a aceptar un atajo que las rodea: ese trabajo sigue siendo de alguien, y hoy vale más que antes porque es el que sostiene todo lo demás.

Rust no ganó un concurso de popularidad: en TIOBE es el noveno, apenas por encima de PHP y muy lejos de Python. Lo que ganó fue la apuesta de que un lenguaje puede traer un revisor dentro de sí mismo. En 2026 resultó que el revisor más barato también le sirve a las máquinas que escriben. Esa es la fiebre real, y es más interesante que la moda.

*(Nota metodológica: los datos de TIOBE corresponden a la edición de diciembre de 2026: Python primero con 22.49%, Rust en el puesto 9 con 1.69% —su mejor posición histórica—, PHP de regreso en el puesto 10 y Go bajando al 13. Las cifras de Bun provienen del anuncio de Jarred Sumner del 8 de julio de 2026, incluida la tabla de memoria de v1.3.14 contra v1.4.0, los 535,496 líneas de Zig y los 165,000 dólares en tokens a precio de API. Las del runtime de Copilot provienen del artículo de GitHub sobre la migración: más de 800,000 líneas de Rust de producción, 128 pull requests y cerca de 469,000 líneas de pruebas unitarias. Los ejemplos de rendimiento, tamaños de binario, fracasos y CVEs se toman de la revisión de Mateusz Maćkowski y Marek Grzelak, mantenedores de cot.rs, publicada por JetBrains el 10 de agosto de 2026 con base en su charla en Rustikon 2026; el dato de Chrome sobre el 70% de fallos graves por memoria y los datos de Android son los publicados por sus propios equipos de seguridad. Se mencionan como reporte de proveedor, y así deben leerse, los costos de ambos puertos y el dato de memoria del runtime de Copilot difundido por The Register. RScode es un port comunitario de terceros, no un producto de Microsoft, y su cobertura es auto-reportada por su autor. No se incluyen datos de la operación de ningún cliente.)*
