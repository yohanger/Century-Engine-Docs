---
title: "Area3D"
sidebar_position: 8
---

Detecta solapamientos físicos con cuerpos y otras áreas mediante señales nativas. Configura la monitorización y máscaras; añade una forma. A diferencia de Trigger, su autoridad es el solapamiento físico.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `area3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Física |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.monitoring` | `true` | Detectar otros cuerpos/áreas |
| `props.monitorable` | `true` | Monitorizable por otras áreas |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

Sus señales nativas propias son `body_entered`, `body_exited`, `area_entered` y `area_exited`. Jolt/NodeSpatialRuntime las emite durante física, con monitorización activa y detección del cuerpo o área monitorizable correspondiente. El argumento declarado `event` tiene campos `areaId`, `type` e `id`.

## Nodos relacionados

[CollisionShape3D](collisionshape3d.md), [Trigger](trigger.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Area3DHandle extends NodeHandle {
  readonly type: 'area3d'
  monitoring: boolean
  monitorable: boolean
  overlaps(): { type: 'body' | 'area'; id: string }[]
}
interface Area3DNodeScriptHandle extends NodeScriptHandle, Area3DHandle {
  readonly type: 'area3d'
}
```

[NodeHandle](../api/node.md).
