---
title: "Spatial group"
sidebar_position: 10
---

Agrupación espacial anterior conservada para escenas existentes. Usa Node3D para jerarquías espaciales nuevas o grupos editoriales para organizar.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `group` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Estructura |

**Compatibilidad:** este tipo tiene `creatable: false`. No lo utilices como entrada normal de Add Node en escenas nuevas.

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `collision` | `false` | Grupo de compatibilidad |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Node3D](node3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface GroupHandle extends NodeHandle {
  readonly type: 'group'
}
interface GroupNodeScriptHandle extends NodeScriptHandle, GroupHandle {
  readonly type: 'group'
}
```

[NodeHandle](../api/node.md).
