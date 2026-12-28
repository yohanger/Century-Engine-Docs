---
title: "Build your first scene"
sidebar_position: 4
---

Begin in the First Person project. Keep the existing player prefab and directional light. Build a small room with a floor and one wall before attempting a complete level.

![The door collision shape selected in the example. The Inspector shows its BoxShape3D and size.](/img/physics-body-en.png)

1. Create a StaticBody3D and give it a clear name such as Floor. Add a Mesh3D child and choose a box through Mesh Filter. The mesh describes what you see.
2. Add a CollisionShape3D directly under the body. Use a box with dimensions that correspond to the floor's visible dimensions. The shape describes what blocks the player. Place the top of the floor below the player; do not move the player inside the collision volume.
3. Repeat the arrangement for a wall. Use a Node3D to organize independent objects when a shared transform is useful, rather than creating a second physics body solely for grouping.
4. Save and enter Play. Test movement and a collision with the wall. Stop Play before editing the scene again.

![Scene panel: each body contains its collision shape and its visible mesh.](/img/scene-hierarchy-en.png)

If the player falls, check the collision shape, its body and whether it is enabled; do not try to repair collision by adding another material. If the player does not move, verify the native player, active camera, action bindings and input focus. See [input actions](../systems/input.md) and [physics](../systems/physics.md).

This is an editor exercise with an expected result, not a report of an executed project.
