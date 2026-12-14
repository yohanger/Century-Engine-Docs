---
title: "AudioSource"
sidebar_position: 21
---

Proporciona una fuente de audio perteneciente al widget. El volumen se limita a 0–1; loop y muted son booleanos. No es un nodo Audio de escena.

Capacidad de hijos directos: 0.

## Propiedades iniciales específicas

| Propiedad | Valor inicial declarado |
| --- | --- |
| `assetId` | `""` |
| `volume` | `1` |
| `loop` | `false` |
| `muted` | `false` |
| `audioGroup` | `"ui"` |
| `stateVariable` | `""` |

## Eventos Blueprint

| Evento | Salidas de datos |
| --- | --- |
| `mediaChanged` | `state:object` |
| `mediaLoaded` | `state:object` |
| `mediaPlayed` | `state:object` |
| `mediaPaused` | `state:object` |
| `mediaStopped` | `state:object` |
| `mediaEnded` | `state:object` |
| `mediaError` | `state:object` |

La tabla enumera descriptores registrados; la entrega de un evento concreto requiere un control elegible y el estado de entrada o multimedia correspondiente.

## Operaciones de propiedades relacionadas

[enabled](../blueprint/property-enabled--boolean.md), [assetId](../blueprint/property-assetId--asset--audio.md), [volume](../blueprint/property-volume--number.md), [loop](../blueprint/property-loop--boolean.md), [muted](../blueprint/property-muted--boolean.md), [audioGroup](../blueprint/property-audioGroup--string.md).
