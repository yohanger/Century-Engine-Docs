---
title: "Glossary"
sidebar_position: 5
---

**Node.** A scene entity with registered behavior. Node3D adds a spatial transform. Not every node is a mesh or a physics body.

**Scene.** A saved tree of authored objects and scene-specific configuration. Opening or instantiating a scene is different from opening a project.

**Prefab.** A reusable authored object hierarchy. A runtime instance has its own identity and may be destroyed independently of its source.

**Asset.** A resource referenced by the project, such as a mesh, material, audio clip, script or Widget.

**Handle.** A live reference exposed to scripting. Its validity depends on the session and the mounted object.

**Event page.** A set of conditions, trigger, graphics, behavior and commands. The last eligible page takes priority.

**Signal.** A notification routed through a defined signal authority. Emitting a signal is not the same as invoking an unrelated engine operation.

**Widget / control.** A Widget is a resource and may have runtime instances; a control belongs to its resource tree. A scene Widget node mounts presentations.

**Slot.** A parent-owned layout record for a child control. It can determine geometry independently of the child's desired size.

**Blueprint pin.** A typed data or execution endpoint. A graph connection is valid only when direction and types are compatible.

**Host.** The adapter that provides environment and world operations to a reusable runtime system.

**Fixed step.** A physics update interval independent of displayed frame rate.

**Chunk.** A spatially bounded unit of a system, such as scene streaming or geometry processing. Different chunk systems do not share an interchangeable identity.
