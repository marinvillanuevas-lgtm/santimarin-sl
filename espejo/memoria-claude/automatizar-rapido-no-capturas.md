---
name: automatizar-rapido-no-capturas
description: "For repetitive interactive tasks (game minigames, grinding) build a local script bot from the start, not screenshot-by-screenshot play; user wants max result per minute"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ba61d322-2551-4824-a1a2-af3d6093085f
  modified: 2026-12-11T13:27:14.328Z
---

When Santi asked me to play Voltorb Flip in Pokémon Añil (2026-12-11), I first played via computer-use screenshots (~50 coins/min). He interrupted: "no podemos estar aquí 3 horas... máximo de fichas en el menor tiempo". A local Python bot did ~600/min in good streaks (see [[pokemon-anil-lector]]).

**Why:** He values throughput and results over watching me play; each screenshot round trip costs ~10–20 s.
**How to apply:**
- For any repetitive in-game or UI task, propose straight away a local script that reads the screen and sends keys. Use computer-use only to explore and calibrate.
- Read the game's own code and assets first: exact rules, the board generator, sprite positions, original PNGs as templates.
- Model the probabilities from the real generator, and prove any strategy change by simulation before claiming it is better. A one-move lookahead did not beat greedy minimum risk.
- Build in safety: verify state (cursor, board) before every action, pause when the window loses focus, keep a STOP file, and never press confirm on an unrecognized screen.

Technical gotchas (Windows + mkxp/Essentials games):
- Send keys with SendInput using scancodes, with the window in the foreground; fast key presses can get dropped.
- The computer-use full-control red glow pollutes ImageGrab captures, so call `release_full_control` before a script captures the screen.
- `ShowWindow(SW_RESTORE)` un-maximizes the window; re-detect the game area whenever the window size changes.
- In PowerShell 5, `Set-Content -Encoding utf8` adds a BOM; rewrite the file from Python with `utf-8`.
- When the turn ends, the Claude app takes focus, so a background bot must pause rather than die.
