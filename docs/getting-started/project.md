---
title: "Create your first project"
sidebar_position: 2
---

Century's project templates create the initial content and game settings. They do not lock you into a genre: after creation, the project's own settings and resources are authoritative.

![New Project dialog in the Hub.](/img/new-project-en.png)

| Template | Initial content | When to use it |
| --- | --- | --- |
| Empty | No objects, camera, sample records or input bindings | Learn composition from scratch or bring your own gameplay. |
| First Person | Directional light, player prefab and native presentation resources | Build a first-person narrative game. |
| Classic empty (compatibility) | Directional light and main camera | Understand older projects. Not the recommended starting point for this tutorial. |

For the [first narrative game](../tutorials/narrative.md), use First Person. Open the Hub, create a project, choose the template and a renderer. Choose an appropriate location for your project and confirm creation. When the editor opens, inspect the hierarchy and save the initial project before changing assets. Keep an independent copy of a saved project before testing disruptive changes.

An Empty project is intentionally empty. A blank viewport or an unassigned input action is not evidence of a rendering or physics failure. A First Person project has a native player arrangement; do not add a second player or a legacy Spawn node just to begin Play.

The engine repository's distribution configuration targets x86-64 Windows (NSIS installer or portable editor) and Linux (AppImage or deb). It does not establish minimum RAM/GPU requirements or certify installation on all systems. Use an existing engine distribution matching your operating system. See [game distribution](../distribution/game.md) for the distinct game export capabilities.
