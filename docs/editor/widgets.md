---
title: "Widget Designer"
sidebar_position: 2
---

A Widget resource is a reusable control tree. The Designer edits that resource, while a Widget node mounts presentations in a scene. Keep the two responsibilities separate.

![Widget Designer: Hierarchy on the left, canvas in the center and Details on the right.](/img/widget-designer-en.png)

## Build a simple panel

Create or open a Widget resource from Project. Select its root CanvasPanel. Shift+A or the plus button in Hierarchy opens the native Add dialog; select a control compatible with the parent. Add a VerticalBox, then a TextBlock and Button inside it. Select each control and change its values in Details. Use a parent layout to distribute children instead of maintaining absolute coordinates for every button.

Choose an anchor preset for the VerticalBox. Inspect its position and size at several design resolutions. Fixed Canvas slots own the size; stretched slots use their anchor interval and offsets. Layout panels decide their children's final geometry. A visual translation is not a replacement for layout.

| Tool | Use |
| --- | --- |
| Q / G / R / S | Select, move, rotate, scale. |
| Grid, Snap | Visual reference and adjustment. Shift temporarily suspends snap; Ctrl forces it during a gesture. |
| Fit, Pan, Zoom | Navigate the design surface without changing resource content. |
| Panels | Restore or arrange docked panels. |
| Details | Edit actual control properties and reset values. |

A gesture is committed on release; Escape cancels. Invalid parents or locked controls must not be silently bypassed. In GridPanel, edit row, column and spans; UniformGridPanel uses single cells. In horizontal/vertical layouts, reorder children and use their supported sizing rules.

## Mount and test

Add a Widget scene node and create a presentation entry referring to the resource. Select camera targeting and input policy deliberately: a non-interactive HUD must not consume gameplay input. If the panel is interactive, configure its input mode and pause policy. Enter Play and check layout, visibility and focus. Test a second instance independently rather than assuming changes to one instance change the resource.

For animation, create an internal clip in Animations, add a track for a control and choose an explicit animatable property. Change keys, preview and save. Preview does not execute widget script. Use [Blueprint authoring](blueprint.md) for graph behavior; [control reference](../reference/widgets/index.md) describes capacity and defaults.
