---
name: pokemon-anil-lector
description: "Save reader/analyzer for the user's Pokémon Añil game (Randomlocke run), paths and gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: b2229132-a6d0-4b08-a654-ed249702442a
  modified: 2026-12-11T13:27:17.784Z
---

Santi plays Pokémon Añil v4.14 (game_version 4.1.1, Essentials 21.1). Partida 2 is a Randomlocke (random abilities per species + random moves, box "muertos"). Built 2026-12-04:
- `C:\Users\santy\CLAUDE\pokemon-anil\lector_anil.py "Partida 2"` → partida_2.json (own Ruby Marshal parser, reads a copy, never writes the save)
- `analizar.py partida_2.json` → crosses with game PBS (evolutions, base stats, moves, names in Spanish)
- Saves: `%APPDATA%\Pokemon Anil\Partida N.rxdata`; game: `C:\Users\santy\Desktop\Pokemon Anil v4.14` (PBS/ folder)

Partida 2 rules (from save global_metadata): Nuzlocke (muerte permanente, cláusula revivir, no comprar curas, 1ª captura por mapa + cláusulas regalos/shiny/duplicados/legendarios, combate fijo) + Random completo progresivo (trainers, moves, TM compat, items random; evolutions NOT random). Level caps (Plugins/Level Caps EX, hard cap): 14/23/30/39/49/54/59/66/75. User has ~518 caramelos raros → always at cap; ignore gym leaders' PBS teams (randomized). Random learnsets per species in global_metadata['@random_moves'] (generated lazily: evolved forms appear only after obtained).

Data formats (checked 2026-12-11; lector_anil.py does NOT export these, read them with `cargar()` from it): `global_metadata.get('@random_moves')[SPECIES] = {0: [[level, RObj(@id)], ...]}` (level -1 = on evolution); `save['randomized_data']['abilities'][SPECIES] = {'base': [...], 'hidden': [...]}`; `%APPDATA%\Pokemon Anil\tm_compatibility_Partida_2.dat` = Marshal {SPECIES: [[MOVE, bool], ...]} (random TM compat, few per species). Bag = `save['bag'].get('@pockets')`, pocket 4 = MTs.
Move relearner: NPC event in Map047 ("Transición", child of Ruta 6); summary screen may also offer "Recordar Movimiento" (MUI plugin, Gen 9 setting). Cenizas Sagradas (CENIZASSAGRADAS) revives ONE perma-fainted party Pokémon because rule MODOASISTIDO is on (Plugins/Nuzlocke EX/004_Permafaint.rb).
Status 2026-12-11 12:14: 5 medallas (cap 54). Earlier: 4 medallas, cap 49, 702 caramelos raros, 5 muertos. Analysis given: Solgaleo (Cosmoem + Piedra Día), Goodra (Sliggoo at 50), Crobat (Golbat happiness), Hydreigon (55) as future upgrades.

Casino Azulona (Map039): slots pay ~4.96 coins per 3 wagered (positive EV, but slow). Voltorb Flip is free to play, level 1–8 (8: 2000–3500 coins/board); leaving the minigame resets to level 1. Prizes are Pikachu 3000, Corsola 5000, Scyther 7000, Porygon 10000 and Dratini 15000 coins, all at level 35. The coin seller sells 5000 coins for 100k $.
Voltorb bot (2026-12-11): `voltorb_bot.py [minutos]` in the pokemon-anil folder (screen read + SendInput, generator-weighted probabilities, log voltorb_bot.log, STOP file to stop). `voltorb_solver.py` is a manual solver and `voltorb_sim.py` simulates strategies. See [[automatizar-rapido-no-capturas]].

**Why:** Añil changes evolution methods/levels vs official games (e.g. Deino 36), so use the game's PBS, not internet data.
**How to apply:** PBS BaseStats order is HP,Atk,Def,Spe,SpA,SpD. Random abilities live in save['randomized_data']['abilities'][SPECIES] and follow ability_index on evolution. Happiness evos need 160.
