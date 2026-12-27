---
title: "InventoryGrid"
sidebar_position: 30
---

Presenta ranuras de inventario. El modelo admite inventario local o del host. Los items del host no se editan mediante la propiedad local items. Slots se limita a 1–120, cellMin a 24–512 y gap a 0–64.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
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

## Eventos Blueprint

| Evento | Salidas de datos |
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

La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.

## Operaciones de propiedades relacionadas

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [scrollOffset](../blueprint/property-scrollOffset--number.md), [fontSize](../blueprint/property-fontSize--number.md), [fontFamily](../blueprint/property-fontFamily--string.md), [fontAsset](../blueprint/property-fontAsset--asset--font.md), [fontWeight](../blueprint/property-fontWeight--string.md), [textAlign](../blueprint/property-textAlign--string.md), [textVerticalAlign](../blueprint/property-textVerticalAlign--string.md), [focusable](../blueprint/property-focusable--boolean.md), [tabIndex](../blueprint/property-tabIndex--number.md), [locKey](../blueprint/property-locKey--string.md), [textShadow](../blueprint/property-textShadow--string.md), [fontStyle](../blueprint/property-fontStyle--string.md), [lineHeight](../blueprint/property-lineHeight--number.md), [items](../blueprint/property-items--array.md), [slots](../blueprint/property-slots--number.md), [cellMin](../blueprint/property-cellMin--number.md), [gap](../blueprint/property-gap--number.md), [selectedSlot](../blueprint/property-selectedSlot--number.md), [slotBackground](../blueprint/property-slotBackground--string.md), [slotBorder](../blueprint/property-slotBorder--string.md), [selectedSlotBackground](../blueprint/property-selectedSlotBackground--string.md).
