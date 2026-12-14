---
title: "CollisionShape3D"
sidebar_position: 9
---

Define la geometría de colisión de un cuerpo o Area3D sin crear otro cuerpo. Requiere un padre físico compatible; una malla triangular se restringe a cuerpos estáticos con malla fuente.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `collisionshape3d` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Física |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `box` | Volumen rectangular de colisión. |
| `sphere` | Volumen esférico de colisión. |
| `capsule` | Cápsula redondeada, útil para personajes. |
| `mesh` | Malla triangular de fuente estática; solo cuerpos estáticos. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.disabled` | `false` | Forma desactivada |
| `props.affectNavigation` | `true` | Participación en Navigation |
| `props.shape` | `{"type":"BoxShape3D","size":[1,1,1]}` | Creación de variante caja; otras usan registros Shape3D distintos |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[StaticBody3D](staticbody3d.md), [RigidBody3D](rigidbody3d.md), [CharacterBody3D](characterbody3d.md), [Area3D](area3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CollisionShape3DHandle extends NodeHandle {
  readonly type: 'collisionshape3d'
  size: Vec3
  radius: number
  height: number
  disabled: boolean
}
interface CollisionShape3DNodeScriptHandle extends NodeScriptHandle, CollisionShape3DHandle {
  readonly type: 'collisionshape3d'
}
```

[NodeHandle](../api/node.md).
