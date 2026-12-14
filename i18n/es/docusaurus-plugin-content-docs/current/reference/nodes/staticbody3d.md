---
title: "StaticBody3D"
sidebar_position: 5
---

Proporciona un cuerpo físico a geometría inmóvil. Añade un CollisionShape3D compatible. Las fuerzas no desplazan un cuerpo estático como un cuerpo rígido.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `staticbody3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Física |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.friction` | `0.5` | Fricción de contacto |
| `props.restitution` | `0` | Restitución |
| `props.affectNavigation` | `true` | Participación en navegación |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[CollisionShape3D](collisionshape3d.md), [RigidBody3D](rigidbody3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface StaticBody3DHandle extends NodeHandle {
  readonly type: 'staticbody3d'
  friction: number
  restitution: number
}
interface StaticBody3DNodeScriptHandle extends NodeScriptHandle, StaticBody3DHandle {
  readonly type: 'staticbody3d'
}
```

[NodeHandle](../api/node.md).
