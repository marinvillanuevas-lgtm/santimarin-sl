# Radar de Suelo — demo (fase 1)

Puntúa de 0 a 100 los **8.132 municipios de España** para saber **dónde merece la pena buscar suelo**
para casas unifamiliares, teniendo en cuenta vuestros números y la distancia a la fábrica de Riba-roja.

## Cómo se abre

1. Doble clic en **`Iniciar.bat`**.
2. Se abre el navegador en **http://localhost:8770**. Si no se abre, escribe esa dirección.
3. Para cerrarlo, cierra la ventana negra.

La primera vez (o al pulsar **↻ Actualizar datos**) descarga las estadísticas públicas. Tarda de 1 a 3 minutos.
El Ministerio publica datos nuevos cada trimestre.

## Qué hay en el panel

- **🏆 Ranking**: lista de municipios ordenada por puntuación. Se puede filtrar por zona, distancia,
  tendencia y habitantes, y ordenar por cualquier columna. Al hacer clic en un municipio se abre su ficha,
  con la cuenta del suelo y los gráficos.
- **🗺️ Mapa**: los mismos municipios en el mapa, con colores según la puntuación y los anillos de 100, 250 y 400 km.
- **📍 Suelos** (fase 2):
  - **Suelo a la venta por organismos públicos**: parcelas y solares que venden ayuntamientos y otras
    administraciones, con precio de salida y plazo. Salen de los datos abiertos de la Plataforma de Contratación.
    El botón «Descargar / actualizar» baja los últimos meses. La primera vez tarda bastante, porque cada mes son
    cientos de MB y el servidor es lento; después solo baja lo nuevo.
  - **Parcelas urbanas sin edificar (Catastro)**: escribe un municipio (o usa «Buscar solares vacíos aquí» en la
    ficha de un municipio) y descarga del Catastro sus parcelas urbanas sin ningún edificio. Para cada una calcula:
    - el **valor medio estimado** (superficie × precio medio del suelo de la zona);
    - los **m² de casa** y las **casas** que cabrían;
    - **lo máximo que os compensaría pagar** según vuestra cuenta.

    Que estén vacías **no significa que estén a la venta**. Además pueden ser zonas verdes o suelo aún sin urbanizar.
  - Enlaces para consultar **a mano**: subastas del BOE (su web prohíbe la lectura automática) y portales inmobiliarios.
- **⚙️ Ajustes**: coste de construcción, precio de venta, gastos, beneficio, edificabilidad, coste de transporte…
  Al guardar, todo se recalcula al momento.
- **ℹ️ Cómo funciona**: explicación de la puntuación, las fuentes y las limitaciones.

## Compartir con la familia (enlace que se abre en el móvil)

- Hay una página privada con una foto de los resultados: https://claude.ai/artifact/MgKa4LqJvqVdzeNpVjo5rD
- Para que la vean tus hermanos, abre el enlace y usa el botón **Compartir** de la página.
- **Precios reales apuntados por la familia**:
  - En la ficha de cada municipio de la página, quien tenga permiso de **Editor** puede apuntar el precio real
    del suelo y de la casa nueva, con una nota.
  - Se guardan en el almacén de la página y todos los ven al momento.
  - Para dar permiso: botón Compartir → invitar a tu hermano por su correo como «Editor».
  - Quien entra con el enlace público solo puede mirar.
  - Para llevar esos precios al panel de este ordenador, pide a Claude «sincroniza los precios de la página».
- La foto no se actualiza sola. Para refrescarla:
  1. Ejecuta `python exportar.py`, que regenera `compartir/datos.json`.
  2. Pide a Claude que vuelva a publicar `compartir/radar-suelo.html`. El enlace no cambia.

## Fuentes (gratuitas y legales)

| Fuente | Qué aporta |
|---|---|
| INE, padrón municipal | Población 2020, 2022 y 2025 |
| Ministerio de Vivienda / Transportes, boletín estadístico | Compraventas de vivienda por municipio (total y nueva), valor tasado de la vivienda (municipios > 25.000 hab. y provincias), precio del suelo urbano por provincia y tamaño de municipio |
| Wikidata (CC0) | Coordenadas de cada municipio |
| Catastro, servicio INSPIRE (uso libre citando a la D.G. del Catastro) | Parcelas y edificios de cada municipio (no incluye País Vasco ni Navarra) |
| Plataforma de Contratación del Sector Público, datos abiertos | Anuncios de venta de suelo público |

Sobre la Plataforma de Contratación: su robots.txt pide a los programas automáticos que no entren en la web.
Se usan solo sus ficheros de datos abiertos, publicados para que se reutilicen (Ley 37/2007), pocas veces y sin
navegar por el resto de la web. El usuario lo aprobó el 30/11/2026.
Las subastas del BOE **no** se leen de forma automática, porque su web lo prohíbe.

No se descarga ni se guarda ningún dato personal: ni titulares del Catastro ni personas de los anuncios. Todo funciona en este ordenador.

## Archivos

| Archivo | Para qué |
|---|---|
| `Iniciar.bat` | Arranca el panel |
| `datos.py` | Descarga las fuentes y crea `datos/radar.db` (también se puede usar solo: `python datos.py`) |
| `radar.py` | Cálculo de indicadores, margen y puntuación |
| `catastro.py` | Parcelas urbanas sin edificar de un municipio (también solo: `python catastro.py Pedreguer`) |
| `licitaciones.py` | Anuncios de venta de suelo público (también solo: `python licitaciones.py 6`) |
| `server.py` | Servidor local del panel (puerto 8770) |
| `static/` | El panel (HTML, CSS y JavaScript) |
| `config.json` | Vuestros ajustes (se crea al guardar en ⚙️ Ajustes) |
| `vendor/xlrd` | Librería libre para leer los Excel antiguos del Ministerio |
| `ANALISIS.md` | El análisis previo y el plan por fases |

## Limitaciones conocidas

- Es un radar de **municipios**, no de parcelas. Las parcelas concretas serán la fase 2.
- Los precios son **medias de tasación de toda la vivienda**, sobre todo de pisos de segunda mano. Por eso existe
  la "prima de obra nueva" en Ajustes. Calibradla con un municipio donde ya vendáis.
- Solo 306 municipios tienen precio propio. El resto se estima con los cercanos (≈) o con la media provincial (prov.).
- El precio del suelo es una media provincial por tamaño de municipio: muy orientativo.
- La distancia es en línea recta × 1,25, no la ruta real por carretera.
- Unos 36 municipios muy pequeños (fusionados o renombrados) no se han podido cruzar con las compraventas.
