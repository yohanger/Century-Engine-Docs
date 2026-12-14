---
title: "3D model"
sidebar_position: 28
---

Instancia un recurso de modelo 3D importado. Asigna un modelo válido. Usa Mesh Filter para la autoría unificada con Mesh3D cuando corresponda.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `model` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.collider` | `"box"` | Configuración de colisionador anterior |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md), [AnimationTree](animationtree.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface ModelHandle extends NodeHandle {
  readonly type: 'model'
  readonly materialSlots: string[]
  getMaterial(slot: string): string
  setMaterial(slot: string, material: ResourceRef<'materials'>): void
  castShadow: boolean
}
interface ModelNodeScriptHandle extends NodeScriptHandle, ModelHandle {
  readonly type: 'model'
}
```

[NodeHandle](../api/node.md).
