---
title: "Find your way around the editor"
sidebar_position: 3
---

When you open a project, the main window presents the scene you are editing. You will spend most of your time between the central Viewport, the scene tree and the Inspector. The screenshot below shows these areas in the initial desktop arrangement. The panels are dockable: a saved workspace may look different.

![Figure 1. The editor with the example project open: tools on the left, viewport in the center, Scene and Inspector on the right, Project at the bottom.](/img/editor-workspace-en.png)

## Read the workspace

**1. Menu bar.** File and Edit contain document operations; Create opens the creation tools; Game and Scripting provide gameplay and code tools. Window is the entry point for workspace tools.

**2. Toolbar and viewport tools.** Choose the active tool and the view arrangement here. A transform gizmo operates on the selected object; changing the viewport camera is not the same as moving a Camera3D in the scene.

**3. Viewport.** This is your view of the level. The grid and colored spatial axes help you locate the world origin. Editor markers and collision guides help select and inspect objects; they do not become part of the exported graphics.

**4. Scene.** The Scene panel contains the hierarchy. Indentation represents a parent-child relationship. Select a row to work on that object, or expand a parent to reveal its children. Moving a child to a different parent changes its relationship to the hierarchy.

**5. Inspector.** The Inspector follows the current selection. It shows the properties belonging to the selected node or resource. Two nodes of the same type can have different values.

**6. Project and Console.** Project is the browser for assets and documents such as meshes, materials, scripts and widgets. Console shows messages and diagnostics. They share the lower dock in the initial arrangement; switch the active tab to change tools.

## Try it: select, inspect, change

Open a First Person project. Locate the player's root in Scene and select it. Observe the Inspector before changing anything. Expand the player and select its Camera3D child; the Inspector now displays camera properties, rather than those of the body. Select the directional light from the scene tree. Observe its transform and illumination properties. Return to the player root. This is how the tree, selection and Inspector cooperate.

When you move a panel by its header, you are editing the workspace, not the game. If a panel is missing, use Window to locate it or restore the default layout. Figure 1 shows the default layout with one project open, not every possible configuration.

Continue with [your first scene](first-scene.md). For the specialized tools, see [Widget Designer](../editor/widgets.md), [Blueprint](../editor/blueprint.md) and [Event Editor](../editor/events.md).
