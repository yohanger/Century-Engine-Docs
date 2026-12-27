---
title: "Slider"
sidebar_position: 20
---

Representa un control numérico. El modelo fuerza max a ser al menos min, limita value a ese intervalo y normaliza step a un valor no negativo.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
| --- | --- |
| `min` | `0` |
| `max` | `1` |
| `value` | `0` |
| `step` | `0` |
| `trackColor` | `"#30343a"` |
| `fillColor` | `"#629bc6"` |
| `thumbColor` | `"#dddddd"` |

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
| `changed` | `value:number` |
| `drop` | `payload:object` |
| `dropRejected` | `payload:object` |

La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.

## Operaciones de propiedades relacionadas

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [focusable](../blueprint/property-focusable--boolean.md), [tabIndex](../blueprint/property-tabIndex--number.md), [min](../blueprint/property-min--number.md), [max](../blueprint/property-max--number.md), [value](../blueprint/property-value--number.md), [step](../blueprint/property-step--number.md), [trackColor](../blueprint/property-trackColor--string.md), [fillColor](../blueprint/property-fillColor--string.md), [thumbColor](../blueprint/property-thumbColor--string.md).
