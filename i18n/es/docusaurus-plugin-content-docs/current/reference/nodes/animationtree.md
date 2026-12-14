---
title: "AnimationTree"
sidebar_position: 29
---

Especializa Mesh3D para controlar animación mediante grafos de estados y recursos de mezcla. Asigna malla, clips y recurso AnimationTree compatibles; las transiciones requieren parámetros configurados.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `animationtree` |
| Tipo base | [Mesh3D](mesh.md) |
| Categoría | Animación |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.meshFilter` | `"cube"` | Geometría inicial |
| `props.blendTreeIds` | `[]` | Grafos asociados |
| `props.blendTreeId` | `null` | Grafo principal |
| `props.modelPath` | `".."` | Ruta del modelo |
| `props.playing` | `true` | Reproducción |
| `props.parameters` | `{}` | Valores de parámetros |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md), [3D model](model.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface AnimationTreeHandle extends NodeHandle, MeshControls, AnimationTreeControls {
  readonly type: 'animationtree'
}
interface AnimationTreeNodeScriptHandle extends NodeScriptHandle, AnimationTreeHandle {
  readonly type: 'animationtree'
}
```

[NodeHandle](../api/node.md), [MeshControls / LightHandle](../api/materials-and-light.md), [AnimationTreeControls](../api/animation-tree-types.md).
