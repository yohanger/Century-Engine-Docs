---
title: "Event"
sidebar_position: 26
---

Define una entidad de gameplay con páginas, gráficos, condiciones y comandos. Configura condiciones y disparadores; el gráfico por sí solo no ejecuta el evento.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `event` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.reach` | `1.2` | Alcance |
| `props.cameraId` | `""` | Cámara opcional |
| `props.participantId` | `""` | Participante |
| `props.pages` | `newPage(1)` | Array de páginas; la creación lo inicializa con una página |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Trigger](trigger.md), [Gameplay Object](gameplayObject.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface EventNodeHandle extends NodeHandle {
  readonly type: 'event'
  getAnimationTree(selector?: string): AnimationTreeControls | undefined
}
interface EventNodeScriptHandle extends NodeScriptHandle, EventNodeHandle {
  readonly type: 'event'
}
```

[NodeHandle](../api/node.md), [AnimationTreeControls](../api/animation-tree-types.md).
