---
title: "Input Map"
sidebar_position: 9
---

Input Map separates the physical input from the gameplay action. For example, move_forward can be triggered by W, Up or a controller axis. A script should normally query the action, so reassigning the key does not require editing movement logic.

![Input Map: actions on the left, bindings of the selected action on the right.](/img/input-map-en.png)

| Action | Built-in default tokens |
| --- | --- |
| move_forward | `KeyW`, `ArrowUp`, `PadLY-` |
| move_back | `KeyS`, `ArrowDown`, `PadLY+` |
| move_left | `KeyA`, `ArrowLeft`, `PadLX-` |
| move_right | `KeyD`, `ArrowRight`, `PadLX+` |
| run | `ShiftLeft`, `ShiftRight`, `Pad10` |
| jump | `Space`, `Pad0` |
| crouch | `KeyC`, `ControlLeft`, `Pad11` |
| interact | `KeyE`, `Enter`, `NumpadEnter`, `Space`, `Pad2` |
| drop | `KeyG`, `Pad1` |
| throw | `KeyT` |
| gp_use / gp_store / gp_draw | `KeyF` / `KeyR` / `KeyQ` |
| ui_up / ui_down | `KeyW`, `ArrowUp`, `Pad12` / `KeyS`, `ArrowDown`, `Pad13` |
| ui_left / ui_right | `KeyA`, `ArrowLeft`, `Pad14` / `KeyD`, `ArrowRight`, `Pad15` |
| ui_cancel | `Escape`, `Backspace`, `Pad1` |
| ui_phone / ui_inventory / ui_pause | Unbound by default |

These are built-in defaults, not a guarantee of an individual project's bindings; Empty intentionally starts unbound. Built-in actions can be reassigned but not deleted. The map supports at most 128 actions and 12 bindings per action. Default controller deadzone is 0.25. Action names start with a letter or underscore and contain up to 40 letters, digits or underscores.

`pressed` queries current state; `justPressed` and `justReleased` query edges. `strength` is analog, and `axis` subtracts the negative action from the positive action. `vector` provides a bounded two-axis value. Node scripts receive a scoped input view; input policy and control mode can suppress otherwise valid input. See [InputApi](../reference/api/input.md).
