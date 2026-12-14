---
title: "Audio source"
sidebar_position: 38
---

Reproduce clips mediante fuentes espaciales o audio UI no espacial. Asigna un clip válido y configura reproducción; la atenuación por distancia corresponde al modo espacial.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `audio` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Audio |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `audio3d` | Sonido espacial con atenuación. |
| `audioui` | Sonido UI no espacial. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.clip` | `""` | Recurso de audio |
| `props.group` | `"ambient"` | Grupo inicial 3D; UI usa ui |
| `props.mode` | `"3d"` | Modo inicial 3D; UI usa ui |
| `props.volume` | `1` | Ganancia |
| `props.pitch` | `1` | Tono |
| `props.loop` | `false` | Bucle |
| `props.playOnStart` | `true` | Reproducción inicial |
| `props.mute` | `false` | Silencio |
| `props.delay` | `0` | Retardo |
| `props.minDistance` | `1` | Distancia mínima |
| `props.maxDistance` | `30` | Distancia máxima |
| `props.rolloff` | `"logarithmic"` | Atenuación |
| `props.spread` | `360` | Dispersión autorada |
| `props.coneInner` | `360` | Cono interior |
| `props.coneOuter` | `360` | Cono exterior |
| `props.coneOuterGain` | `0` | Ganancia exterior |
| `props.hrtf` | `false` | HRTF |
| `props.occlusion` | `false` | Oclusión |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

La señal nativa adicional `finished` corresponde a finalización natural del audio.

## Nodos relacionados

[Event](event.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface AudioNodeHandle extends NodeHandle {
  readonly type: 'audio'
  readonly playing: boolean
  volume: number
  pitch: number
  play(): Promise<void>
  stop(fade?: number): void
  pause(): void
  resume(): void
}
interface AudioNodeScriptHandle extends NodeScriptHandle, AudioNodeHandle {
  readonly type: 'audio'
}
```

[NodeHandle](../api/node.md).
