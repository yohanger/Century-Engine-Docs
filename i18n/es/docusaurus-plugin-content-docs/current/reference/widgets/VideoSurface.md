---
title: "VideoSurface"
sidebar_position: 22
---

Presenta vídeo con ajustes multimedia. Fit usa las opciones de imagen; el volumen se limita a 0–1.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
| --- | --- |
| `assetId` | `""` |
| `fit` | `"contain"` |
| `volume` | `1` |
| `loop` | `false` |
| `muted` | `false` |
| `audioGroup` | `"ui"` |
| `stateVariable` | `""` |
| `preload` | `false` |
| `autoplay` | `false` |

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
| `mediaChanged` | `state:object` |
| `mediaLoaded` | `state:object` |
| `mediaPlayed` | `state:object` |
| `mediaPaused` | `state:object` |
| `mediaStopped` | `state:object` |
| `mediaEnded` | `state:object` |
| `mediaError` | `state:object` |

La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.

## Operaciones de propiedades relacionadas

[visibility](../blueprint/property-visibility--string.md), [enabled](../blueprint/property-enabled--boolean.md), [opacity](../blueprint/property-opacity--number.md), [translation](../blueprint/property-translation--vec2.md), [scale](../blueprint/property-scale--vec2.md), [angle](../blueprint/property-angle--number.md), [width](../blueprint/property-width--number.md), [height](../blueprint/property-height--number.md), [background](../blueprint/property-background--string.md), [hoverBackground](../blueprint/property-hoverBackground--string.md), [color](../blueprint/property-color--string.md), [border](../blueprint/property-border--string.md), [borderRadius](../blueprint/property-borderRadius--number.md), [corners](../blueprint/property-corners--string.md), [clip](../blueprint/property-clip--boolean.md), [boxShadow](../blueprint/property-boxShadow--string.md), [verticalAnchor](../blueprint/property-verticalAnchor--number.md), [canvasInsetLeft](../blueprint/property-canvasInsetLeft--number.md), [draggable](../blueprint/property-draggable--boolean.md), [dragMode](../blueprint/property-dragMode--string.md), [dragAxis](../blueprint/property-dragAxis--string.md), [dragBounds](../blueprint/property-dragBounds--boolean.md), [dragThreshold](../blueprint/property-dragThreshold--number.md), [returnOnCancel](../blueprint/property-returnOnCancel--boolean.md), [dragType](../blueprint/property-dragType--string.md), [dragData](../blueprint/property-dragData--json.md), [dropTarget](../blueprint/property-dropTarget--boolean.md), [dropType](../blueprint/property-dropType--string.md), [gestures](../blueprint/property-gestures--boolean.md), [longPressMs](../blueprint/property-longPressMs--number.md), [swipeThreshold](../blueprint/property-swipeThreshold--number.md), [fit](../blueprint/property-fit--string.md), [volume](../blueprint/property-volume--number.md), [loop](../blueprint/property-loop--boolean.md), [muted](../blueprint/property-muted--boolean.md), [audioGroup](../blueprint/property-audioGroup--string.md), [assetId](../blueprint/property-assetId--asset--video.md), [preload](../blueprint/property-preload--boolean.md), [autoplay](../blueprint/property-autoplay--boolean.md).
