---
title: "CharacterBody3D"
sidebar_position: 7
---

Representa el movimiento controlado de personajes, incluyendo velocidad, pendientes y escalones. Necesita una forma compatible y lógica de movimiento, no simulación libre de cuerpo rígido.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `characterbody3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Física |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.velocity` | `[0,0,0]` | Velocidad |
| `props.maxSlopeAngle` | `50` | Pendiente máxima en grados |
| `props.stepHeight` | `0.35` | Altura de escalón (m) |
| `props.floorSnap` | `0.5` | Ajuste al suelo |
| `props.gravity` | `9.81` | Gravedad |
| `props.mass` | `80` | Masa |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[CollisionShape3D](collisionshape3d.md), [Navigation](navigation.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CharacterBody3DHandle extends NodeHandle {
  readonly type: 'characterbody3d'
  gravity: number
  maxSlopeAngle: number
  mass: number
  stepHeight: number
  floorSnap: number
  velocity: Vec3
  configureMotion(patch: { gravity?: number | null; maxSlopeAngle?: number | null; stepHeight?: number | null; fallGravity?: number | null; terminalSpeed?: number | null }): void
  resizeShape(resource: { type: 'BoxShape3D'; size: Vec3 } | { type: 'SphereShape3D'; radius: number } | { type: 'CapsuleShape3D'; radius: number; height: number }): boolean
  resizeCapsule(radius: number, height: number): boolean
  readonly ground: 'stable' | 'steep' | 'air'
  readonly onFloor: boolean
  readonly swimming: boolean
  readonly waterDepth: number
  readonly onWall: boolean
  readonly onCeiling: boolean
}
interface CharacterBody3DNodeScriptHandle extends NodeScriptHandle, CharacterBody3DHandle {
  readonly type: 'characterbody3d'
}
```

[NodeHandle](../api/node.md).
