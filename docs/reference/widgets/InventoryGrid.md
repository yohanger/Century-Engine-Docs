---
title: "InventoryGrid"
sidebar_position: 30
---

Presents inventory slots. The model supports local or host inventory. Host-owned items are not editable through the local items property. Slots are clamped to 1–120, cellMin to 24–512 and gap to 0–64.

Direct child capacity: 0.

## Type-specific initial properties

| Property | Declared initial value |
| --- | --- |
| `items` | `[]` |
| `inventorySource` | `"local"` |
| `slots` | `12` |
| `cellMin` | `64` |
| `gap` | `8` |
| `scrollOffset` | `0` |
| `selectedSlot` | `-1` |
| `slotBackground` | `""` |
| `slotBorder` | `""` |
| `selectedSlotBackground` | `""` |

## Blueprint events

| Event | Data outputs |
| --- | --- |
| `click` | `pointer:object` |
| `doubleClick` | `pointer:object` |
| `hovered` | `pointer:object` |
| `unhovered` | `pointer:object` |
| `pressed` | `pointer:object` |
| `released` | `pointer:object` |
| `focus` | — |
| `blur` | — |
| `changed` | `value:array` |
| `move` | `payload:object` |
| `drop` | `payload:object` |
| `dropRejected` | `payload:object` |

The table lists registered descriptors; delivery of a particular event requires an eligible control and runtime input or media state.

## Related property operations

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [scrollOffset](../blueprint/property-scrollOffset--number.md), [fontSize](../blueprint/property-fontSize--number.md), [fontFamily](../blueprint/property-fontFamily--string.md), [fontAsset](../blueprint/property-fontAsset--asset--font.md), [fontWeight](../blueprint/property-fontWeight--string.md), [textAlign](../blueprint/property-textAlign--string.md), [textVerticalAlign](../blueprint/property-textVerticalAlign--string.md), [focusable](../blueprint/property-focusable--boolean.md), [tabIndex](../blueprint/property-tabIndex--number.md), [locKey](../blueprint/property-locKey--string.md), [textShadow](../blueprint/property-textShadow--string.md), [fontStyle](../blueprint/property-fontStyle--string.md), [lineHeight](../blueprint/property-lineHeight--number.md), [items](../blueprint/property-items--array.md), [slots](../blueprint/property-slots--number.md), [cellMin](../blueprint/property-cellMin--number.md), [gap](../blueprint/property-gap--number.md), [selectedSlot](../blueprint/property-selectedSlot--number.md), [slotBackground](../blueprint/property-slotBackground--string.md), [slotBorder](../blueprint/property-slotBorder--string.md), [selectedSlotBackground](../blueprint/property-selectedSlotBackground--string.md).
