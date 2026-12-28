---
title: "First-person gameplay and navigation"
sidebar_position: 6
---

The First Person template uses an ordinary prefab with CharacterBody3D at its root. CollisionShape3D, Camera3D and the screen Widget are its direct children. The physical body is the moving root, not a separate visual wrapper that remains stationary. Scripts identify the child camera by its type rather than by a particular name.

![The example running in Play Mode.](/img/play-mode-en.png)

HUD, Crosshair, Interaction Prompt and Held Actions are presentation entries associated with the player camera. Specific camera entries take priority over active, then global entries. The initial player entries do not capture input or pause simulation. Existing projects keep their authored resources; opening a project does not automatically replace its player prefab.

Empty projects initially have unbound Input Map actions. The FPS scripts use named actions such as `move_forward`, `move_back`, `move_left`, `move_right`, `run`, `jump`, `crouch`, `interact`, `drop` and `throw`. An unbound action is not a physical motion defect. Check action bindings, focus, input capture, camera assignment and the active body when diagnosing movement.

## Navigation

Navigation bakes samples within a region using suitable scene geometry and physical information. The green preview represents sampled NavGrid cells, not a continuous Recast navigation mesh. Pressing `P` without modifiers or using the Show menu toggles the preview; it does not bake. Changes to bake inputs invalidate the previous result. Older unsigned maps require rebaking before they can be regarded as verified inputs.

See [CharacterBody3D](../reference/nodes/characterbody3d.md) and [Navigation](../reference/nodes/navigation.md).


For current generation modes and dynamic obstacles see [Navigation workflow](../editor/navigation.md).
