---
name: radar-suelo-project
description: "Radar de Suelo — tool to find buildable land in Spain for the family's industrialized-construction company; numbers, factory, phase status"
metadata:
  node_type: memory
  type: project
  originSessionId: de393619-3472-4294-ba2f-f39245025e3b
  modified: 2026-12-01T09:56:39.315Z
---

Herramienta para la empresa familiar de construcción industrializada: encontrar suelo edificable (o que lo será) en España y clasificar oportunidades. Carpeta `C:\Users\santy\CLAUDE\suelo-edificable` (análisis en ANALISIS.md, uso en LEEME.md).

Datos del usuario (dados el 30/11/2026): fábrica en **Riba-roja de Túria (Valencia)**; coste de construcción ≈ **1.500 €/m²**; precio de venta ≈ **2.500 €/m²**; producto actual: unifamiliar de precio medio-alto, en el futuro edificios de más de 4 plantas. Quiere toda España ("zonas en alza / posible alza"); prioridades: Madrid, C. Valenciana, Baleares, Barcelona y Murcia. Le interesan solares y también suelo a futuro.

Calibración (30/11/2026): venden a ~2.500 €/m² en **L'Eliana** (media tasada estimada ~1.880) → prima de obra nueva fijada en **33 %**. Aun así, la cuenta sale negativa en L'Eliana con el precio medio del suelo (~277 €/m² de parcela, edificabilidad 0,5): falta calibrar el precio real que pagan por la parcela y su edificabilidad.

Página compartida con los hermanos (pública con enlace): https://claude.ai/artifact/MgKa4LqJvqVdzeNpVjo5rD. Se refresca con `python exportar.py` y volviendo a publicar `compartir/radar-suelo.html`.
Ajuste del 01/12/2026, tras la queja de un hermano («en Fuente el Saz el suelo no está a 200 €/m²»): el suelo es ahora lo más alto entre la estadística oficial y una repercusión del 25 % del precio de venta; los precios estimados con vecinos se calibran según la población; cada ficha admite precios observados (config «observado»).

La página compartida tiene `db` + `user` (01/12/2026): colección `precios`, un documento por código INE con {suelo_m2, venta_m2, nota, actualizado, autor}. La escriben los hermanos invitados como Editor. Para sincronizar con el panel local, leer `precios` con ArtifactData y copiarlo en `config.json` → `observado`.

**Why:** el margen es estrecho (≈275 € de suelo por m² construido con 14 % de gastos y 15 % de beneficio), así que las oportunidades están donde la vivienda ya es cara y el suelo aún no ha subido.

**How to apply:** fase 1 (radar nacional por municipios, panel local en el puerto 8770) hecha el 30/11/2026 con datos del INE, del boletín estadístico del Ministerio (cdn.transportes.gob.es/estadistica/BoletinOnline2/*.xls) y de Wikidata. Fase 2 (30/11/2026): pestaña «Suelos» con parcelas urbanas sin edificar del Catastro INSPIRE (bajo demanda por municipio) y anuncios de venta de suelo público de la Plataforma de Contratación. El usuario aprobó explícitamente descargar sus ficheros de datos abiertos pese al robots.txt (Disallow: /). Las subastas del BOE NO se leen de forma automática (robots Disallow) y solo se enlazan. El usuario **no quiere dar sus costes reales de suelo ni otros datos internos**: trabajar solo con medias y estimaciones públicas. Mismo estilo que [[radar-talentos-project]]. Respetar [[regla-gratis-y-legal]].
