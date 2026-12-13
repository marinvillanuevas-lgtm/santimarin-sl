---
name: santimarin-sl
description: "Santimarín SL — user's 'company' of agents whose purpose is to boost Santi himself; director agent Santi·2 coordinates all departments"
metadata:
  node_type: memory
  type: project
  originSessionId: 3f873c6d-ed62-40cd-923f-c8f85ee6e5c2
  modified: 2026-12-13T10:41:47.343Z
---

Created 2026-12-13 at C:\Users\santy\CLAUDE\santimarin-sl\. User asked for a "jefe / segundo yo" that commands all existing agents, gathers everything and decides what to do / who gets each task; the company exists to boost the figure of Santi Marín (the user), "first the figure, then smaller pieces".

Pieces: ADN.md (constitution: mission = dinero/reconocimiento/tiempo; the figure from perfil + conocete; 7 rules; open questions about the figure — only the user edits it), organigrama.json (departments conocimiento, estrategia, fichajes, suelo, ocio=pokemon not managed; vacantes marca, secretaria, comercial, finanzas), jefe.py (stdlib: `estado` → estado.json + sede.html dashboard with semáforos; `orden <depto> "texto"`; `ordenes`), INSTRUCCIONES-DIRECTOR.md, bandeja.md (user's requests), ordenes/<depto>.md (`- [ ]` → `- [x] … → hecho`), ordenes/santi.md (user's ≤3 daily tasks), ordenes/construccion.md (build jobs for a Claude session), partes/, decisiones.md, borradores/, copias/.
Both radar-conocimiento agents (INSTRUCCIONES-AGENTE step 0, INSTRUCCIONES-ESTRATEGA step 1) now read their orders file first. Radar de Talentos/Suelo are scripts: they don't read orders.
Director scheduled task "santimarin-director" daily 10:30 (proposed 2026-12-13; check it exists). First parte 2026-12-13.

2026-12-13 correction by user: NOT a talent-scouting/representative company. The figure covers everything: memoria (central archive, the heart), inquietudes y lecturas, finanzas personales, carrera (current job + Radar de Talentos), nuevos negocios, familia (Radar de Suelo). Vacantes: negocios (1), finanzas (2), secretaria (3), marca (4). User wants it as his own separate program that works over the internet (not tied to his PC) — option still to be chosen.

**Why:** user's goal is 100k €/año by Dec 2029 and recognition; he's 11 days without reading drops, so the company must ask little and short.
**How to apply:** "Santi·2, haz una ronda" → follow INSTRUCCIONES-DIRECTOR.md. New departments start from the vacantes, after the figure questions in ADN.md are answered. Related: [[radar-conocimiento-project]], [[radar-talentos-project]], [[radar-suelo-project]], [[regla-gratis-y-legal]]
