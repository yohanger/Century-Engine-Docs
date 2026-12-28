---
title: "Physics and level construction"
sidebar_position: 8
---

## Separate visual geometry from simulation

Use StaticBody3D for immovable collision geometry, RigidBody3D for dynamically simulated objects, and CharacterBody3D for controlled movement. A CollisionShape3D belongs to a compatible body or Area3D; it is not another body. Triangular mesh collision requires a static body and source mesh.

![A CollisionShape3D selected in the viewport.](/img/physics-body-en.png)

The physics system advances at fixed intervals. Game scripts using `_physics_process` execute before the Jolt step. Work that should occur at the simulation frequency belongs in that callback instead of relying on the display frame rate. See [execution order](../fundamentals/execution-order.md).

Area3D monitors physical overlaps. Trigger is a configured gameplay action region. These systems may be placed near the same door but have different responsibilities.

## Level design

Mesh3D represents editable visible geometry through Mesh Filter. Subtract and Mesh Subtract define cuts, not solid objects. Decals project images onto compatible surfaces. Terrain tools own relief data, Road uses control points, and Nature represents individual procedural vegetation or rocks.

Water surfaces and FluidContainer3D vessels are different entities. The former supports dripping plane, ocean, lake, pond, river and puddle variants; the latter represents bounded liquid in a vessel. Do not use a vessel as a substitute for a terrain-scale water surface.

Water has no body or collision. RigidBody3D objects float or sink depending on their mass and the volume of their shapes, and the character wades or swims; `swim` disables swimming for each water. A river with a source keeps its flow and can fall as a waterfall. There is no swimming in the dripping plane or the puddle.

For individual restrictions consult the [node reference](../reference/nodes/index.md).
