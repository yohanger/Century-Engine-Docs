---
title: "ProgressBar"
sidebar_position: 24
---

Muestra progreso normalizado; value se limita al intervalo de cero a uno.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
| --- | --- |
| `value` | `0` |
| `trackColor` | `"#30343a"` |
| `fillColor` | `"#629bc6"` |
| `shape` | `"bar"` |
| `thickness` | `10` |
| `startAngle` | `-90` |
| `sweepAngle` | `360` |

## Eventos Blueprint

| Evento | Salidas de datos |
| --- | --- |
| `click` | `pointer:object` |
| `doubleClick` | `pointer:object` |
| `hovered` | `pointer:object` |
| `unhovered` | `pointer:object` |
| `pressed` | `pointer:object` |
| `released` | `pointer:object` |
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

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [value](../blueprint/property-value--number.md), [trackColor](../blueprint/property-trackColor--string.md), [fillColor](../blueprint/property-fillColor--string.md), [shape](../blueprint/property-shape--string.md), [thickness](../blueprint/property-thickness--number.md), [startAngle](../blueprint/property-startAngle--number.md), [sweepAngle](../blueprint/property-sweepAngle--number.md).
