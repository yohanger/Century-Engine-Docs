---
title: "Export a game"
sidebar_position: 2
---

![Build configuration and output workflow.](/img/export-flow-en.svg)

The game export builds a standalone player from selected scenes and resources. Exporting a scene to another engine is a different feature: the Godot 4 exporter is deprecated and does not receive newer gameplay features.

| Destination in the selector | Availability in the inspected host policy |
| --- | --- |
| Linux x86-64 | Matching Linux desktop host with export capability; AppImage. |
| Windows x86-64 | Matching Windows desktop host with export capability and available Windows template; executable directory. |
| macOS | Listed target, but not supported by this host policy. |
| Web | Listed target, but not enabled by this desktop export policy. Internal Web Runtime is not a public Web export guarantee. |

Open the game export dialog. Choose a supported destination, include the scenes to be shipped, and put the starting scene first. Configure title, game version, window mode, width and height when applicable, icon and splash. The first scene in the list starts the game; include resource and scene dependencies. Resolve diagnostic messages before exporting. On Windows, verify the template; distribute the entire executable directory and dependencies. On Linux, the player artifact is AppImage; the editor's deb package is not a game export format.

After exporting, test a fresh launch outside the editor. Check startup, movement, interactions, save/load, audio, UI and exit. Test on the intended target system. A successful Play session does not certify the exported artifact. This manual does not claim a successful platform build without evidence.
