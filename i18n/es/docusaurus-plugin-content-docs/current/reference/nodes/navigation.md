---
title: "Navigation"
sidebar_position: 25
---

Hornea muestras transitables y rutas en una región delimitada. Requiere geometría de colisión o terreno apropiados. Hornea nuevamente al cambiar las entradas; la vista verde es un NavGrid muestreado, no una malla continua exacta.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `navigation` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.runtimeGeneration` | `"modifiers"` | Generación en runtime |
| `props.asset` | `""` | Recurso horneado |
| `scale` | `[20,6,20]` | Límites iniciales |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[CharacterBody3D](characterbody3d.md), [Mesh3D](mesh.md), [Terrain](terrain.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface NavigationHandle extends NodeHandle {
  readonly type: 'navigation'
}
interface NavigationNodeScriptHandle extends NodeScriptHandle, NavigationHandle {
  readonly type: 'navigation'
}
```

[NodeHandle](../api/node.md).
