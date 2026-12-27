---
title: "ListView"
sidebar_position: 31
---

Presenta una colección con layout de filas o proyectado y plantilla opcional de elemento. RowHeight es al menos uno; selectedIndex se limita desde -1 hasta el último elemento.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
| --- | --- |
| `items` | `[]` |
| `itemTemplate` | `""` |
| `itemVariants` | `[]` |
| `rowHeight` | `32` |
| `scrollOffset` | `0` |
| `layoutMode` | `"rows"` |
| `selectable` | `false` |
| `selectedIndex` | `-1` |
| `rowBackground` | `"transparent"` |
| `selectedBackground` | `"#36526e"` |
| `markerBorder` | `"2px solid #fff"` |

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
| `pick` | `index:number` |
| `highlight` | `index:number` |
| `dragStart` | `payload:object` |
| `dragMove` | `payload:object` |
| `dragEnd` | `payload:object` |
| `dragCancel` | `payload:object` |
| `drop` | `payload:object` |
| `dropRejected` | `payload:object` |
| `longPress` | `payload:object` |
| `swipe` | `payload:object` |

La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.

## Operaciones de propiedades relacionadas

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [scrollOffset](../blueprint/property-scrollOffset--number.md), [fontSize](../blueprint/property-fontSize--number.md), [fontFamily](../blueprint/property-fontFamily--string.md), [fontAsset](../blueprint/property-fontAsset--asset--font.md), [fontWeight](../blueprint/property-fontWeight--string.md), [textAlign](../blueprint/property-textAlign--string.md), [textVerticalAlign](../blueprint/property-textVerticalAlign--string.md), [focusable](../blueprint/property-focusable--boolean.md), [tabIndex](../blueprint/property-tabIndex--number.md), [locKey](../blueprint/property-locKey--string.md), [textShadow](../blueprint/property-textShadow--string.md), [fontStyle](../blueprint/property-fontStyle--string.md), [lineHeight](../blueprint/property-lineHeight--number.md), [items](../blueprint/property-items--array.md), [rowHeight](../blueprint/property-rowHeight--number.md), [layoutMode](../blueprint/property-layoutMode--string.md), [selectable](../blueprint/property-selectable--boolean.md), [selectedIndex](../blueprint/property-selectedIndex--number.md), [rowBackground](../blueprint/property-rowBackground--string.md), [selectedBackground](../blueprint/property-selectedBackground--string.md), [markerBorder](../blueprint/property-markerBorder--string.md).
