# Radar de Talentos

Tu herramienta para descubrir y seguir a creadores de contenido de España. Todo funciona en tu ordenador: los datos se guardan en `datos\radar.db` y nadie más tiene acceso a ellos.

## Cómo arrancarla

- **Arranca solo.** Al encender el ordenador e iniciar sesión, Windows enciende el panel sin abrir ninguna ventana (tarea «Radar de Talentos - Panel», que crea `Programar_tareas.bat`). Solo tienes que abrir http://localhost:8765 en el navegador; puedes tenerlo en favoritos.
- **`Iniciar.bat`** (doble clic): por si algún día no arranca solo. Abre el panel en el navegador; deja la ventana negra abierta mientras lo uses.
- **`Iniciar_demo.bat`**: abre el panel con **datos inventados**, para ver cómo funciona sin clave de API.

La primera vez que lo abras te pedirá la clave de la API de YouTube.

## Conseguir la clave de YouTube (gratis, unos 5 minutos)

1. Entra en https://console.cloud.google.com/ con tu cuenta de Google.
2. Arriba a la izquierda, crea un **proyecto nuevo** (por ejemplo, «Radar Talentos»).
3. En el buscador de arriba escribe **YouTube Data API v3**, ábrela y pulsa **Habilitar**.
4. Ve a **APIs y servicios → Credenciales → Crear credenciales → Clave de API**.
5. Copia la clave (empieza por `AIza…`) y pégala en la pestaña **Ajustes** del panel.
6. Pulsa **↻ Actualizar datos**. La primera recogida tarda unos minutos.

> La clave se guarda en `config.json`. No compartas ese archivo con nadie.

## Qué hace cada pestaña

| Pestaña | Para qué sirve |
|---|---|
| 📬 **Esta semana** | **Es la portada.** Te dice qué ha pasado, y cada aviso explica el porqué: cómo va tu cartera (lo que sube y lo que baja), los creadores que están despegando y los nuevos que han entrado en el radar. |
| ▶️ **YouTube España** | Ranking de creadores con su *Puntuación Revelación*, los que más crecen, el mapa de oportunidades y los vídeos que rinden muy por encima de lo normal en su canal. |
| 🌍 **Tendencias mundiales** | Lo que es tendencia en EE. UU., Brasil, México, Japón y otros países, más los creadores que triunfan en varios países a la vez. Sirve de inspiración. |
| 💼 **Mi cartera** | Tus creadores por fases: En observación → Contactado → En negociación → Representado / Descartado, con notas. |
| ⚙️ **Ajustes** | La clave de la API, las búsquedas que se usan para descubrir creadores y la opción de añadir un canal a mano. |

## Las métricas

- **Crec. 7 días**: cuánto han crecido sus suscriptores en una semana, en %.
- **Visitas/subs**: visitas medianas por vídeo ÷ suscriptores. Si es alto, YouTube le está enseñando a gente que no le sigue: es señal de que va a explotar.
- **Engagement**: (me gusta + comentarios) ÷ visitas.
- **Vídeos van a más (×1,8)**: visitas de sus 4 últimos vídeos largos comparadas con las de los 8 anteriores.
  - Por encima de ×1,3 (en verde): está despegando.
  - Por debajo de ×0,7 (en rojo): va a menos.
  - Funciona desde el primer día.
- **Puntuación (0-100)**: combina crecimiento (25 %), **comunidad (20 %)**, vídeos que van a más (15 %), visitas/subs (15 %), picos virales (10 %), constancia (10 %) y engagement (5 %).
  - **Cada canal se compara con los de su tamaño**: 🌱 Micro (1K-10K), 🌿 Pequeños (10K-100K), 🌳 Medianos (100K-500K) y 🏔️ Grandes (+500K). Usa los botones de encima del ranking para ver cada grupo.
  - Solo puntúan los canales con **al menos 1.000 suscriptores y 5 vídeos**. Por debajo hay demasiado ruido.
- **×3,5 en un vídeo**: ese vídeo tiene 3,5 veces más visitas que lo normal en su canal.

## 💬 Comunidad (análisis de comentarios)

Si hay comentarios, hay una comunidad detrás.

### ▶️ YouTube

Una vez por semana, el panel lee los comentarios de los **2 últimos vídeos** de cada creador de YouTube. Gasta 2 unidades por creador y como mucho 600 al día, dentro de la cuota gratuita. Cada comentario se clasifica así:

| Tipo | Ejemplos |
|---|---|
| 💜 **Apoyo** | «sigue así», «te mereces más», «desde el principio», «eres un crack», «gracias por compartir» |
| 😂 **Positivo** | risas, «me encanta», «brutal», «qué bonito», 🔥 |
| 👎 **Negativo** | «aburrido», «cringe», «clickbait», «antes eras mejor» |
| 💤 **Genérico** | «primero», solo emojis («❤❤❤»): no es malo, pero no dice nada |
| 🤖 **Bot o spam** | enlaces, «mira mi canal», cripto o WhatsApp, **el mismo texto pegado por varias cuentas**, nombres de cuentas de contactos |

Con eso calcula la **nota de Comunidad (0-100)**:
- % de comentarios positivos y de apoyo, de gente real;
- % de bots, que restan;
- comentarios por cada 1.000 visitas;
- **fieles**: gente que comenta en varios de sus vídeos, también de semanas anteriores;
- **si el creador responde a su gente**;
- los comentarios negativos restan.

Con pocos comentarios la nota se queda cerca de 40, porque no da para juzgar.

**Dónde lo ves:**
- La columna **💬 Comunidad** del ranking. Pasa el ratón por encima para ver el detalle.
- El bloque **«Su comunidad»** de la ficha, con los comentarios de apoyo más votados.
- Los avisos de «Esta semana»: comunidad muy fuerte, ⚠️ muchos bots o muchos comentarios negativos.

### 🟣 Twitch: se escucha el chat (gratis)

Cada vez que se mira quién está en directo (cada 20 minutos, de 16:00 a 02:00), el panel escucha **3 minutos el chat** de hasta 25 creadores de España que estén emitiendo.
- Da prioridad a tu cartera y a los pequeños y medianos (de 10 a 1.500 espectadores, más o menos).
- Se conecta de forma **anónima y solo de lectura**: como un espectador sin cuenta. No escribe nada y no necesita usuario.

Además de clasificar los mensajes igual que en YouTube, mide:
- **Gente que habla por cada 100 espectadores.**
  - **⚠️ Si tiene muchos espectadores y casi nadie habla** en al menos 2 directos distintos, te avisa: **posibles espectadores falsos (viewbots)**. Es un truco frecuente para parecer más grande.
- **% de suscriptores** entre los que hablan: gente que paga por apoyarle.
- **Fieles:** gente que vuelve a hablar en directos de días distintos.
- **Chat compartido:** si varios streamers emiten juntos, cada mensaje cuenta solo en el canal de quien lo escribe.
- Los bots de moderación (Nightbot, StreamElements…) no cuentan: son herramientas, no público.

### 🎵 TikTok: comentarios con Apify (crédito gratuito)

**Cada 2 semanas** se leen los comentarios de los 2 últimos vídeos de tu cartera y de las mejores cuentas de TikTok de España.
- Primera lectura: 80 comentarios por **0,10 $**. Con lo que queda del mes da para unas 8 cuentas cada vez.
- Entra dentro del máximo mensual de Apify de Ajustes (4,50 $).

Para todas las cuentas de TikTok e Instagram se calcula además, gratis, la **Conversación**: comentarios por cada 1.000 visitas en TikTok y comentarios por publicación en Instagram.

La nota de Comunidad pesa un **20 %** en la Puntuación Revelación. Si muchos comentan en otro idioma, te lo marca: puede que su público no sea de España.

> **Privacidad:** de quien comenta no se guarda el nombre, solo una huella anónima para saber si vuelve. Se borra a los 90 días. De los textos solo se guardan unos pocos ejemplos cortos. Todo se calcula en tu ordenador.

## Avisos de «Esta semana»

**🚀 Despegando** (solo creadores con cara y de menos de 500.000 suscriptores). Sale si cumple alguna de estas:
- **YouTube:**
  - Ha ganado un +3 % de suscriptores en 7 días o más.
  - Sus últimos vídeos hacen ×1,5 o más que los anteriores.
  - Tiene un vídeo que va ×4 o más sobre lo normal.
  - Sus vídeos tienen más visitas que suscriptores (solo en Micro y Pequeños).
- **Twitch:**
  - Tiene un +20 % de espectadores o un +3 % de seguidores.
  - Sus clips de la semana suman muchas visitas.
  - Ha tenido un pico de espectadores 3 veces por encima de su media.

**📉 En tu cartera** también te avisa de lo que baja:
- Pierde suscriptores o espectadores.
- Sus últimos vídeos van a menos.
- Lleva 30 días sin subir vídeos o no ha emitido en toda la semana.

## Resumen semanal por correo

Cada **lunes a las 10:00** tu ordenador te envía por correo lo mismo que la pestaña «Esta semana»: tu cartera, quién despega y los nuevos. Sale de tu propio Gmail y no pasa por ningún servicio externo.

**Para activarlo (una sola vez):**
1. Tu cuenta de Google necesita tener activada la **verificación en dos pasos**.
2. Entra en https://myaccount.google.com/apppasswords, escribe «Radar Talentos» y pulsa **Crear**. Google te da una **contraseña de aplicación** de 16 letras.
3. En **Ajustes → Resumen semanal por correo**:
   - Pon tu correo en los dos campos (enviar a y enviar desde).
   - Pega la contraseña de aplicación. **Nunca tu contraseña normal.**
   - Marca **Enviarme el resumen cada lunes**.
4. Pulsa **Guardar y enviarme una prueba ahora** para comprobar que llega.

> La contraseña de aplicación se guarda en `config.json`, como las demás claves. No compartas ese archivo. Si algún día quieres cortar el acceso, bórrala en la misma página de Google.

La tarea de Windows «Radar de Talentos - Resumen semanal» se crea con **`Programar_tareas.bat`**. Si el PC está en reposo y enchufado, lo despierta. Si está apagado, envía el correo en cuanto lo enciendas.

## ¿Ya tiene agencia?

El panel lee la descripción de cada canal o streamer:
- **🏷️ Agencia**: menciona *management*, *representado por* o una agencia de representación, o tiene un correo de agencia (por ejemplo, `nombre@l3tcraft-agency.com`). Pasa el ratón por encima para ver de dónde lo saca. Para ocultarlos, marca **Ocultar los que ya tienen agencia**.
- **✉️**: tiene un correo de contacto en la descripción. Lo verás completo en su ficha, listo para escribirle.

No es infalible: muchos creadores con agencia no lo ponen en la descripción. Si alguien no tiene la etiqueta, no quiere decir que esté libre.

## Solo creadores con cara

En YouTube España y Twitch España, el panel enseña por defecto **solo personas que dan la cara**. A cada canal le pone un tipo:

- 👤 Creador
- ✂️ Clips
- 📱 Solo shorts
- 🤖 Sin cara
- 🏢 Medio/marca
- 🎭 VTuber
- 📦 Otro

**Cómo decide el tipo**
- Mira el nombre, la descripción, los títulos y la duración de los vídeos.
- **Mira si sale una cara** en las miniaturas de sus últimos 6 vídeos (en Twitch, en su foto y en sus clips). El resultado aparece como **📷 X/6**.
- Las caras las busca el modelo **YuNet** de OpenCV, que está en la carpeta `modelos`. Funciona en tu ordenador y vuelve a revisar cada canal cada 14 días.

**Si el panel se equivoca:** pulsa **👤** (sí es creador) o **✕** (no lo es) en la tabla, o cambia el «Tipo» en la ficha del canal. Lo que marques tú siempre manda.

Tendencias mundiales lo sigue enseñando todo, shorts incluidos.

**Cuentas que se descartan por su @.** En los @ las palabras van pegadas, así que el panel busca dentro del nombre. Si contiene *clips*, *edit*, *recopila*, *fanpage*, *news*, *noticias* o *facts*, se descarta en las 4 plataformas (por ejemplo *dang3rclips*, *mundonoticiastv* o *rickyedit*).

**En TikTok e Instagram se aplican los mismos criterios:**
- Si su YouTube o Twitch es un medio, una cuenta de clips o un canal sin cara, su TikTok e Instagram también. Que en YouTube sea «solo shorts» no cuenta en contra: en TikTok es lo normal.
- Fuera las cuentas de noticias o política y las que suben momentos de otros streamers (Auron, Ibai, IlloJuan…), aunque las detecte por el contenido de sus publicaciones.
- **Las cuentas descubiertas solo en TikTok salen como «🔎 Por revisar»** hasta que se vea su cara en varias publicaciones y en su foto de perfil. Eso pasa en la siguiente lectura semanal.
- En esta pestaña, por defecto solo salen las que **seguro son de España**. Marca «Incluir ¿país?» para ver también las dudosas.
- **⚠️ Enlace por revisar:** el @ salió de su descripción, pero el nombre no se parece al de su YouTube o Twitch. Compruébalo antes de fiarte.

## Importante

- **El crecimiento aparece a partir del segundo día.** La herramienta guarda una foto diaria y compara. Cuantos más días la uses, mejores serán los datos.
- **Se actualiza sola** cuando abres el panel si han pasado más de 20 horas. Para que recoja datos aunque no lo abras, programa `Recoger_datos.bat` en el *Programador de tareas* de Windows una vez al día.
- **País**: muchos youtubers españoles no indican su país. Salen con la etiqueta «¿país?». Desde su ficha puedes marcar «Es de España» o «No es de España».
- YouTube redondea los suscriptores (por ejemplo, 12.300), así que en canales pequeños el crecimiento va a saltos.
- **Cuota gratuita**: 10.000 unidades al día. El panel lleva la cuenta y **nunca pasa de 8.500**. Si un día va justo, hace menos búsquedas. Una recogida normal gasta unas 4.000-5.500. La cuota se renueva sobre las 9:00 (hora de España).

## Cómo descubre creadores nuevos

1. **Tendencias de España**: los vídeos más vistos del día. Aquí salen sobre todo canales que ya son grandes.
2. **Tus búsquedas** (las de Ajustes).
3. **Búsquedas que van rotando**: cada día lanza 24 búsquedas distintas de una lista de unas 60 («storytime», «vlog Sevilla», «gta rp españa», «sketch comedia»…).
   - Solo busca vídeos largos y los ordena por relevancia, no por visitas. Así aparecen creadores pequeños.
   - La lista está en `config.json` (`busquedas_rotativas`) y puedes cambiarla.
4. **Colaboraciones**: cuando un creador que ya sigues menciona a alguien con su @ en el título o la descripción de un vídeo, el panel lo busca y lo añade.
   - Primero busca a los más mencionados.
   - Ignora los @ de Instagram, TikTok y patrocinadores.
5. **Twitch → YouTube**: busca en YouTube el mismo @ que el streamer usa en Twitch.
   - Si el nombre coincide, los enlaza: en la ficha aparece un botón **🟣 Su Twitch** o **▶️ Su YouTube**.
   - Si su YouTube dice que es de España, el streamer queda marcado como español.

En la ficha de cada canal, el bloque **🤝 Colaboraciones** muestra a quién menciona y quién le menciona. En «descubierto vía…» verás de dónde salió.

## Twitch

1. En **Ajustes → Claves de Twitch**, pega el *Client ID* y el *Client Secret* y pulsa **Guardar y comprobar**.
2. Opcional: pulsa **Conectar cuenta de Twitch** para ver también los seguidores. Es solo de lectura y no publica nada.
3. **País automático.** Twitch solo dice el idioma, así que el panel deduce el país con pistas (archivo `pais.py`):
   - Su canal de YouTube enlazado.
   - Las etiquetas del directo («España», «Castellano» / «México», «Argentina»…).
   - Banderas y ciudades que aparecen en su descripción, en los títulos de sus directos y en los de sus clips.
   - Su forma de hablar: «vosotros», «os cuento», «tío», «mola» frente a «ustedes», «wey», «che», «parce».
   - El horario: cuando haya varios días de datos, si emite casi siempre de madrugada (hora española) cuenta como pista de Latinoamérica.

   Los de Latinoamérica desaparecen solos del radar. Pasa el ratón por la etiqueta **ES** / **¿país?** para ver el motivo, y si se equivoca, corrígelo con **ES** / **✕**. Cuantos más días de datos haya, a más streamers sabrá ubicar.
4. **Ficha única.** Si un streamer tiene también canal de YouTube, en las tablas sale el icono 🟣 / ▶️. En su ficha aparece el bloque **«También en YouTube»** (o **«También en Twitch»**) con sus números en la otra plataforma y su audiencia sumada.

**Cómo se recogen los datos de Twitch**
- **Espectadores en directo:** se toma una foto cada 20 minutos de quién está emitiendo en español.
  - Mientras el panel está abierto, lo hace él solo.
  - Para que lo haga también con el panel cerrado o el PC en reposo, haz doble clic en **`Programar_tareas.bat`**. Crea dos tareas en Windows: una que mira los directos de 16:00 a 02:00 y otra de recogida diaria.
  - Para borrarlas, usa **`Quitar_tareas.bat`**.
  - Si el PC está en reposo y **enchufado**, Windows lo despierta para recoger los datos. Si está apagado, esos ratos simplemente no se registran.
- **Una vez al día:** horas emitidas, clips de la semana y seguidores.

## TikTok e Instagram (pestaña 📱)

**1. Gratis y automático.** El panel saca los @ de TikTok e Instagram de las descripciones de los canales de YouTube y Twitch, y de los enlaces que ponen en sus vídeos. En la ficha de cada creador verás el bloque **📱 Sus redes**.

**2. Con Apify (gratis).** Lee los números una vez por semana:
- Los perfiles de TikTok (sus 6 últimos vídeos) y de Instagram (sus 12 últimas publicaciones):
  - primero los de tu cartera;
  - después los de los mejores creadores del radar.
- Unos cuantos **hashtags españoles de TikTok** (cambian cada semana), para descubrir a quien **solo** está en TikTok.
  - Para saber si es de España se fija en el país desde el que publica y en su forma de hablar, igual que en Twitch.
- Con eso calcula lo mismo que en YouTube:
  - crecimiento de seguidores (a partir de la 2.ª semana);
  - si sus publicaciones van a más;
  - picos virales;
  - engagement;
  - una puntuación;
  - si sale una cara en sus portadas.

**Para activarlo:**
1. Crea una cuenta gratis en https://console.apify.com/sign-up. **No hace falta tarjeta: si te la pide, para.**
2. Copia tu **Personal API token** (Settings → API & Integrations).
3. Pégalo en **⚙️ Ajustes → TikTok e Instagram** y pulsa **Guardar y comprobar**.

**Coste: 0 €**
- El plan gratuito de Apify da 5 $ de crédito al mes. Cuando se acaba, **se para hasta el mes siguiente y no cobra nada**.
- El radar además se frena antes:
  - no pasa del máximo que pongas en Ajustes (4,50 $ por defecto, nunca más de 4,90 $);
  - reparte el crédito entre las semanas del mes;
  - cada ejecución lleva un tope de gasto que Apify respeta. Apify exige que ese tope sea de al menos 0,50 $, así que el radar solo lanza una ejecución si esos 0,50 $ caben en lo que te queda del mes.
- La primera lectura (33 TikTok + 56 Instagram + 5 hashtags) gastó **1,01 $**. Una lectura semanal normal gasta menos de 1 $.
- Los hashtags genéricos (#españa, #madrid…) traen sobre todo noticias y política. Por eso la lista por defecto usa hashtags de creadores (#humorespañol, #gamingespañol, #storytimeespañol…).

> ⚠️ **A tener en cuenta:** las normas de TikTok e Instagram no permiten leer sus webs con robots. Apify solo lee datos **públicos** de perfiles profesionales, y el radar solo guarda datos profesionales: seguidores, visitas, likes y el contacto que publican. Si alguien te pide que borres sus datos, márcalo con ✕ y avísame para borrarlos del todo.

## 📈 Gráfica de MrBeast (conectada con el Radar de Conocimiento)
Idea aprendida en el Radar de Conocimiento (I0001): Reed Duchscher fichó a MrBeast porque cruzaba el CTR y la retención de cada vídeo. Esas métricas son **privadas** (solo las ve el dueño del canal), así que el radar mide sus huellas públicas:
- **Constancia** (obligatoria): en cuántos de sus últimos vídeos largos supera claramente (×1,25) la mediana de sus 8 vídeos anteriores.
- **Arranque 48 h:** visitas en sus primeros 1-3 días ÷ suscriptores, pista del CTR. Se va llenando con los vídeos que se publiquen a partir del 1 de diciembre de 2026.
- **Vídeos largos:** visitas de sus vídeos de más de 8 minutos ÷ suscriptores, pista de la retención.

Cada señal se compara con los canales de su tamaño. **📈 = la cumple**: 75 puntos o más y supera su línea en al menos la mitad de sus vídeos.
Dónde verlo: columna «Gráfica MrBeast» y filtro «📈 Solo los que cumplen la gráfica de MrBeast» en YouTube España, o directamente en http://localhost:8765/#radar/grafica. En la ficha de cada canal hay una tarjeta con el detalle.
Cada día, tras la recogida, `puente.py` deja la lista en el Radar de Conocimiento (`puente/radar_talentos.json`). Ahí aparece junto a la idea I0001 y la usan los agentes en sus entregas y en el plan.

## 💡 Posible negocio (pestaña nueva)
La idea viene del Radar de Conocimiento: Reed Duchscher, manager de MrBeast, dice que ser solo manager es mal negocio y que el dinero está en ser socio de lo que monta el creador. La **nota de negocio** (0-100) no mide si va a crecer (eso es la puntuación de talento), sino si **su comunidad compraría algo** y si **hay hueco** para montarlo contigo.
- **🛒 Piden producto (30 puntos):** «¿dónde lo compro?», «pásame el link», «saca merch», «¿qué marca es?».
- **🧠 Piden su consejo (15):** «¿qué me recomiendas?», «¿cuál compro?», «gracias a ti empecé…».
- **💸 Pagan en su chat (25, solo Twitch):** subs nuevas, renovaciones, subs regaladas y bits vistos en su chat, por hora y por cada 100 espectadores, más una estimación en € por hora. Es un mínimo, porque no todo el mundo anuncia su renovación.
- **📍 Presencial (5):** «ven a mi ciudad», «haz quedada».
- **💬 Comunidad (15) y 🔁 fieles (10):** salen del análisis de comentarios.
- **🎯 Nicho (10):** de qué va su contenido y qué producto le encaja. Más puntos si es un producto físico con público fiel, como cocina, fitness, belleza, coleccionismo, motor o campo.
- **🆓 Hueco (10):** si no tiene agencia ni tienda propia, es una hoja en blanco. Si ya tiene patrocinios, ojo: los excluirá de tu comisión.
- **⚠️ Menores:** si muchos comentarios dicen «tengo 12 años» o «en el cole», sale un aviso. No resta puntos, pero limita qué productos y marcas encajan.

Un comentario suelto no cuenta. Las señales se calibraron con 3.000 comentarios reales: lo normal es casi 0 %, y un 1 % pidiendo producto ya es muchísimo. Todo sale de los comentarios y el chat que el radar ya lee, así que no gasta cuota ni crédito extra. Solo se guardan recuentos y 2 ejemplos cortos. Se ve en la pestaña 💡 y en una tarjeta en la ficha de cada creador.

### Además (fase 3)
- **💶 Calculadora del trato**, en la ficha de cada creador. Calcula el **precio mínimo de una mención** con su CPM (idea I0013: el CPM es el suelo, no el techo) y compara qué te deja a ti cada forma de trabajar:
  - comisión clásica (15-20 %)
  - comisión escalonada (menos % sobre lo suyo, más sobre lo que traes tú)
  - reparto de ingresos de un producto
  - ser socio del producto

  Todos los números se pueden cambiar. **Las tarifas son suelos conservadores, no oficiales**, porque no hay datos públicos fiables de lo que pagan las marcas en España. Cámbialas en `config.json` («tarifas») según las ofertas reales que te lleguen.
- **🕸️ Creadores «nodo»:** los que más colaboran con otros creadores del radar (no cuentan sus propios canales, ni partidos o medios). Es el perfil para montar un formato, un torneo o una liga. Aparecen en la pestaña 💡 y en su ficha.
- **📈 Tendencias por nicho:** cuántos creadores hay en cada tema, cuánto crecen esta semana, cuánto piden producto y cuántos están libres. Gana precisión cada semana, porque necesita historial.
- **💼 Mi cartera:**
  - **Carga de trabajo:** representados frente al máximo de una persona. En Night, un manager y un ayudante llevan 5-7 creadores; se cambia en `config.json` («pod_max»).
  - En cada creador, **«💡 Negocio posible»** con su estado: idea, hablado o en marcha.
- **Radar de Conocimiento:** cada día se envían allí los creadores con nota de negocio de 55 o más, y aparecen junto a la idea I0023.

## Próximas fases

- (Hecho el 2 de diciembre de 2026) Las páginas abren en menos de 1 segundo. El panel guarda los cálculos y los rehace solo cuando entran datos nuevos (en segundo plano, tras cada recogida o muestreo de Twitch). Si cambias una opción del panel, el recálculo tarda unos 5 segundos; cambiar la fase de la cartera o las notas se ve al instante. Las respuestas van comprimidas.
