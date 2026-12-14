---
title: "PostProcessVolume"
sidebar_position: 24
---

Aplica perfiles de postprocesado con influencia espacial y mezcla. Asigna un perfil y configura su influencia; los efectos dependen del renderer y la vista activa.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `postvolume` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.shape` | `"box"` | Forma del volumen |
| `props.profile` | `""` | Referencia de perfil |
| `props.enabled` | `true` | Activación |
| `props.unbound` | `false` | Influencia sin límites |
| `props.priority` | `0` | Prioridad |
| `props.weight` | `1` | Peso |
| `props.blendMode` | `"spatial"` | Modo de mezcla |
| `props.blendDistance` | `2` | Distancia de mezcla |
| `props.blendTime` | `0` | Tiempo de mezcla |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Camera](camera.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface PostvolumeHandle extends NodeHandle {
  readonly type: 'postvolume'
  enabled: boolean
  unbound: boolean
  shape: 'box' | 'sphere'
  profile: ResourceRef<'profiles'>
  priority: number
  weight: number
  blendMode: 'instant' | 'spatial'
  blendDistance: number
  blendTime: number
  behavior: 'steady' | 'pulse' | 'breathing' | 'flicker' | 'intermittent' | 'disturbance' | 'custom'
  behaviorMin: number
  behaviorMax: number
  behaviorSpeed: number
  behaviorVariation: number
  behaviorSmoothness: number
  behaviorPhase: number
  behaviorSeed: number
}
interface PostvolumeNodeScriptHandle extends NodeScriptHandle, PostvolumeHandle {
  readonly type: 'postvolume'
}
```

[NodeHandle](../api/node.md).
