---
title: "Physics and level construction"
sidebar_position: 8
---

## Separate visual geometry from simulation

Use StaticBody3D for immovable collision geometry, RigidBody3D for dynamically simulated objects, and CharacterBody3D for controlled movement. A CollisionShape3D belongs to a compatible body or Area3D; it is not another body. Triangular mesh collision requires a static body and source mesh.

The physics system advances at fixed intervals. Game scripts using `_physics_process` execute before the Jolt step. Work that should occur at the simulation frequency belongs in that callback instead of relying on the display frame rate. See [execution order](../fundamentals/execution-order.md).

Area3D monitors physical overlaps. Trigger is a configured gameplay action region. These systems may be placed near the same door but have different responsibilities.

## Level design

Mesh3D represents editable visible geometry through Mesh Filter. Subtract and Mesh Subtract define cuts, not solid objects. Decals project images onto compatible surfaces. Terrain tools own relief data, Road uses control points, and Nature represents individual procedural vegetation or rocks.

Water surfaces and FluidContainer3D vessels are different entities. The former supports ocean, rectangular, circular and river variants; the latter represents bounded liquid in a vessel. Do not use a vessel as a substitute for a terrain-scale water surface.

For individual restrictions consult the [node reference](../reference/nodes/index.md).
