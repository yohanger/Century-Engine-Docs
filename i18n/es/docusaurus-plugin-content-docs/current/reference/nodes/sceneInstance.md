---
title: "Scene instance"
sidebar_position: 4
---

Vincula otra escena como subárbol. Edita el contenido vinculado en su escena fuente; los ciclos no son válidos.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `sceneInstance` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Estructura |

**Creación:** utiliza el flujo especializado de vínculo de escena o terreno, sin asumir una operación genérica de alta.

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.sceneId` | `""` | Identidad de escena fuente |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Node3D](node3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface SceneInstanceHandle extends NodeHandle {
  readonly type: 'sceneInstance'
}
interface SceneInstanceNodeScriptHandle extends NodeScriptHandle, SceneInstanceHandle {
  readonly type: 'sceneInstance'
}
```

[NodeHandle](../api/node.md).
