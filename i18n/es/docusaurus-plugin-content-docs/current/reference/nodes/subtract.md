---
title: "Substract"
sidebar_position: 12
---

Define una región de corte para geometría constructiva. Requiere geometría compatible intersectada; el cortador no es geometría sólida del nivel.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `subtract` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.steps` | `8` | Peldaños |
| `props.turn` | `0` | Giro |
| `props.receiverId` | `""` | Referencia receptora |
| `props.composeWithMeshSubtract` | `false` | Composición |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md), [Mesh Substract](meshSubtract.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface SubtractHandle extends NodeHandle {
  readonly type: 'subtract'
}
interface SubtractNodeScriptHandle extends NodeScriptHandle, SubtractHandle {
  readonly type: 'subtract'
}
```

[NodeHandle](../api/node.md).
