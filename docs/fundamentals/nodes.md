---
title: "Nodes, scenes and prefabs"
sidebar_position: 2
---

## Composition

A Node organizes identity, children, scripts and signals. Node3D adds a spatial transform. The parent-child relationship organizes scene objects; it is not the same thing as a registered type's inheritance. For example, AnimationTree specializes Mesh3D, but may be placed inside a different scene hierarchy.

![Add Node window: node types, search and information.](/img/add-node-en.png)

Use a physical body with a compatible CollisionShape3D for collisions, and a Mesh3D for visible geometry. A visible mesh is not automatically equivalent to a physical shape. An Area3D monitors physical overlaps, whereas a Trigger is intended to activate configured gameplay actions.

## Linked scenes and prefabs

A linked scene instance points to a source scene; edit the linked content at its source. Cyclic references are invalid. Prefabs are reusable resources with a single root. Prefab Mode suspends the active scene and mounts the prefab tree in the same editor. It does not create a second persistent scene. Returning restores the scene context, cameras and valid selection.

The prefab draft has an independent editing history. Publishing a revision may reset the suspended scene's history to avoid restoring outdated snapshots. Play and operations specific to scenes or terrain are restricted in Prefab Mode. Dragging another prefab into that context incorporates its tree rather than establishing a nested link; self-reference is rejected.

The editor catalog projects productive node definitions. Category names are not node types. Some legacy types remain readable without appearing in Add Node: `group`, `primitive` and `spawn`. Terrain and scene instances use specialized creation paths.

## Project data

The project uses a `project.lfproj` manifest and independent resources. Incremental working-copy publication and confirmed project persistence are distinct responsibilities. Avoid editing identifiers or file formats from assumptions; use the corresponding editor tools.

See the [node reference](../reference/nodes/index.md) and [execution order](execution-order.md).
