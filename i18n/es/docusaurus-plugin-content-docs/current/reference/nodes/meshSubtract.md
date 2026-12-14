---
title: "Mesh Substract"
sidebar_position: 13
---

Usa una malla como cortador geométrico. Asigna una malla fuente válida y edita dicha fuente para cambiar el corte.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `meshSubtract` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.sourceId` | `""` | Malla fuente |
| `props.autoInset` | `0.1` | Inset automático |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md), [Substract](subtract.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface MeshSubtractHandle extends NodeHandle {
  readonly type: 'meshSubtract'
}
interface MeshSubtractNodeScriptHandle extends NodeScriptHandle, MeshSubtractHandle {
  readonly type: 'meshSubtract'
}
```

[NodeHandle](../api/node.md).
