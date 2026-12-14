---
title: "Test your game"
sidebar_position: 4
---

Use the same test sequence in Play and in an exported game. Record observed behavior instead of marking a test successful merely because the project opened.

| Test | Expected observation |
| --- | --- |
| Fresh start | Correct scene, player and camera; no duplicate player. |
| Walk and collide | Floor supports the player; wall blocks it. |
| Read the note | Message appears and the state changes once. |
| Attempt exit before pickup | Locked response, no successful exit. |
| Pick up key twice | Inventory changes only as intended; no unintended duplication. |
| Open exit | Visual and physical states agree. |
| Save and load | Progress and world state match the checkpoint. |
| UI | Correct instance, visibility, layout and input ownership. |
| Interrupted presentation | No orphaned interaction or stuck control mode. |
| Export launch and exit | Game starts and terminates without relying on the editor. |

These are test cases and acceptance expectations. No PASS result is implied. Keep the exact engine version, hardware, platform, renderer and observed error when recording results.
