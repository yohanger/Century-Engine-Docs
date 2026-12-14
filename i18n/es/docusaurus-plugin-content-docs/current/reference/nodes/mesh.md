---
title: "Mesh3D"
sidebar_position: 31
---

Representa geometría 3D editable mediante Mesh Filter, recursos compartidos y materiales. Elige una primitiva o malla importada; la física depende de la colisión y del cuerpo propietario.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `mesh` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.meshFilter` | `"cube"` | Filtro por defecto si variante desconocida |
| `props.collider` | `"trimesh"` | Configuración de colisionador anterior |
| `color` | `"#9aa4b5"` | Color inicial |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[3D model](model.md), [AnimationTree](animationtree.md), [CollisionShape3D](collisionshape3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface MeshHandle extends NodeHandle, MeshControls {
  readonly type: 'mesh'
}
interface MeshNodeScriptHandle extends NodeScriptHandle, MeshHandle {
  readonly type: 'mesh'
}
```

[NodeHandle](../api/node.md), [MeshControls / LightHandle](../api/materials-and-light.md).
