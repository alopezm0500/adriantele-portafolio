# Cómo estar listo para exponer la clase de Helm

No es el contenido del mazo —eso está en la lectura del mazo—: esto es lo que necesito para llegar a exponer sin repasar diapositiva por diapositiva a última hora. Tres cosas: el hilo que no se puede perder, las ideas que tengo que poder explicar sin apoyo visual, y el ensayo con tiempos y preguntas.

## El hilo en sesenta segundos

Si solo me acuerdo de una cosa, es esta secuencia de cinco pasos. Todo lo demás cuelga de ahí:

1. Kubernetes aplica objetos y mantiene el estado deseado.
2. El API no tiene la noción de «aplicación», ni de versión, ni de historial.
3. Por eso aplicar YAML a mano se rompe cuando hay más de un ambiente o más de un despliegue al mes.
4. Helm agrega paquete, parámetros e historial: chart, values, release.
5. Y como todo el ecosistema publica en ese formato, además es la puerta de entrada a instalar software de terceros.

La frase con la que abro y con la que cierro: **Kubernetes no se quedó corto, se quedó mínimo a propósito.** Esa es la tesis; si se me cae, la clase se vuelve un tutorial de comandos.

## Las doce ideas que debo explicar sin diapositiva

Cada una en dos frases, en voz alta, sin leer. Si alguna me sale trabada, es la que hay que repasar.

**1. Chart, values y release.** El chart es el paquete con plantillas y valores por defecto; los values son con qué se instancia; el release es el resultado vivo de instalar un chart con un nombre en un namespace, con historial propio.

**2. Release no es revisión.** El release es la identidad («demo» en el namespace «lab»); la revisión es cada estado de ese release en el tiempo. Un release tiene muchas revisiones, y por eso existe el rollback.

**3. Por qué Helm 3 no tiene Tiller.** Helm 2 necesitaba un componente dentro del clúster con permisos amplios, y eso era una superficie de ataque. Helm 3 habla con el API con mi kubeconfig y guarda el estado de cada release como objeto del clúster.

**4. Cuándo gana un values file y cuándo gana `--set`.** El último que aparece en la línea de comandos gana. Con varios `-f`, el último archivo pisa las claves repetidas; `--set` va al final y pisa todo.

**5. Por qué `nindent` y no `indent`.** Porque además de indentar agrega el salto de línea inicial; sin él, el bloque renderizado queda pegado a la línea anterior y el YAML es inválido. Ese es el error que le voy a mostrar al grupo.

**6. `version` contra `appVersion`.** `version` es del chart (el paquete), `appVersion` es la versión de lo que el chart despliega. Un chart puede cambiar sin que cambie la aplicación. Y `--version` selecciona el chart, no la imagen.

**7. Value por ambiente sin duplicar el chart.** `values.yaml` trae los defaults; cada ambiente aporta su archivo. Si necesito un chart distinto por ambiente, el diseño está mal.

**8. Para qué sirven los hooks.** Para lo que tiene que pasar antes o después del despliegue: la migración de base de datos, la prueba de humo. Si el hook falla, con `--atomic` el despliegue se revierte.

**9. Qué revierte el rollback y qué no.** Revierte manifiestos. No revierte datos: si la revisión anterior incluía una migración, volver atrás deja la aplicación vieja hablando con una base nueva.

**10. Helm no reconcilia.** Aplica y se retira; si alguien cambia algo a mano, Helm no lo corrige. Eso lo hacen Argo CD o Flux, y por eso se usan juntos: Helm genera, el controlador sostiene.

**11. Kustomize no es el enemigo.** Resuelve la variación entre ambientes con capas y parches, sin plantillas. Para una app propia con dos variantes suele ser más simple; Helm gana cuando hay que distribuir o cuando el ecosistema ya publica en charts.

**12. Chart y operator no son lo mismo.** Un chart despliega y se retira. Un operator se queda y opera: respaldos, conmutación, escalamiento. En el core donde trabajo conviven los dos, más la CLI de OpenShift.

## El guion de la demo

La demo va en el acto 2, dura unos doce minutos y es lo que decide si la clase se entiende. La regla: primero el dolor, después la solución. Nunca al revés.

1. **Mostrar la carpeta con los YAML.** Tres ambientes, tres carpetas. Abrir el diff de dos: tres líneas distintas. Frase: «este es el problema del día».
2. **Aplicar a mano.** `kubectl apply -f dev/` y ver los objetos arriba. Aprovechar para nombrar los cuatro objetos y decir que ninguno se llama «aplicación».
3. **Provocar el dolor.** Cambiar un valor en producción a mano y no en preproducción. Preguntar: «¿dónde está escrito que producción tiene cuatro réplicas?». La respuesta honesta es en ningún lado.
4. **Actualización a medias.** Cambiar imagen y config; el config falla. Preguntar cómo se regresa. Aquí nadie tiene buena respuesta, y ese silencio es el que aprovecho para entrar a Helm.
5. **`helm create demo`.** Enseñar el esqueleto. No explicarlo todo: solo `Chart.yaml`, `values.yaml` y `templates/`.
6. **Instalar.** `helm install demo ./demo -n lab --create-namespace`. Ver los objetos creados sin haberlos escrito uno por uno.
7. **Cambiar con values.** `helm upgrade demo ./demo -f prod.yaml`. Mostrar que el mismo chart produce otra cosa sin tocar plantillas.
8. **Falla provocada.** Un upgrade con un valor inválido, `helm history`, `helm rollback demo 1`. Cerrar con la frase: «esto es lo que no tenía hace diez minutos».

**Plan B de la demo:** si el clúster no levanta o no hay internet, `helm template` renderiza sin clúster y `helm history` se reemplaza por el diagrama de revisiones del mazo. Mejor eso que pedir paciencia al grupo.

## Ensayo: tres pasadas, no una

- **Pasada 1, solo y sin cronómetro (60 min).** Recorrer el mazo completo explicando en voz alta. Objetivo: encontrar los dos o tres puntos donde me trabo. Anotarlos en una tarjeta.
- **Pasada 2, con cronómetro (140 min máximo).** Presupuesto por acto: apertura 5, antes de Helm 15, problema 20 con demo, Helm 40, multi-ambiente 15, ecosistema 15, cierre y laboratorio 15. Si un acto se pasa más del 30%, recortar ahí, no en la demo.
- **Pasada 3, con alguien que pregunte (30 min).** Que me interrumpa con dudas en la mitad de la explicación. Es el único ensayo que se parece a exponer de verdad.

Entre pasadas, no releer las diapositivas: releer esta guía. La diapositiva es el apoyo; lo que hay que fijar es la explicación.


## Preguntas que me van a hacer

Respuestas cortas, sin rodeos. Si la pregunta es más profunda, la dejo para después de la clase: en el momento, lo que hace daño es improvisar de más.

**¿Helm reemplaza a kubectl?** No. Helm termina llamando al API con el mismo kubeconfig que `kubectl`; lo que agrega es el paquete y el historial. `kubectl` sigue siendo la herramienta de inspección.

**¿Puedo usar Helm sin clúster?** Sí, para autoría: `helm template` y `helm lint` trabajan local. Es lo que se hace en un pipeline antes de aplicar.

**¿Dónde guarda el estado?** En el propio clúster, asociado al release. No hay servidor externo ni base de datos aparte.

**¿Qué pasa si alguien borra el namespace?** Se van los objetos y el historial con ellos. Por eso `helm list` no muestra nada después y no hay rollback posible.

**¿Sirve para producción?** Sí, y es lo más común. Lo que no hace es vigilar deriva: para eso se suma Argo CD o Flux.

**¿Los secretos van en values?** No. Los values quedan en el historial del release. Van por gestor de secretos, por inyección desde el pipeline o cifrados en el repositorio.

**¿Por qué no usar solo Kustomize?** Porque no distribuye ni versiona como paquete. Si el software es mío y solo cambia por ambiente, Kustomize es más simple; si hay que entregarlo o consumir charts de terceros, Helm.

**¿Helm sirve en OpenShift?** Sí, con la misma mecánica; ahí convive con la CLI `oc` y con operadores. Un chart despliega, un operator opera.

**¿Qué diferencia hay con un operador?** El operador tiene lógica: sabe hacer respaldos, promover, reparar. El chart solo sabe renderizar y aplicar.

**¿Y si el upgrade falla a la mitad?** Con `--atomic` se revierte solo; sin él, `helm history` y `helm rollback`. Ojo: revierte manifiestos, no datos.

**¿Cuántos values son demasiados?** Cuando nadie puede leer el `values.yaml` sin abrir las plantillas. Regla: se parametriza lo que cambia entre ambientes, no lo que cambia entre versiones.

**¿Helm 2 o 3?** Helm 3, siempre. Si una guía menciona `helm init` o Tiller, es de otra época.

## Errores de exposición que debo evitar

- **Leer la diapositiva.** Si la pantalla dice «El último gana», la frase que digo es otra: «si tengo tres archivos de valores, el que va al final de la línea de comandos es el que manda».
- **Explicar Go template completo.** Se enseña lo mínimo —values, nombre del release, include, `toYaml` con `nindent`— y se dice explícitamente que lo demás se aprende cuando aparece.
- **Decir «esto es fácil» o «es solo YAML».** Para quien nunca lo ha usado, no lo es, y decirlo rompe la confianza.
- **Disculparme por el mazo.** Si una diapositiva no funciona, la cambio antes, no durante.
- **Saltarme la demo.** Es el único momento en que el grupo ve el valor; sin ella la clase es una lista de comandos.
- **Terminar sin ejercicios.** Lo que se llevan es la tarea, no las diapositivas.

## Frases de transición

Sirven para no perder el hilo entre actos sin decir «bueno, ahora…»:

- Del 1 al 2: «Ese es el problema. Ahora vamos a provocarlo en vivo».
- Del 2 al 3: «Lo que acaban de ver es exactamente lo que Helm resuelve».
- Del 3 al 4: «Ya sé desplegar. Ahora, ¿cómo no duplicar el chart tres veces?».
- Del 4 al 5: «Y todo esto no es solo mío: el ecosistema entero publica así».
- Al cierre: «Si se llevan una sola frase, que sea esta: Helm no reemplaza a Kubernetes, le agrega lo que decidió no tener».

## Checklist del día

**La noche anterior**

- Clúster local arriba y probado con la demo completa, de principio a fin.
- `helm version` y `kubectl version --client` funcionando en la máquina que voy a usar.
- Mazo en `.pptx` y en `.pdf` en una USB, más la copia en la nube.
- Una hoja impresa con los cinco comandos y la secuencia de la demo, para no estar buscando en la laptop.

**Diez minutos antes**

- Proyector en 16:9 y comprobar que el texto crema no se lava (si se lava, subir contraste del proyector, no cambiar el mazo).
- Fuente del proyector al máximo legible desde la última fila: pedir a alguien que se siente atrás y lea un título.
- Cerrar notificaciones y el cliente de mensajería.
- Terminal con tipografía grande y `kubectl get all -n lab` listo para demostrar al final.

**Para la versión en línea**

- Compartir solo la ventana de la presentación, no la pantalla completa.
- Terminal en tipografía 18 o más; el grupo ve una ventana, no mi monitor.
- Decir los comandos mientras los tecleo: quien va por audio no ve la terminal.

## Después de exponer

Anotar tres cosas en caliente, mientras se recuerdan: dónde se me fue el tiempo, qué pregunta no supe contestar y qué diapositiva quedó sobrando. Con eso, la segunda versión de la clase se arma en veinte minutos en lugar de rehacerla.

El mazo y su guion están en `/lectura/helm-clase-magistral/`; el artículo que acompaña la clase, en `/blog/que-hace-helm-si-ya-existe-kubernetes/`.
