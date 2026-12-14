---
title: "Gameplay Object"
sidebar_position: 27
---

Representa un objeto interactuable asociado a registros de datos configurados. Selecciona el registro y configura la interacción; no es un nodo genérico de física o renderizado.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `gameplayObject` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.recordKind` | `"items"` | Categoría de Database |
| `props.recordId` | `1` | ID de registro |
| `props.mode` | `"inventory"` | Modo de interacción |
| `props.slot` | `"right"` | Ranura |
| `props.reach` | `2.2` | Alcance |
| `props.showIndicator` | `true` | Indicador |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Event](event.md), [Mesh3D](mesh.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface GameplayObjectHandle extends NodeHandle {
  readonly type: 'gameplayObject'
  reach: number
  showIndicator: boolean
}
interface GameplayObjectNodeScriptHandle extends NodeScriptHandle, GameplayObjectHandle {
  readonly type: 'gameplayObject'
}
```

[NodeHandle](../api/node.md).
