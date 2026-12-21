# Plantilla de comunicación gerencial

Para venir de un área técnica y tener que presentar en un comité de negocio. No enseña a comunicar en general: enseña a llegar con una decisión pensada, en el tiempo que el comité tiene, en el lenguaje que el comité usa.

Son cuatro piezas: el memo, la rúbrica de cinco monedas, la hoja de stakeholders y el ensayo de 90 segundos. Se escriben antes de la junta, no durante.

## De dónde sale

El molde del memo no es mío: es la pirámide de Barbara Minto (*The Pyramid Principle*) —la respuesta primero, las razones agrupadas sin traslaparse, la apertura situación-complicación-pregunta-respuesta— más la rúbrica financiera de *Financial Intelligence* (Berman, Knight y Case). La lista de cinco monedas y la hoja de stakeholders son mi armado, no están así en ningún libro de la lista.

Lo que sigue es la versión de trabajo.

---

## 1. El memo de una página

Se escribe de arriba hacia abajo y no se lee en la junta: se manda antes.

```
TITULO (la decision, no el tema)
  "Autorizar X para evitar Y en el cierre de Q1"

1. PEDIDO (2 lineas maximo)
   Que decides, cuanto cuesta, para cuando, quien lo ejecuta.

2. SITUACION (1-2 lineas)
   Lo que el comite ya sabe y no esta en discusion.

3. COMPLICACION (1-2 lineas)
   Lo que cambio y obliga a decidir ahora. El reloj:
   que pasa si se espera.

4. POR QUE (3 razones, sin traslaparse)
   a) impacto financiero   -> cifra y supuesto
   b) impacto de negocio   -> que se degrada o se gana
   c) beneficio al cliente -> que percibe, que deja de sufrir

5. COSTO DE NO DECIDIR (1 linea)
   Numero, no adjetivo.

6. OPCIONES (max. 3, con costo y riesgo cada una)
   A / B / C - y cual recomiendo y por que.

7. ANEXO (para quien quiera el mecanismo)
   Arquitectura, cronologia, detalle tecnico. Nadie lo lee en la junta.
```

Regla: si el pedido no cabe en dos líneas, el tema todavía no está pensado; no le falta redacción.

---

## 2. La rúbrica de las cinco monedas

Todo punto que se lleva a comité cae en al menos una de estas cinco. Si no cae en ninguna, es detalle del anexo.

- **Ingreso** — ¿cuánto entra o deja de entrar? (suscriptores expuestos × ingreso por usuario × horas)
- **Costo** — ¿cuánto cuesta hacerlo o no hacerlo? (horas, licencias, equipo)
- **Riesgo** — ¿qué penaliza el contrato o el regulador? (acuerdos de servicio, multas, hallazgos)
- **Cliente** — ¿qué percibe o deja de percibir? (llamadas caídas, servicio degradado, quejas)
- **Tiempo** — ¿cuánto se adelanta o se retrasa? (semanas de ventana)

La lista no sale de un libro: sale de poner en fila lo que un comité pregunta de verdad. El antídoto es la frase: *si un punto no cae en ninguna moneda, es anexo*.

Cifras que hay que traer memorizadas, conseguidas con finanzas o con alguien de negocio —nunca inventadas:

1. costo o ingreso expuesto por sitio o por suscriptor;
2. exposición por hora de indisponibilidad;
3. costo de un recurso o de una ventana de cambio;
4. penalización por incumplir el acuerdo de servicio o por hallazgo.

Todo número dudoso va marcado «(verificar)», con el supuesto delante.

---

## 3. Hoja de stakeholders

Se llena antes de entrar, en cinco minutos.

```
Foro: ____________________            Fecha: __________

Quien decide:         __________  que necesita ver: ______________
Quien se opone:       __________  por que: _______________________
Quien influye:        __________  que le importa: _________________
Quien solo escucha:   __________

Moneda que abre la conversacion en este foro:
  [ ] costo   [ ] ingreso   [ ] riesgo   [ ] cliente   [ ] tiempo

Terminos tecnicos que hay que traducir esta vez: __________________
```

El mismo contenido se dice con distinto jefe de fila: en comité de costo abre finanzas; en operaciones, riesgo y servicio; en comercial, cliente y abandono.

---

## 4. El ensayo de 90 segundos

- **90 segundos**: la decisión, el pedido, una cifra y el costo de esperar. En voz alta y con cronómetro. Si no cabe, se recorta la explicación, no el dato.
- **3 minutos**: lo anterior más las tres razones con su cifra y las opciones.
- **Anexo**: todo el mecanismo, sin leerlo en voz alta.

Frase de cierre: *«Lo que pido es ____; si no se decide hoy, ____»*. Si no se puede completar de memoria, no está listo.

---

## 5. Checklist antes de entrar

- El título es una decisión, no un tema.
- El pedido cabe en dos líneas y dice quién lo ejecuta.
- Cada una de las tres razones tiene cifra o cliente detrás.
- Sé qué pierde el comité si no decide hoy.
- Tengo una recomendación, no solo tres opciones.
- El anexo existe y no lo pienso leer en voz alta.
- Encontré al menos un dato con quien valida los números.

---

## Ejemplo, con datos inventados

```
TITULO: Autorizar la migracion antes del cierre de Q1

1. PEDIDO: autorizar $X y 2 recursos por 6 semanas; ejecuta el equipo de core.

2. SITUACION: el servicio de voz opera dentro del contrato vigente.

3. COMPLICACION: el fabricante deja de dar soporte en marzo; si no se migra
   antes, la operacion queda sin respaldo de fabricante y sin ventana de
   reversa.

4. POR QUE:
   a) financiero: mantener el soporte fuera de contrato cuesta $Z al mes.
   b) negocio: un 12% del trafico quedaria sin redundancia.
   c) cliente: ante un fallo, miles de llamadas caidas en hora pico.

5. COSTO DE NO DECIDIR: $Z al mes y la ventana se cierra en marzo.

6. OPCIONES: A) migrar ya ($X, 6 semanas)  B) parchear ($X/2, 6 meses, mismo
   riesgo)  C) no hacer nada. Recomiendo A.

7. ANEXO: arquitectura, cronologia y detalle del retiro de soporte.
```

---

## Fuentes

- Barbara Minto, *The Pyramid Principle* — estructura, respuesta primero, apertura situacional.
- Karen Berman, Joe Knight y John Case, *Financial Intelligence* — hablar de dinero sin ser financiero.
- Jay Sullivan, *Simply Said* — conversación y presencia en junta.
- Bryan A. Garner, *The HBR Guide to Better Business Writing* — mecánica del memo.
- Chip y Dan Heath, *Made to Stick* — por qué el mensaje no pasa.
- Cole Nussbaumer Knaflic, *Storytelling with Data* — la lámina que decide.
