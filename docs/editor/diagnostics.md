---
title: "Diagnosing a project"
sidebar_position: 5
---

Start by reproducing one problem in a saved copy of the project. Keep the initial scene, input action and resource identities known. Do not change a render profile, physical shape and gameplay script simultaneously: the resulting test cannot distinguish which change caused the improvement.

![Console panel with its source, warning and error filters.](/img/console-en.png)

| Symptom | First checks |
| --- | --- |
| Player cannot move | Player prefab root, camera, active body, input action, focus and control mode. |
| Character falls through a floor | Body ownership, shape, dimensions, collision settings. |
| Event does not execute | Active page, eligibility, trigger, foreground occupancy and target validity. |
| Blueprint compile fails | Resource, graph, node and pin; check type compatibility and reference identity. |
| Widget does not respond | Presentation camera, visibility, input mode and actual control instance. |
| Export disabled | Desktop host platform, architecture, selected scenes and Windows template availability. |

A successful save is not a successful compilation. A successful compile is not a successful game session. A visible editor helper is not a rendered or physical object in the distributed game. A current reference must belong to the active runtime session. Read Console details before changing the project.

Use the [execution order](../fundamentals/execution-order.md) to investigate temporal behavior. For performance, use [performance diagnosis](../systems/optimization.md) rather than changing every quality setting at once.
