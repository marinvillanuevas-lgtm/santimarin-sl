---
name: regla-gratis-y-legal
description: "User's hard rule for the Radar de Talentos project - everything free, warn first about any payment or legal grey area, never act on my own"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 04e7521d-23d7-46df-aae0-6cafe92b8a32
  modified: 2026-11-30T18:22:09.820Z
---

Everything in the Radar de Talentos project must stay FREE (YouTube API, Twitch, Apify free plan, Gmail). Before anything that could cost money (paid plans, entering a card, overage, billing accounts) or that is legally doubtful (scraping against a platform's terms, personal data, etc.), I must WARN the user first and wait for their explicit yes. Never do it on my own.

**Why:** On 2026-11-30 the user said, in their own words: "todo lo que sea pagar cosas o que se salga de la legalidad, lo primero me lo tienes que avisar y no puedes hacer nada por tu cuenta." They don't want to pay anything and asked me to confirm nothing installed can compromise their PC and that nothing can reach their card.

**How to apply:**
- Build hard spending limits into the code: YouTube quota stays under 8,500; Apify spending stays under its $5/month free credit, and the free plan blocks automatically.
- Say plainly where something is official/legal versus a grey area, such as Apify scraping of TikTok/Instagram, which goes against those platforms' terms.
- Never ask for or touch payment details.

Related: [[radar-talentos-project]]
