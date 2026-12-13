---
name: santimarin-sl
description: "Santimarín SL — user's 'company' of agents whose purpose is to boost Santi himself; director agent Santi·2 coordinates all departments"
metadata:
  node_type: memory
  type: project
  originSessionId: 3f873c6d-ed62-40cd-923f-c8f85ee6e5c2
  modified: 2026-12-13T11:32:58.236Z
---

Created 2026-12-13 at C:\Users\santy\CLAUDE\santimarin-sl\. User asked for a "jefe / segundo yo" that commands all existing agents, gathers everything and decides what to do / who gets each task; the company exists to boost the figure of Santi Marín (the user), "first the figure, then smaller pieces".

Pieces: ADN.md (constitution: mission = dinero/reconocimiento/tiempo; the figure from perfil + conocete; 7 rules; open questions about the figure — only the user edits it), organigrama.json (departments conocimiento, estrategia, fichajes, suelo, ocio=pokemon not managed; vacantes marca, secretaria, comercial, finanzas), jefe.py (stdlib: `estado` → estado.json + sede.html dashboard with semáforos; `orden <depto> "texto"`; `ordenes`), INSTRUCCIONES-DIRECTOR.md, bandeja.md (user's requests), ordenes/<depto>.md (`- [ ]` → `- [x] … → hecho`), ordenes/santi.md (user's ≤3 daily tasks), ordenes/construccion.md (build jobs for a Claude session), partes/, decisiones.md, borradores/, copias/.
Both radar-conocimiento agents (INSTRUCCIONES-AGENTE step 0, INSTRUCCIONES-ESTRATEGA step 1) now read their orders file first. Radar de Talentos/Suelo are scripts: they don't read orders.
Director scheduled task "santimarin-director" daily 10:30 (proposed 2026-12-13; check it exists). First parte 2026-12-13.

2026-12-13 correction by user: NOT a talent-scouting/representative company. The figure covers everything: memoria (central archive, the heart), inquietudes y lecturas, finanzas personales, carrera (current job + Radar de Talentos), nuevos negocios, familia (Radar de Suelo). Vacantes: negocios (1), finanzas (2), secretaria (3), marca (4). User chose "camino A" (cloud, free) on 2026-12-13: private repo https://github.com/marinvillanuevas-lgtm/santimarin-sl (folder santimarin-sl is the git repo; Git for Windows installed at C:\Program Files\Git, creds in Git Credential Manager). Windows task "Santimarin SL - Sincronizar con la nube" runs sincronizar.py every 30 min + at logon: commits local agents' edits, pull --rebase -X theirs, mirrors key files of other projects + Claude memory into espejo/ (read-only, + fechas.json, estado_pc.json), regenerates estado/README, pushes. jefe.py auto-detects cloud (NUBE) when sibling folders are missing and reads espejo/. README.md = sede for phone (GitHub app). Cloud scheduled task trig_01RiHYyKDUAueGGX42ZezDKR (daily CRON_TZ=Europe/Madrid 10:30, sonnet, no connectors) runs the round and pushes to main. Local desktop task santimarin-director paused (reserve).
Área Nuevos negocios created 2026-12-13 (user said yes): santimarin-sl/negocios/ (INSTRUCCIONES-NEGOCIOS.md, cartera.json N001–N006 seeded from the brain, fichas/, informes/), cloud task trig_0121kYeHg1gfe9tGvemnspEi Wednesdays 18:00 Madrid with WebSearch/WebFetch. Mobile page (2026-12-13): private artifact «Santimarín SL» https://claude.ai/artifact/LMk3ysuhzyzHzaPk4avTwE (slug 9cc30a92-c295-4d08-b3e5-8240668c62e9), files index.html (santimarin-sl/movil/index.html) + datos.json (jefe.py exportar, also run by sincronizar.py). Tabs Hoy/Áreas/Negocios/Cerebro/Lecturas/Memoria. Refreshed by desktop scheduled task santimarin-movil 11:20 and 20:20 (needs PC on + Claude app); no GitHub connector exists and Drive connector can't update file content, so the cloud can't refresh it. Local preview: launch.json "santimarin-movil" port 8790. Next vacante: Finanzas personales, then Secretaría, then Marca personal.

**Why:** user's goal is 100k €/año by Dec 2029 and recognition; he's 11 days without reading drops, so the company must ask little and short.
**How to apply:** "Santi·2, haz una ronda" → follow INSTRUCCIONES-DIRECTOR.md. New departments start from the vacantes, after the figure questions in ADN.md are answered. Related: [[radar-conocimiento-project]], [[radar-talentos-project]], [[radar-suelo-project]], [[regla-gratis-y-legal]]
