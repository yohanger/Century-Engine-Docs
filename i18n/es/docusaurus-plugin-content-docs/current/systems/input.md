---
title: "Input Map"
sidebar_position: 9
---

Input Map separa la entrada física de la acción de gameplay. Por ejemplo, move_forward puede activarse mediante W, arriba o un eje del mando. Normalmente un script consulta la acción, por lo que reasignar una tecla no exige cambiar la lógica de movimiento.

![Mapa de entrada: acciones a la izquierda y asignaciones de la acción elegida a la derecha.](/img/input-map-es.png)

| Acción | Tokens integrados predeterminados |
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
| ui_phone / ui_inventory / ui_pause | Sin asignación predeterminada |

Estos son valores integrados, no una garantía sobre las asignaciones de un proyecto concreto; Empty comienza sin asignaciones intencionalmente. Las acciones integradas se reasignan pero no se eliminan. El mapa admite hasta 128 acciones y 12 asignaciones por acción. La zona muerta predeterminada del mando es 0.25. Los nombres comienzan con letra o guion bajo y contienen hasta 40 letras, dígitos o guiones bajos.

`pressed` consulta el estado actual; `justPressed` y `justReleased` consultan flancos. `strength` es analógico y `axis` resta la acción negativa de la positiva. `vector` proporciona un valor acotado de dos ejes. Los scripts de nodo reciben una vista de entrada contextual; la política de entrada y el modo de control pueden suprimir una entrada válida. Consulta [InputApi](../reference/api/input.md).
