---
title: "Navigation workflow"
sidebar_position: 4
---

Navigation derives traversable regions from physical geometry. A visual floor without a suitable collider cannot become navigable merely by assigning a material.

![Baked navigation in the example room. The green area is walkable and leaves out the tables and walls.](/img/navigation-en.png)

1. Put Mesh3D and a CollisionShape3D under a StaticBody3D, or use Terrain. For an imported triangulated surface use an explicit compatible TriMesh source on a static body. Decide whether each shape should affect navigation.
2. Add Navigation and cover the area where routes are needed. Its world AABB includes the inherited transform; it is not a collision body.
3. In Agent, match radius, height, step and slope to the moving character. In Generation, set resolution and layers. Smaller cells require more queries and memory.
4. Bake Navigation. The `.navmesh` resource is stored in Assets/Navigation. Clear disconnects the map without deleting its asset. P toggles visibility; it does not bake. Walkable is the sampled surface, Clearance identifies rejects, Cells shows cells and connections.
5. Rebake when input signatures become invalid. An old map without the required signature is not certified current. Amber may denote stale data; do not treat it as a usable current map.

## Runtime generation

| Mode | Responsibility |
| --- | --- |
| Static | Fixed baked asset. |
| Dynamic Modifiers Only | Temporary occupancy; default mode. |
| Dynamic | Localized regeneration during play. |

Affect Navigation and Participation determine whether compatible bodies and shapes contribute static geometry or dynamic obstacles. Moving boxes do not necessarily require a full rebake; their occupancy can change while playing. Editor preview does not certify the live regenerated surface. For Move To in Navigation mode, choose Exact or Nearest Reachable; the latter defaults to a search radius of 2 m, with range 0.5–10 m. The original goal is preserved, and failure is possible when there is no complete route.

Do not bake inside a prefab draft or a linked scene instance. Use the editable source scene. See [Navigation node](../reference/nodes/navigation.md) and [navigation API](../reference/api/navigation.md).

## When a box moves during Play

The Navigation Volume's Runtime Generation policy distinguishes Static, Dynamic Modifiers Only (default) and Dynamic. A physical obstacle can update occupancy without rebuilding every region; Dynamic allows localized regeneration. A visual mesh without collision is not sufficient to block navigation. The editor's preview does not show every live regenerated surface. For route failures, inspect the agent dimensions, destination policy and current baked asset before rebuilding.
