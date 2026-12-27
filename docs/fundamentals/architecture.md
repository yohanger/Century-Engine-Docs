---
title: "Engine architecture"
sidebar_position: 4
---

Century uses a layered modular monolith. Modules are not microservices: a module boundary does not imply process isolation or asynchronous execution.

| Layer | Responsibility |
| --- | --- |
| Bootstrap | Minimal entry point and deferred editor composition. |
| Foundation | Shared lifecycle and data contracts; no dependency on editor or runtime. |
| Project Hub | Project library, preferences and requests to open projects. |
| Editor | Authoring tools and scene editing through the host. |
| Runtime | Scene execution, simulation and rendering integration. |
| Desktop main process | IPC, windows and bounded renderer recovery. |

## Two programs and one shared engine

| Part | Folder | Responsibility |
| --- | --- | --- |
| Century-Editor | `apps/century-editor` | The program used to create the game. |
| Century-Runtime | `apps/century-runtime` | The program that runs the exported game. |
| Engine | `engine` | Shared by both; it depends on neither. |

`GameRuntime` is the running game. The editor Play button and the exported game both use it. “Play Mode” only names the editor panel.

The Hub does not need to load the entire graphics engine to list projects. The editor and exported runtime share runtime capabilities through explicit hosts. A host adapts the engine's needs to the environment; the runtime does not import authoring or Hub code.

Events owns event compilation and cooperative execution, not the implementation of physical bodies or cameras. Blueprint provides typed graph infrastructure; Widgets is a consumer. TriangHor simplifies geometry, and LOD selects representations; GPU resources belong to the rendering consumer.

A failed operation and a crashed renderer are different fault domains. Recovery of a renderer is bounded; it does not guarantee recovery of GPU, operating system, main-process or out-of-memory failure. Do not interpret deferred imports as fault isolation between processes.

See [runtime execution](execution-order.md) and [runtime integration and scripting](../systems/scripting.md).
