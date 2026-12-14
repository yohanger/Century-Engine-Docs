---
title: "RigidBody3D"
sidebar_position: 6
---

Representa objetos dinámicos afectados por masa, gravedad y fuerzas. Usa formas compatibles; la física controla su movimiento durante el juego.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `rigidbody3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Física |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.mass` | `1` | Masa |
| `props.gravityScale` | `1` | Multiplicador de gravedad |
| `props.linearDamping` | `0.05` | Amortiguación lineal |
| `props.angularDamping` | `0.05` | Amortiguación angular |
| `props.friction` | `0.5` | Fricción |
| `props.restitution` | `0` | Restitución |
| `props.canSleep` | `true` | Reposo permitido |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[CollisionShape3D](collisionshape3d.md), [StaticBody3D](staticbody3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface RigidBody3DHandle extends NodeHandle {
  readonly type: 'rigidbody3d'
  friction: number
  restitution: number
  gravityScale: number
  linearDamping: number
  angularDamping: number
  canSleep: boolean
  readonly mass: number
  velocity: Vec3
  push(impulse: Vec3, at?: Vec3): void
  applyForce(force: Vec3, at?: Vec3): void
}
interface RigidBody3DNodeScriptHandle extends NodeScriptHandle, RigidBody3DHandle {
  readonly type: 'rigidbody3d'
}
```

[NodeHandle](../api/node.md).
