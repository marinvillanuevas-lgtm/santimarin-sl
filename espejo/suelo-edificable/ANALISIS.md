# Buscador de suelo edificable en España — Análisis previo

*Documento para decidir si seguimos con una demo. Fecha: 30/11/2026. Aún no se ha construido nada.*

> **Aviso importante:** esta herramienta dará **pistas**, no certezas. Antes de comprar un terreno siempre hará falta
> (1) un **informe o cédula urbanística** del ayuntamiento, (2) una **nota simple** del Registro de la Propiedad y
> (3) la revisión de un **arquitecto o abogado urbanista**. Lo que sí puede hacer la herramienta es ahorraros
> el 90 % del trabajo de búsqueda y deciros **dónde mirar primero**.

---

## 1. Resumen en 10 líneas

1. **Sí es posible** hacer una herramienta útil y gratuita, pero no "apretar un botón y ver toda España".
2. El dato base gratis y excelente es el **Catastro**: todas las parcelas de España, su tamaño, si están construidas o vacías.
3. Lo difícil es **el planeamiento** (qué se puede construir en cada parcela). Cada uno de los ~8.100 ayuntamientos tiene su plan, casi siempre en PDF y con nombres distintos.
4. Hay **dos atajos gratis**: el **SIU** del Ministerio (clasificación del suelo de toda España, aproximada) y el **Mapa Urbanístico de Cataluña** (muy bueno y descargable).
5. Las señales de "suelo que será edificable" salen sobre todo de los **boletines oficiales** (BOE, boletines autonómicos y provinciales).
6. Los precios de zona se pueden sacar **gratis** de estadísticas públicas (Notarios, Ministerio de Vivienda, Catastro).
7. **Los nombres de los propietarios NO** se pueden sacar del Catastro: están protegidos por ley.
8. **No** se deben "rascar" (copiar automáticamente) portales como Idealista o Fotocasa: sus condiciones lo prohíben.
9. Recomiendo empezar con un **piloto pequeño**: 3–5 municipios que conozcáis bien, y solo vivienda unifamiliar.
10. Coste en dinero: **0 €** si todo se hace con datos públicos y en vuestro PC. Lo único de pago sería opcional (notas simples, ~9 € cada una, solo para los terrenos que ya os interesen de verdad).

---

## 2. Conceptos básicos (sin tecnicismos)

### 2.1 Las tres clases de suelo

Piensa en un semáforo:

| Clase | Color | Qué significa | ¿Se puede construir ya? |
|---|---|---|---|
| **Urbano** | 🟢 Verde | Está dentro del pueblo o ciudad, con calles y servicios (o casi) | Normalmente sí, si es solar |
| **Urbanizable** | 🟡 Amarillo | El plan prevé que algún día sea ciudad, pero hoy es campo | No todavía: primero hay que urbanizarlo (calles, agua, luz) |
| **No urbanizable** (en algunas comunidades, **rústico**) | 🔴 Rojo | Campo, montaña, zonas protegidas | Casi nunca (salvo casos muy limitados) |

Dentro de cada color hay matices que importan mucho:

- **Urbano consolidado**: ya tiene todo. Es donde están los **solares**.
- **Urbano no consolidado**: está en la ciudad, pero falta algo (urbanizar una calle, ceder terreno al ayuntamiento, repartir cargas entre propietarios). Se puede construir, pero tarda.
- **Urbanizable sectorizado / delimitado** (el nombre cambia según la comunidad): ya tiene marcado un "sector" con límites. Necesita un **plan parcial** y obras de urbanización. Plazos: **3 a 10 años**.
- **Urbanizable no sectorizado / no delimitado**: solo una idea a largo plazo. Muy especulativo.
- **No urbanizable de protección**: protegido por medio ambiente, paisaje, agricultura… Prácticamente imposible.

> Cada comunidad usa su propia ley y nombres algo distintos (Madrid: Ley 9/2001; Comunidad Valenciana: TRLOTUP de 2021;
> Cataluña: Texto Refundido de 2010; Baleares: Ley 12/2017 "LUIB", que habla de suelo **rústico**; Murcia: Ley 13/2015).
> La idea de fondo es la misma. La ley estatal (Ley del Suelo de 2015) usa otra palabra: suelo **rural** y suelo **urbanizado**.

### 2.2 ¿Qué es un solar edificable?

Un **solar** es una parcela de suelo urbano que reúne **todo** esto:

- Da a una **calle pavimentada** con acera.
- Tiene **agua, alcantarillado, luz** (y normalmente alumbrado público) a pie de parcela.
- El ayuntamiento ha fijado por dónde va la fachada (**alineación**) y a qué altura está la calle (**rasante**).
- **No tiene pendiente** ninguna obligación de urbanizar o de ceder terreno.

Si es solar, se pide la **licencia de obra** y se construye. Es el tipo de oportunidad más segura y rápida.

### 2.3 Las "reglas del juego" de cada parcela (la ordenanza)

Aunque sea solar, el plan dice **qué y cuánto** se puede construir. Los datos clave:

| Dato | Qué es | Ejemplo |
|---|---|---|
| **Uso** | Qué se permite: residencial unifamiliar, plurifamiliar, terciario, industrial… | "Residencial unifamiliar aislada" |
| **Edificabilidad** | Metros cuadrados construibles por cada m² de parcela (m²t/m²s) | 0,5 → en 1.000 m² de parcela, 500 m² de casa |
| **Parcela mínima** | Tamaño mínimo para poder construir | 500 m² |
| **Ocupación** | % de la parcela que puede tapar el edificio | 30 % |
| **Altura** | Número máximo de plantas y metros | B+1 (baja + 1) |
| **Retranqueos** | Distancia mínima a linderos y calle | 3 m |
| **Densidad** | Viviendas máximas por hectárea o por parcela | 1 vivienda/parcela |

Para **unifamiliares** buscaréis ordenanzas tipo "vivienda unifamiliar aislada / pareada / adosada" o "ciudad jardín".
Para **edificios de más de 4 plantas** (futuro) buscaréis "manzana cerrada", "bloque abierto" o similares, con alturas B+4 o más.

---

## 3. Fuentes de datos públicas y gratuitas

### 3.1 Catastro (la base de todo) — ⭐⭐⭐⭐⭐

**Qué da gratis y sin restricciones** (datos "no protegidos"):
- La **forma y superficie** de cada parcela de España (salvo País Vasco y Navarra, que tienen catastro propio).
- La **referencia catastral** (el "DNI" de la parcela).
- Si es **urbana o rústica** *a efectos de impuestos*.
- Los **edificios** que hay: superficie construida, uso, año de construcción, número de plantas.
- Las parcelas **sin edificar** (aparecen como "suelo sin edificar" o sin construcciones).

**Cómo se obtiene:**
- Consultas una a una en la **Sede Electrónica del Catastro** (sedecatastro.gob.es).
- **Descarga masiva gratuita** de cartografía (parcelas y edificios) por municipio, en formato estándar europeo "INSPIRE". Sin registro.
- Descarga masiva de los datos alfanuméricos no protegidos: gratis, pero pide identificarse en la Sede (certificado digital o Cl@ve; esto lo haría la persona usuaria, no yo).
- Licencia: reutilización libre citando la fuente.

**Trampa importante:** que el Catastro diga "urbano" **no significa** que se pueda edificar. El Catastro clasifica para cobrar el IBI. Por ejemplo, un suelo urbanizable con sector aprobado ya paga como "urbano" aunque sea campo. **La palabra final la tiene el plan urbanístico, no el Catastro.**

**Truco muy útil:** cruzando parcelas urbanas + edificios, se encuentran automáticamente las **parcelas urbanas vacías**. Es el primer filtro de la herramienta.

### 3.2 SIU – Sistema de Información Urbana (Ministerio de Vivienda) — ⭐⭐⭐⭐

- Mapa de **toda España** con la clasificación del suelo **homogeneizada** (urbano / urbanizable / no urbanizable), aunque cada comunidad lo llame distinto.
- Información de qué plan está vigente en cada municipio y de cuándo es.
- Datos de áreas urbanas, vivienda, población.
- Se consulta en un visor web y tiene servicios de mapa reutilizables.

**Limitación:** es **aproximado** y no siempre está al día (depende de lo que manden comunidades y ayuntamientos). No tiene valor legal. Sirve como **segundo filtro** para toda España, no como verdad final. **No** trae la edificabilidad ni las ordenanzas detalladas.

### 3.3 Planeamiento de las comunidades autónomas (vuestras zonas prioritarias)

| Zona | Qué hay (gratis) | Calidad para automatizar |
|---|---|---|
| **Barcelona / Cataluña** | **Mapa Urbanístic de Catalunya (MUC)**: clasificación y calificación homogeneizada de todos los municipios, descargable. **RPUC** (Registro de Planeamiento): todos los documentos aprobados. En el área metropolitana, el geoportal de planeamiento del **AMB** (Plan General Metropolitano). | ⭐⭐⭐⭐⭐ La mejor de España |
| **Comunidad Valenciana** | **Visor GVA** e **Institut Cartogràfic Valencià**: capas de planeamiento. Consulta de planeamiento de la Generalitat con documentos por municipio. | ⭐⭐⭐⭐ |
| **Comunidad de Madrid** | Geoportal / **IDEM** de la Comunidad con planeamiento por municipios. **Geoportal del Ayuntamiento de Madrid** (visor del Plan General de 1997 y sus modificaciones). | ⭐⭐⭐ Buena en Madrid capital, irregular en el resto |
| **Islas Baleares** | **IDEIB** (Infraestructura de Datos Espaciales de Baleares): planeamiento municipal y planes territoriales insulares. | ⭐⭐⭐ Datos buenos, pero normativa muy restrictiva |
| **Murcia** | **SITMurcia** (Sistema de Información Territorial de la Región): planeamiento municipal. Visor del PGMO del Ayuntamiento de Murcia. | ⭐⭐⭐ |

### 3.4 Planeamiento de los ayuntamientos — ⭐⭐ (imprescindible, pero laborioso)

- Cada ayuntamiento publica su **Plan General** (PGOU, PGOM, NNSS…) con planos y **normas urbanísticas** (donde están las ordenanzas).
- Casi siempre son **PDFs** largos. Algunos ayuntamientos grandes tienen visor web.
- Para la herramienta: en el piloto, **una persona** (o yo con ayuda) lee las ordenanzas de cada municipio elegido y las pasa a una tabla sencilla (zona → uso, edificabilidad, parcela mínima, alturas). Se hace una vez por municipio y luego sirve para todas sus parcelas.
- Algunos municipios tienen un **Registro Municipal de Solares**: lista pública de solares que el dueño está obligado a edificar (y si no, puede acabar en venta forzosa). **Muy buena fuente de oportunidades.**

### 3.5 Boletines oficiales (para detectar el futuro) — ⭐⭐⭐⭐

Todo cambio de planeamiento se publica obligatoriamente:
- **BOE**: tiene **datos abiertos** y un sumario diario que se puede leer automáticamente, gratis y legal.
- **Boletines autonómicos**: BOCM (Madrid), DOGV (Valencia), BOIB (Baleares), DOGC (Cataluña), BORM (Murcia).
- **Boletines provinciales (BOP)**: aquí sale la mayoría de lo municipal (aprobaciones iniciales, información pública).
- **Tablones y sedes electrónicas** de los ayuntamientos.

### 3.6 Subastas y ventas públicas de suelo — ⭐⭐⭐⭐

- **Portal de Subastas del BOE** (subastas.boe.es): subastas judiciales, de Hacienda, Seguridad Social y notariales. Incluyen la referencia catastral, lo que permite cruzarlo con todo lo demás.
- **Plataforma de Contratación del Sector Público**: los ayuntamientos y comunidades **venden parcelas** de su patrimonio por concurso. Tiene datos abiertos descargables.
- Ventas de suelo de organismos públicos: **SEPES**, **ADIF**, **INVIED** (Defensa), empresas públicas de vivienda autonómicas, **SAREB**.

### 3.7 Precios de la zona — ⭐⭐⭐⭐

- **Portal Estadístico del Notariado** (penotariado.com): precio real de compraventa por m², por municipio y a veces por código postal. Gratis.
- **Ministerio de Vivienda**: estadísticas de **valor tasado de la vivienda** por municipio (los de más de 25.000 habitantes) y de **precio del suelo urbano**.
- **Registradores**: Estadística Registral Inmobiliaria (informes trimestrales en PDF).
- **INE**: índice de precios de vivienda (por comunidad).
- **Catastro**: módulos de valor de cada municipio (orientativo).

### 3.8 Portales inmobiliarios (Idealista, Fotocasa, Habitaclia, Milanuncios…) — ⚠️

- Útiles para ver **precios de venta de terrenos y casas** y saber qué hay en el mercado.
- **Pero** sus condiciones de uso **prohíben copiar datos automáticamente** y además la ley protege sus bases de datos. **Zona legal dudosa → no lo haría sin vuestro sí explícito, y aun así no lo recomiendo.**
- Alternativas legales: consultarlos **a mano** para las parcelas finalistas; Idealista tiene una **API oficial** que se pide por formulario (cupo gratuito pequeño, sujeto a sus condiciones).

### 3.9 Datos de entorno, accesos y riesgos — ⭐⭐⭐⭐ (todo gratis)

- **Centro de Descargas del CNIG** (Instituto Geográfico Nacional): ortofotos (PNOA), modelos del terreno (para calcular **pendiente**), carreteras, núcleos urbanos.
- **SNCZI** (Ministerio de Transición Ecológica): **zonas inundables**.
- **Red Natura 2000** y espacios naturales protegidos.
- **Dominio público**: costas (deslinde marítimo-terrestre), ríos, vías pecuarias, montes públicos.
- **Servidumbres aeronáuticas** (cerca de aeropuertos limitan alturas).
- **Incendios forestales**: un terreno forestal quemado no puede recalificarse en 30 años.
- **INE / padrón**: crecimiento de población (más gente = más demanda).

---

## 4. Señales de que un suelo puede ser edificable en el futuro

De más fiable a más especulativa:

| Señal | Dónde se ve | Plazo aproximado hasta poder construir |
|---|---|---|
| **Proyecto de urbanización o reparcelación aprobado** | BOP, ayuntamiento | 1–3 años |
| **Plan parcial aprobado definitivamente** | BOP / boletín autonómico | 2–5 años |
| **Programa de Actuación Integrada (PAI)** (Comunidad Valenciana) en tramitación | DOGV, BOP | 2–6 años |
| **Plan parcial / plan especial en información pública** | BOP | 3–7 años |
| **Modificación puntual del Plan General** (cambia un suelo de uso o clase) | BOP / boletín autonómico | 2–6 años |
| **Revisión completa del Plan General** (avance, aprobación inicial) | BOP, web municipal | 4–10 años |
| **Evaluación ambiental estratégica** de un plan (suele ser lo primero que se publica) | Boletín autonómico | 4–10 años |
| **Convenios urbanísticos** entre ayuntamiento y propietarios | BOP, perfil del ayuntamiento | Variable |
| Suelo **urbano no consolidado** o **urbanizable sectorizado** rodeado de zonas ya construidas | Planos + Catastro | 3–8 años |
| **Cambios de uso** de terciario/oficinas/industrial a vivienda (varias comunidades han aprobado leyes recientes para facilitarlo) | Boletines autonómicos | Variable |
| Infraestructuras nuevas (estación, autovía, hospital) cerca | BOE, Ministerio | Largo plazo |

**Palabras clave para buscar en boletines:** "aprobación inicial", "aprobación definitiva", "modificación puntual", "plan parcial", "plan especial", "unidad de ejecución", "reparcelación", "proyecto de urbanización", "PAI", "estudio de detalle", "información pública", "evaluación ambiental estratégica", "reclasificación".

**Señales negativas** (restan puntos): suspensión de licencias, anulación judicial del plan (ocurre bastante en España), inundabilidad, protección ambiental, deslindes, litigios entre propietarios.

---

## 5. Qué datos necesitamos para valorar una oportunidad

### 5.1 La ficha de cada parcela

| Grupo | Dato | Fuente gratis |
|---|---|---|
| **Identidad** | Referencia catastral, municipio, dirección, coordenadas | Catastro |
| **Físico** | Superficie, forma, frente a calle, pendiente, orientación | Catastro + CNIG |
| **Urbanístico** | Clase de suelo, ¿solar?, zona/ordenanza, uso, edificabilidad, alturas, parcela mínima | SIU + plan autonómico/municipal |
| **Capacidad** | m² construibles y nº de viviendas posibles (calculado) | Cálculo propio |
| **Mercado** | Precio €/m² de vivienda nueva/usada en la zona, evolución | Notarios, Ministerio |
| **Accesos y servicios** | Distancia a carretera principal, ancho de calle, tiempo a ciudad, colegios, comercio | CNIG / OpenStreetMap |
| **Riesgos** | Inundable, protegido, costas, servidumbres, incendio | SNCZI, Red Natura, etc. |
| **Futuro** | Señales de boletines, estado del plan | Boletines |
| **Disponibilidad** | ¿Está en subasta, en venta pública o anunciado? | Subastas BOE, Plataforma Contratación |

### 5.2 Cuánto podemos pagar por el suelo ("valor residual")

Es la cuenta que hace cualquier promotor, al revés:

```
  Precio de venta de las casas
− Coste de construcción (vuestro coste industrializado)
− Gastos (proyecto, licencia, impuestos, comercialización, financiación)
− Beneficio que queréis ganar
= LO MÁXIMO QUE PODÉIS PAGAR POR EL SUELO
```

Si el terreno se vende por menos que esa cifra → **oportunidad**. Vuestro coste de construcción lo ponéis vosotros (es vuestro dato secreto y vuestra ventaja).

### 5.3 Datos específicos para construcción industrializada

- **Acceso para camiones y grúa**: ancho de calle, curvas, pendiente de la calle.
- **Pendiente de la parcela**: los módulos prefabricados prefieren terreno llano.
- **Ordenanzas estéticas**: algunos cascos históricos o zonas protegidas imponen materiales o cubiertas que encajan mal con vuestro sistema.
- **Tamaño de parcela** que encaje con vuestros modelos de casa.

### 5.4 Propuesta de puntuación (0 a 100)

| Criterio | Peso orientativo |
|---|---|
| Seguridad urbanística (solar > urbano no consolidado > urbanizable sectorizado > resto) | 30 % |
| Margen estimado (valor residual vs. precio pedido o de zona) | 25 % |
| Encaje con vuestro producto (tamaño, forma, pendiente, ordenanza unifamiliar) | 15 % |
| Mercado (precio y demanda de la zona, crecimiento de población) | 15 % |
| Accesos y servicios | 10 % |
| Riesgos (restan) | −hasta 30 % |
| Disponibilidad (subasta/venta pública) | +bonus |

Los pesos los decidís vosotros; la herramienta permitiría cambiarlos.

---

## 6. Límites legales y de privacidad

| Tema | Qué dice la ley | Cómo lo haríamos |
|---|---|---|
| **Titulares en el Catastro** | El **nombre del propietario**, su DNI, domicilio y el **valor catastral** son **datos protegidos** (Ley del Catastro). Solo se pueden consultar con interés legítimo y por parcela, nunca de forma masiva. | La herramienta **no** guarda propietarios. Para un terreno concreto, se pide una **nota simple** al Registro (de pago, ~9 €) o se contacta vía agente/notario. |
| **Protección de datos (RGPD)** | Guardar datos de personas (nombres en anuncios del BOP, subastas…) obliga a cumplir el RGPD. | Guardar solo datos de la **parcela**, nunca de personas. |
| **Copiar webs automáticamente** | Las bases de datos están protegidas (Ley de Propiedad Intelectual) y muchas webs lo prohíben en sus condiciones. | Solo fuentes con **datos abiertos o descarga oficial**. Respetar sus normas (robots.txt) y no saturar servidores. |
| **Contactar propietarios** | Emails comerciales sin permiso están prohibidos (LSSI). Cartas postales con datos obtenidos indebidamente, también problemáticas. | Contacto a través de agentes, notarios o el propio Registro. Si en el futuro se quiere hacer prospección directa, consultar antes con un abogado. |
| **Valor legal de la información** | Ningún visor ni el SIU "vale" ante notario o juez. | La herramienta siempre marcará: "verificar con cédula urbanística". |
| **Licencias de reutilización** | Catastro, CNIG, BOE, SIU: reutilización libre **citando la fuente**. | Citar la fuente en cada ficha. |

---

## 7. Qué es realista hacer gratis y qué no

### ✅ Realista y gratis
- Mapa de **todas las parcelas urbanas vacías** de los municipios que elijáis (Catastro).
- Clasificación aproximada del suelo de **toda España** (SIU).
- Clasificación y calificación **detalladas de toda Cataluña** (MUC).
- Filtros: tamaño, pendiente, inundabilidad, protección, distancia a carreteras.
- Precio medio de zona por municipio (Notarios / Ministerio).
- **Alertas automáticas** de boletines (BOE seguro; los autonómicos y provinciales depende de cada uno).
- Listado de **subastas** y **ventas públicas de suelo** en vuestras zonas.
- Panel web en vuestro PC, como el de Radar de Talentos, con mapa, ranking y fichas.

### ⚠️ Posible, pero con trabajo manual
- **Edificabilidad y ordenanzas** fuera de Cataluña: hay que leer los PDF de cada municipio. Razonable para **decenas** de municipios, no para 8.100.
- Comprobar que un solar es realmente solar (servicios, alineaciones): visual con ortofoto + planos.
- Leer boletines provinciales que no tienen datos abiertos.

### ❌ No realista gratis (o no legal)
- **Toda España con edificabilidad exacta y al día**: no existe esa base de datos pública. Las empresas que la venden invierten millones.
- **Saber quién es el dueño** de cada parcela de forma masiva: prohibido.
- **Precios de cada terreno en venta** copiando portales: no permitido.
- **Certeza legal** sin ir al ayuntamiento.
- Usar inteligencia artificial de pago (por ejemplo, la API de Claude) para leer miles de PDFs de normas automáticamente: **funcionaría bien, pero cuesta dinero** → solo si vosotros lo aprobáis.

---

## 8. Propuesta de fases

| Fase | Qué se hace | Resultado | Coste |
|---|---|---|---|
| **0. Criterios** (1 semana) | Definís con vuestra familia: 3–5 municipios piloto, tamaño de parcela, presupuesto de suelo, precio de venta objetivo, vuestro coste de construcción por m². | Una hoja de criterios | 0 € |
| **1. Mapa de parcelas vacías** (piloto) | Descargar Catastro de los municipios piloto, detectar parcelas urbanas sin edificar, cruzar con SIU (o MUC si es Cataluña). Panel local con mapa y lista. | "Aquí hay X parcelas urbanas vacías de más de 500 m²" | 0 € |
| **2. Reglas urbanísticas** | Pasar a tabla las ordenanzas de los municipios piloto. Calcular m² construibles y nº de casas por parcela. Filtros de riesgos (inundable, protegido, pendiente). | Ficha por parcela con "qué se puede construir" | 0 € (tiempo de lectura) |
| **3. Dinero** | Precios de zona + vuestra cuenta de valor residual. Puntuación 0–100 y ranking. | Ranking de oportunidades | 0 € |
| **4. Radar del futuro** | Alertas de boletines (palabras clave), subastas y ventas públicas de suelo en vuestras zonas. | Aviso semanal de novedades | 0 € |
| **5. Ampliar zonas** | Resto de municipios de Madrid, Valencia, Baleares, Barcelona y Murcia; después el resto de España (con SIU como base y detalle solo donde interese). | Cobertura amplia | 0 € (opcional de pago: IA para leer PDFs) |
| **6. Edificios de +4 plantas** | Añadir ordenanzas de plurifamiliar, cálculo por plantas y nº de viviendas, valor residual de promoción. | Segundo tipo de producto | 0 € |

**Orden de zonas que recomiendo**, por facilidad de datos: Barcelona/Cataluña → Comunidad Valenciana → Madrid → Murcia → Baleares.
Pero si vuestra familia ya trabaja en una zona concreta, **empezad por esa**: conocer el terreno vale más que tener mejores datos.

**Sobre Baleares:** tiene leyes de suelo muy restrictivas (sobre todo en suelo rústico) y precios altísimos. Puede dar oportunidades muy rentables, pero pocas. Mejor como zona de "seguimiento" que de búsqueda masiva al principio.

**Sobre casas en suelo rústico/no urbanizable:** en Madrid, Valencia, Cataluña y Murcia es prácticamente inviable hoy. En Baleares ha estado muy limitado. **No basaría el negocio en ello.**

---

## 9. Mis recomendaciones

1. **Haced el piloto pequeño** (fases 0 a 3) en 3–5 municipios que conozcáis. Si en esos municipios la herramienta encuentra oportunidades reales que no conocíais, merece la pena crecer.
2. **El Catastro es la columna vertebral**; el SIU y los visores autonómicos, el filtro; los PDF municipales, el detalle final.
3. **No guardéis datos de propietarios** nunca en la herramienta.
4. **No copiéis portales inmobiliarios**; usadlos a mano para las finalistas.
5. **Las alertas de boletines** (fase 4) son probablemente lo más valioso a largo plazo: os enteráis de los cambios **antes** que la competencia.
6. Mantened siempre el paso final humano: **cédula urbanística + nota simple + técnico** antes de ofrecer dinero.

---

## 10. Lo que necesito de vosotros para decidir el siguiente paso

- ¿Qué **3–5 municipios** queréis como piloto?
- ¿Qué **tamaño de parcela** buscáis para unifamiliares (mínimo y máximo)?
- ¿Cuál es, aproximadamente, vuestro **coste de construcción por m²** y el **precio de venta** al que apuntáis? (Puede ser un rango; es solo para la fórmula y se queda en vuestro PC.)
- ¿Os interesa más **solar listo para construir ya** o también **suelo a 3–8 años vista**?

## 11. Decisiones tomadas (30/11/2026)

| Pregunta | Respuesta |
|---|---|
| Objetivo final | **Toda España**, detectando zonas **en alza** o con **posible alza** |
| Fábrica | **Riba-roja de Túria (Valencia)**: la distancia de transporte cuenta |
| Zona del piloto | **Comunidad Valenciana** |
| Tamaño de parcela | **Cualquiera** (no se filtra por tamaño de momento) |
| Tipo de suelo | **Solares listos y también suelo a futuro** (3–8 años) |
| Coste de construcción | **≈ 1.500 €/m²** construido |
| Precio de venta | **≈ 2.500 €/m²** construido |

---

## 12. Qué significan vuestros números (cuenta rápida)

Por cada m² de casa construida (cifras sin IVA; hay que confirmarlo):

```
  Venta ................................ 2.500 €
− Construcción ......................... 1.500 €
− Gastos (proyecto, licencia, notaría,
  comercialización, financiación) ≈ 14 %   350 €
− Beneficio que queréis ganar ≈ 15 %   ..   375 €
= LO MÁXIMO PARA EL SUELO ............ ≈ 275 € por m² construido
```

Traducido a precio de **parcela** (depende de cuántos m² de casa permita construir el plan):

| Edificabilidad de la zona | m² de casa en 1.000 m² de parcela | Máximo a pagar por la parcela | Por m² de parcela |
|---|---|---|---|
| 0,3 (casas aisladas, parcela grande) | 300 m² | ≈ 82.500 € | ≈ 83 €/m² |
| 0,5 | 500 m² | ≈ 137.500 € | ≈ 138 €/m² |
| 0,8 (adosados) | 800 m² | ≈ 220.000 € | ≈ 220 €/m² |

**Conclusión importante:** el margen es **justo**. Con venta a 2.500 €/m², en muchas zonas buenas el suelo cuesta más que eso.
Por eso las oportunidades estarán sobre todo en:
- zonas donde la vivienda **ya se vende por encima de 2.500 €/m²**, pero el suelo **aún no ha subido** (justo la idea de "zona en alza");
- suelo con **más edificabilidad** (adosados, pareados y, en el futuro, plurifamiliar);
- suelo comprado **antes** de que sea solar (urbanizable), asumiendo el plazo y el riesgo.

La herramienta hará esta cuenta automáticamente con el precio real de cada zona, y podréis cambiar los porcentajes.

---

## 13. Toda España: un radar en dos niveles

Sacar **parcela a parcela** toda España no es realista gratis (sección 7). Pero sí lo es un radar de **municipios en alza** para toda España, porque esos datos públicos existen para todos los municipios.

### Nivel 1 — Radar nacional de municipios (toda España, gratis)

| Señal de "alza" | Fuente gratuita |
|---|---|
| Precio de la vivienda €/m² y cuánto ha subido en 1–3 años | Portal Estadístico del Notariado; Ministerio de Vivienda (valor tasado) |
| Número de compraventas y su evolución | Ministerio de Vivienda (transacciones por municipio); Notariado |
| Crecimiento de población | INE (padrón municipal anual) |
| Renta media de los hogares (público de precio medio-alto) | INE, Atlas de distribución de renta (hasta nivel de barrio) |
| Casas nuevas construidas en los últimos años | Catastro (año de construcción de cada edificio) |
| Suelo urbanizable disponible | SIU |
| Planeamiento en marcha (modificaciones, planes parciales) | Boletines oficiales |
| **Margen teórico**: precio de venta de la zona frente a vuestros 1.500 €/m² | Cálculo propio |

Resultado: **un ranking de los ~8.100 municipios**, con etiquetas como "en alza", "posible alza", "estable" o "a la baja", y su margen teórico.

### Nivel 2 — Búsqueda de parcelas (solo en los mejores municipios)

En los municipios con mejor puntuación se baja al detalle: parcelas vacías del Catastro, reglas del plan, riesgos y ficha con puntuación (fases 1 a 3 de la sección 8).

### Distancia a la fábrica (Riba-roja de Túria)

Para construcción industrializada, el transporte de módulos encarece cada kilómetro. La herramienta calcularía la **distancia por carretera** desde Riba-roja (con datos gratis de carreteras) y la tendría en cuenta:

| Anillo | Distancia aproximada | Zonas que entran (orientativo) |
|---|---|---|
| **A** | Hasta 100 km | Área de Valencia, Camp de Túria, La Ribera, La Safor, Sagunto, sur de Castellón |
| **B** | 100–250 km | Resto de la Comunidad Valenciana, Murcia capital, Albacete, Cuenca, Teruel |
| **C** | 250–400 km | Madrid, Cartagena y Lorca, Tarragona |
| **D** | Más de 400 km | Barcelona, resto de España; Baleares necesita barco |

Si me decís cuánto os cuesta el transporte por km (aunque sea aproximado), se puede restar del margen. Si no, solo se usará como filtro.

### Orden revisado de las fases

| Fase | Qué |
|---|---|
| **1** | **Radar nacional de municipios** (Nivel 1), con margen teórico y anillos desde Riba-roja. Toda España desde el principio. |
| **2** | **Parcelas** en los 3–5 municipios mejor puntuados del anillo A/B (Comunidad Valenciana). |
| **3** | Reglas urbanísticas, riesgos, valor residual y ranking de parcelas. |
| **4** | Avisos de boletines, subastas y ventas públicas de suelo. |
| **5** | Más municipios y anillos; edificios de +4 plantas. |

Ventaja: la fase 1 ya da una **visión de toda España** en poco tiempo, y es la propia herramienta la que elige dónde hacer el piloto, en lugar de elegirlo a ojo.

> **Estado (30/11/2026):** la **demo de la fase 1** está hecha. Se abre con `Iniciar.bat`; las instrucciones están en `LEEME.md`.
> Usa datos hasta el 2.º trimestre de 2026.

*Nota sobre enlaces: los nombres de webs de este documento son los oficiales a la fecha de redacción; si alguno ha cambiado, buscando el nombre del servicio (p. ej. "Sede Electrónica del Catastro", "Mapa urbanístic de Catalunya") aparece el enlace actual.*
