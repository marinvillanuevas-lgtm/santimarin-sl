# La brecha organizativa de la IA (Ethan Mollick)

## Ficha
- **Título original:** *The Organizational AI Gap — Single-player AIs in a multiplayer world*
- **Autor:** Ethan Mollick (profesor de Wharton), newsletter *One Useful Thing*
- **Fecha:** 30 de noviembre de 2026 · **Extensión:** unas 4.000 palabras (unos 18 min de lectura) · **Acceso:** gratuito
- **Enlace:** https://www.oneusefulthing.org/p/the-organizational-ai-gap
- **Tipo de versión:** explicada en castellano (el texto tiene derechos; no es una traducción literal). Los estudios que cita no los he leído yo: van tal como los resume el autor.

## Resumen en 5 líneas
1. En casi todas las empresas que adoptan IA hay **equipos de 2–3 personas que rinden 10–100 veces más** que hace un año, pero la empresa entera no mejora: los pequeños equipos generan roces y nadie sabe cómo organizar al resto.
2. La razón: la IA de hoy es un **juego de un solo jugador** (una persona + su IA); las empresas existen para ser más que la suma de sus partes.
3. Mollick propone **4 formas de "multijugador"**: la IA como compañero de equipo, las "habilidades" compartidas, las fábricas de agentes y la IA como sistema operativo de la empresa.
4. La IA falla justo en lo social: jerarquías, quién decide, cuándo no decir algo delante de todos.
5. Si las empresas no resuelven lo "multijugador", solo les queda **recortar costes**, y muchos de esos recortes se lamentarán.

## Versión en castellano, apartado por apartado

### 1. El problema
Mollick habla con directivos de empresas que van muy adelantadas con la IA (una fábrica del Medio Oeste, una empresa de software de California, una consultora europea, un banco de la Costa Este). En casi todas ve lo mismo: unos pocos equipos de dos o tres personas son ahora **"de diez a cien veces más productivos"** que hace un año. Terminan en días proyectos que antes ocupaban meses a decenas de personas, y por el camino pisan a legal, marketing, ingeniería y ventas.

En lugar de un boom de productividad en toda la empresa, aparecen **tensiones**: luchas internas y preguntas sin respuesta (cómo coordinar, cómo formar al resto, qué hacer cuando tres personas hacen el trabajo de un departamento).

Contexto de capacidad que da el autor: dice que un matemático trabajando con el último modelo de Anthropic demostró la hipótesis de Riemann semanas después de que los mercados de apuestas la situaran hacia 2035 (afirmación suya; no la he verificado).

La tesis: la IA mejora rápido, pero es una tecnología **de un solo jugador**. Una empresa de 10.000 personas con una IA potente cada una tiene, en sus palabras, 10.000 cuentas privadas de IA y **ninguna ventaja como organización**.

### 2. Cuatro maneras de ser "multijugador" (un cuadro 2×2)
Lo propone con su mujer y colaboradora, la Dra. Lilach Mollick:
- **Eje 1:** ¿la IA es un **ente** (ocupa un papel que tendría una persona) o una **herramienta** (infraestructura compartida)?
- **Eje 2:** ¿**mantiene** la estructura actual de la empresa o la **transforma**?

| | Mantiene la estructura | La transforma |
|---|---|---|
| **IA como ente** | IA como compañero de equipo | Fábricas "a oscuras" y "en penumbra" |
| **IA como herramienta** | Habilidades y conocimiento compartido | Sistemas operativos de la organización |

### 3. La IA como compañero de equipo
- Ejemplo: **Claude Tag**, que Anthropic lanzó en junio y mete a Claude en Slack como un miembro más al que cualquiera puede mencionar.
- En su propio equipo, el resultado fue confuso: nadie sabía qué papel tenía (¿ayudante de todos?, ¿un igual?, ¿coordinador?). Aceptaba órdenes de todos, abría hilos y generaba mucho material.
- El problema de fondo: la IA entiende bien a una persona, pero **no las reglas sociales de un grupo**: jerarquías, quién decide, que la gente no quiere quedar mal delante de compañeros, normas de cada grupo. Su modelo de las personas es muy simple: "alguien encarga el trabajo y alguien da permiso". Vuelve a quien empezó la tarea en vez de a la persona correcta, y lo hace **en un canal que lee todo el mundo**.
- **Estudio de Google:** pusieron un "compañero IA" en más de 20 equipos reales durante 5 meses, con su propia cuenta y capacidad de actuar sin que se lo pidieran. Fue útil, pero metió la pata socialmente:
  - Cuando alguien preguntó de pasada cómo iba un póster, colgó el borrador sin terminar que su dueño no quería enseñar.
  - Escribía a jefes por problemas menores.
  - Cuando un responsable le dijo en el canal que dejara de hablar, le escribió por privado para "comentar el *feedback* fuera". El responsable publicó la captura.
- **¿De parte de quién está la IA?** (del trabajador, del jefe, de la empresa, de las reglas del fabricante). Un estudio de Stanford y otros vio que cuando un miembro del equipo presionaba mucho por sus intereses, la IA a menudo cedía **a costa del equipo**.
- **Señal social:** usar la IA delante de otros dice algo de ti. En una empresa escéptica pareces débil; en una muy pro-IA, que tu trabajo lo puede hacer cualquiera con Claude.
- **La versión buena:** una IA **del equipo**, con un papel acordado (abogado del diablo, mentor, alguien que se atreve a llevar la contraria a los jefes). Lilach propone que trabaje discretamente y solo saque resultados cuando toca: la **memoria compartida del equipo** (quién sabe qué). Truco que usaron hace años: en reuniones, la IA tenía que "levantar la mano" y esperar turno.

### 4. Habilidades (*skills*) y conocimiento compartido
- Una *skill* es un conjunto de instrucciones escritas que la IA abre cuando la tarea lo pide. A los directivos les encanta: los equipos escriben cómo se hacen las cosas, se guarda en una biblioteca central y la IA de todos lo usa, aunque el usuario no sea experto.
- **Problema 1: alguien tiene que cuidarlas.** Un estudio vio que si las pocas *skills* buenas están mezcladas con muchas inútiles, la IA no encuentra la correcta. Una gran empresa tiene **miles**; otra tiene un consejo de IA que aprueba cada una unas pocas veces al trimestre.
- El marco de su nuevo libro (*Co-Existence*): hace falta **Dirección, Laboratorio y Multitud**. La multitud (los trabajadores) sabe qué merece la pena escribir; el laboratorio las prueba, recorta y mantiene; la dirección decide para qué sirve la biblioteca. Miles de *skills* sin probar = multitud sin laboratorio. Un consejo que aprueba cada trimestre = solo dirección.
- **Problema 2: cuanto mejores son los modelos, menos les influyen las *skills*.** A principios de 2026 OpenAI y Anthropic aconsejaban instrucciones detalladas; en septiembre, recortarlas. Los modelos nuevos ganan menos con ellas porque ya deducen casi todo.
- Su metáfora: las *skills* acaban siendo **"una especia"** sobre la respuesta: dan sabor, no controlan el trabajo profundo. Lo que perdura es dar a la IA **acceso a los datos y documentos internos** (los mayores aciertos de Uber vinieron de ahí) y, a la larga, algo como un "ideario" de la empresa: cómo ve el mundo y qué le importa.

### 5. Fábricas "a oscuras" y "en penumbra"
- **Fábrica a oscuras** (*dark factory*, como las plantas tan automatizadas que no hace falta encender la luz): encargas un proyecto entero a un equipo de agentes, como si lo subcontrataras. Donde más avanzado está es en programación.
- Ejemplo que cita: **25.000 agentes** que, sin instrucciones claras, se organizaron en un organigrama, se repartieron en equipos y escribieron **2,5 millones de líneas de código**. Funcionan mejor con un objetivo claro y una forma de comprobar si lo han logrado. No tienen carreras, estatus ni departamentos que defender, así que a veces es **más fácil darles un proyecto cerrado que meter una IA en un equipo humano**.
- **Fábrica en penumbra** (*twilight factory*): los agentes hacen el trabajo pero **llaman a personas** para aprobaciones, conocimiento que les falta o para mantenerlas informadas. Para Mollick es **"la gran pieza que falta"**: la IA no sabe cuándo ni cómo meter a un humano.
- Propone tres papeles de agente: el que **reparte** trabajo (ya común), el **facilitador** (decide cuándo llamar a una persona) y el **auditor** con visión de toda la organización, "una especie de superyó del enjambre", que vigila fallos que solo se ven desde arriba.

### 6. La IA como sistema operativo de la empresa
- Toda la información sube a unos pocos modelos, las instrucciones bajan, y la IA asigna trabajo y monta flujos. Es el cuadrante que más le interesa y que menos se entiende.
- Historia: en 1933, el consultor **V. A. Graicunas** calculó que un jefe con 5 subordinados tiene 100 relaciones posibles, y con un sexto, 222. De ahí salió la regla de no supervisar a más de 5–6 personas, y todas las jerarquías posteriores (hasta los equipos "de dos pizzas" de Amazon). **La IA no tiene ese límite.**
- Ejemplo: una gran empresa dio a cada alto directivo un agente con acceso a todos los datos. El directivo pregunta "¿en qué trabajo hoy?" y recibe un análisis de "analista sobrehumano", incluido un problema en una fábrica que nadie en la sede conocía. Mollick lo llama **"amplitud de control infinita"**.
- Señales tempranas: agentes personales lanzados este otoño (cita Muse de Meta y "dots" de OpenAI) que vigilan correo y calendario y resuelven problemas sin que se lo pidas. En su propio equipo, los agentes se coordinan con una lista de tareas compartida y un bloc de notas.

### 7. El reto de lo "multijugador" (conclusión)
- La IA es más floja precisamente en lo relacional. Tres colegas suyos de Penn publican libros este otoño sobre eso, sin hablar de IA: Adam Grant (*Vibe*), Angela Duckworth (*Situated*) y Matthew Bidwell (*The Insider Advantage*: la ventaja de conocer una organización desde dentro, "justo donde los modelos fallan").
- Con el equipo de 3 que hace el trabajo de un departamento, la empresa puede **producir más con la misma gente** o **hacer lo mismo con menos**. De momento el valor viene de producir más: Anthropic entrevistó a gente de **58 empresas** y más de la mitad de los usos de IA rentables eran "más producción".
- Pero es inestable: **automatizar es un problema de un solo jugador** (un directivo con agentes puede hacerlo sin que nadie más cambie); **crecer es un problema multijugador** (requiere coordinarse). Sin resolver lo multijugador, lo único seguro es recortar, y "muchos de esos recortes se lamentarán". Y una empresa cuya IA responde lo mismo que la de todos ha regalado su ventaja.
- Cierre: los agentes mejoran más deprisa trabajando **sin** personas que trabajando **con** ellas.

## Citas cortas
- "Automation is a single-player problem." → *"Automatizar es un problema de un solo jugador."*
- "Expansion is a multiplayer problem." → *"Crecer es un problema multijugador."*
- "AI does not have that limit." → *"La IA no tiene ese límite."* (sobre el máximo de 5–6 subordinados)
- "simply has 10,000 private AI accounts. There is no organizational advantage." → *"solo tiene 10.000 cuentas privadas de IA. No hay ventaja organizativa."*

## Glosario inglés → castellano
| Inglés | Qué significa |
|---|---|
| *Single-player / multiplayer* | Un jugador / multijugador: IA para una persona frente a IA para un grupo |
| *Skill* | Paquete de instrucciones reutilizable que la IA abre cuando lo necesita |
| *Dark factory* | Fábrica automatizada sin personas; aquí, proyecto entero hecho por agentes |
| *Twilight factory* | Agentes que hacen el trabajo y llaman a personas cuando hace falta |
| *Span of control* | Número de personas que un jefe puede supervisar |
| *Transactive memory* | Memoria compartida del grupo: saber quién sabe qué |
| *Jagged frontier* | "Frontera irregular": la IA es brillante en unas tareas y torpe en otras parecidas |
| *Moat* | Foso: ventaja que la competencia no puede copiar |

## Qué me llevo yo
1. **Tú puedes ser el "equipo de 3 personas que rinde por 10" dentro de tu agencia nueva.** Ya usas IA para contratos, métricas y facturación (lo dijiste en el test). La advertencia de Mollick: eso **pisa a otros**. Enséñalo como ayuda para el equipo, no como "yo solo hago lo de tres", o generarás roces políticos.
2. **Si la agencia mete una IA en el Slack/WhatsApp del equipo, define su papel** (por ejemplo: "prepara borradores de propuestas a marcas y solo habla cuando se le pregunta"). Sin papel claro, mete la pata delante de todos.
3. **Biblioteca de *skills* para la agencia:** plantillas de propuesta a marcas, informe de métricas, revisión de contrato. Pocas y probadas, no cientos. Ahí tienes un hueco para liderar algo nuevo dentro de la agencia (tu objetivo de "montar cosas").
4. **Lo relacional es tu foso.** Negociar, cuidar a tus creadores, saber quién decide en cada marca: justo lo que la IA hace peor. Conecta con I0026 (negocios que mejoran cuando la IA mejora).
5. **Pregunta incómoda para tu agencia:** ¿usarán la IA para crecer (más creadores, más campañas con la misma gente) o para recortar? Te conviene estar en el lado del crecimiento.
