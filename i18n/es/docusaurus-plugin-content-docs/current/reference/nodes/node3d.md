---
title: "Node3D"
sidebar_position: 3
---

Agrupa objetos bajo una transformación local compartida. El contenedor no crea por sí mismo una malla ni un cuerpo físico.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `node3d` |
| Tipo base | [Node](node.md) |
| Categoría | Estructura |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `position` | `[0,0,0]` | Coordenadas locales |
| `rotation` | `[0,0,0]` | Grados |
| `scale` | `[1,1,1]` | Factores de escala |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Node](node.md), [Mesh3D](mesh.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface Node3DHandle extends NodeHandle {
  readonly type: 'node3d'
  pourRate: number
  liquidShape: "cylinder" | "box"
  liquidSize: Vec3
}
interface Node3DNodeScriptHandle extends NodeScriptHandle, Node3DHandle {
  readonly type: 'node3d'
}
```

[NodeHandle](../api/node.md).
