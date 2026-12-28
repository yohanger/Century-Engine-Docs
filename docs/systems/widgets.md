---
title: "Century Widgets"
sidebar_position: 3
---

![Anchor presets of the selected control in Details.](/img/widget-anchors-en.png)

## Resource and instance

A `.widget` resource describes a tree of controls. A Widget node presents resources through entries; each presentation has its own runtime instance. The resource is not itself a scene node. This distinction matters when referencing a control from Blueprint or changing the visibility of one instance.

The default resource has a CanvasPanel root, design resolution 1280 × 720, fit scaling, scale 1 and zero safe-zone offsets. Controls with children organize other controls; leaf controls do not accept children. See [control reference](../reference/widgets/index.md).

## Layout ownership

A slot describes how a parent lays out a child. Canvas anchors are normalized coordinates between 0 and 1; offsets describe its placement or dimensions according to the anchor configuration. Alignment and auto-size change the result. Fixed dimensions on a non-auto-sized Canvas slot belong to that slot, not to a competing width field on the child. Layout panels may control a child's final size; changing its desired width is not always an effective way to resize it.

HorizontalBox and VerticalBox can use auto or fill slots with weights. GridPanel uses rows, columns and spans; UniformGridPanel fixes spans to one. The root and the parent layout determine the resulting control rectangle.

## Presentation in gameplay

Widget nodes support screen and world presentation. Entries have stable identities, resource references, camera targeting, visibility, opacity, input mode and pause settings. The default entry is non-interactive, uses game input and does not pause. World surface defaults are a 1024 × 576 draw size, 1.6 × 0.9 world size, centered pivot, single-sided rendering and interaction distance 5. The model normalizes dimensions, but runtime visibility and input eligibility still depend on the host.

Camera modes select an active, specific or global presentation. A resource can exist without being visible on the current camera. An instance can be destroyed while its resource remains available.

## Layout example

For a menu that should remain centered, place a container inside the root CanvasPanel and choose anchors and alignment for the desired placement. Use VerticalBox to organize buttons, instead of independently positioning every button. Check the final layout at several resolutions. This is a design example, not a validated project.

Use [Blueprint](blueprint.md) to connect a control event to behavior without conflating the resource definition with an instance.

## Corners and pointer

`corners` selects which sides use `borderRadius`: `all`, `top`, `bottom`, `left` or `right`. With `clip` enabled, the content is also clipped to that shape. `hoverBackground` sets the background while the pointer is over the control.

Presentation roles include `gameOver`, `phoneNotification` and `book`. See [In-game phone and PC](devices.md).
