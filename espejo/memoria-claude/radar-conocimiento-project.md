---
name: radar-conocimiento-project
description: "User's personal learning agent — daily Spanish knowledge drops + translation of English podcasts/papers, aimed at going from 30-35k to 100k+ €/year by Dec 2029"
metadata:
  node_type: memory
  type: project
  originSessionId: 1bdabd0c-5ff2-4a2c-a025-93bd43b09d48
  modified: 2026-12-02T17:23:00.650Z
---

Built 2026-12-01 at C:\Users\santy\CLAUDE\radar-conocimiento\ (perfil.md, INSTRUCCIONES-AGENTE.md, historial.md, pendientes.md, entregas/, biblioteca/{podcasts,papers,articulos}/).
Scheduled task "radar-conocimiento-diario" runs daily 08:00 local and follows INSTRUCCIONES-AGENTE.md.
Web UI added 2026-12-01: server.py (stdlib, port 8780, Iniciar.bat, launch.json "radar-conocimiento") + static/; user loved having an interactive UI instead of bare .md files — prefers dashboards for all projects.
Shared "brain" added 2026-12-01: ideas.json managed only via cerebro.py (resumen/anadir/conectar); user marks ⭐/✅ in ideas_marcas.json; votes in valoraciones.json. Weekly "radar-conocimiento-estratega" task (Sun 10:00, INSTRUCCIONES-ESTRATEGA.md) rewrites plan.md whose "Temas para esta semana" drive the daily agent. Bridge built 2026-12-01: radar-talentos/scoring.py computes «gráfica de MrBeast» signal (constancia vs own line ×1.25 — mandatory, arranque = early 1-3 day views/subs, largos = >8 min views/subs; percentiles per tier; ok = ≥75 and constancia ≥50 %). Real CTR/retention are private — only public proxies. radar-talentos/puente.py exports to radar-conocimiento/puente/radar_talentos.json (run in tareas.py diario + at server start); Ideas tab shows it on idea I0001; panel route #radar/grafica. iPad (2026-12-01): user wants to read comfortably on iPad. Built Iniciar_iPad.bat (server --ipad binds 0.0.0.0, 6-digit PIN in pin.txt, cookie auth, localhost exempt) + PWA manifest/icon + touch CSS; LAN only (PC must be on). Remote-anywhere options (Tailscale, Artifact) not built yet.
Estantería (2026-12-01): estanteria.json with 20 curated resources (E01-E20) + marks in estanteria_marcas.json; "versión completa" button adds [Exx] line to pendientes.md. Their key facts seeded into brain as I0010-I0019.
Conócete tab (2026-12-02): static/conocete.js, 5 self-knowledge tests (Mini-IPIP Big Five, Wilkinson's four quadrants, own riesgo/autonomía/tratos-vs-sistemas, valores top-5, rueda de la vida). Results in conocete.json via /api/conocete; both agent instruction files tell agents to read it (not edit). User wanted to "conocerse antes de decidir". Tests done 2026-12-02; E21–E30 added to Estantería with "perfil": true (filter "Para tu perfil"); daily agent must do ≥1 profile-based delivery/week. User is starting at a new agency (Dec 2026), noted in perfil.md. The hidden server runs via pythonw (no window): restart it after code changes.
Substack tab (2026-12-02): substack.py reads public /feed RSS of followed newsletters (substack_fuentes.json: 8 followed + 7 suggested), scores by profile/tests, learns from guardar/descartar. Daily agent translates top posts via `substack.py traducir`; Estratega suggests new ones via `substack.py sugerir`. X/Twitter: user chose MANUAL (API is paid pay-per-use; scraping breaks ToS).
Next phase offered: real CTR/retention for the user's own creators via official OAuth with their consent.
User (33, talent manager) wants EVERYTHING in Spanish, understood 100 %; most valuable sources are English podcasts/interviews (other creator and music managers), AI money-making, software→physical world.
Translation policy agreed: legal/free sources only (official transcripts, YouTube transcript view, open-access papers), no audio/video downloads; copyrighted pieces get a full faithful Spanish explanation section by section, literal full translation only when licence allows.

**Why:** User's #1 focus is income growth; reading must tie to action (each drop has a 15-min action).
**How to apply:** When user pastes a link and says "tradúcelo al Radar de Conocimiento", follow INSTRUCCIONES-AGENTE.md. Related: [[radar-talentos-project]], [[regla-gratis-y-legal]]
