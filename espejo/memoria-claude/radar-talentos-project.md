---
name: radar-talentos-project
description: "User is a novice talent manager building \"Radar de Talentos\", a local influencer-discovery dashboard (Spain, gaming/humor/entertainment)"
metadata:
  node_type: memory
  type: project
  originSessionId: 04e7521d-23d7-46df-aae0-6cafe92b8a32
  modified: 2026-12-04T10:26:51.332Z
---

User is a talent manager (Spain market, gaming/entretenimiento/humor), novice at programming; prefers Spanish, plain explanations.
Built 2026-11-30: C:\Users\santy\CLAUDE\radar-talentos — Python 3.12 stdlib server (no pip deps) + SQLite + Chart.js dashboard; YouTube Data API v3 first.
Roadmap the user wants: Twitch next (favourite platform, free Helix API), then TikTok/Instagram via paid data provider with budget ≤20 €/month. Separate global-trends page (US, BR…) only for inspiration. Wants dashboard, not spreadsheets.
Twitch added 2026-11-30 (twitch.py, tw_* tables, live sampling every 20 min + daily clips/VODs/followers). User's Twitch keys work; follower totals come through with the app token (no user OAuth needed). YouTube key still pending as of 2026-11-30. User is very non-technical: give numbered click-by-click steps.
Goal stated 2026-11-30: find the "next Plex / Ibai / Xokas" — personality creators who show their face. Exclude shorts-only, clip accounts, faceless/AI voice-over, media. Implemented in perfil.py (heuristic tipo + manual 👤/✕ override); global trends page should still show everything.
Python installed at %LOCALAPPDATA%\Programs\Python\Python312 (NOT on PATH).
2026-12-02: user wants the Radar de Conocimiento library ideas (Reed Duchscher "manager = wedge, be equity partner") turned into radar features. Phases 1+2 built: negocio.py + tab «💡 Posible negocio» (purchase/advice/in-person/minors signals in comments, Twitch subs/gifts/bits from anonymous IRC USERNOTICE, niche→product, "hueco libre"). Phase 3 built same day: deal calculator in ficha (CPM floors in config "tarifas" are conservative guesses — no reliable public Spanish rates), cartera load vs pod_max + per-creator negocio idea/estado (pipeline columns), "nodo" creators from mentions graph (own channels/non-creators filtered), niche trends, puente criterion "posible_negocio" (I0023). Speed fixed same day: covering index idx_tw_samples_cov, server-side cache of scoring/twitch/negocio.compute keyed by a data fingerprint (+10 min TTL, re-warmed in background, cartera POSTs patched in place), gzip responses → pages <1 s.
2026-12-04: user said TikTok/Instagram is where revelations get signed (YouTube/Twitch interesting but secondary) → Apify credit now goes to DISCOVERY first: config apify_reparto (tk_hashtags .35, ig_hashtags .20 via new apify/instagram-hashtag-scraper, ig_perfiles .25, tk_perfiles .20), apify_tk_videos 3, hashtags_por_vez 10; hashtag-found accounts outrank YouTube-linked ones in _prioridad. Apify FREE-tier prices: TikTok 0.0037 $/result (code used to assume 0.0017), IG profile/hashtag 0.0026. Free plan ≈ 4 TikTok + 3 IG hashtags, ~90 IG and ~17 TikTok profiles per weekly run. Possible next step: Instagram Graph API «Business Discovery» (free, needs his own pro IG account + Meta app). Related: [[radar-conocimiento-project]], [[regla-gratis-y-legal]]
