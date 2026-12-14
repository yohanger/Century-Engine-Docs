---
title: "Node"
sidebar_position: 2
---

Organiza lógica, señales, scripts e hijos sin transformación espacial. Usa Node3D cuando la jerarquía necesite una posición en el espacio.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `node` |
| Tipo base | Ninguno |
| Categoría | Estructura |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `id` | `""` | Identidad |
| `name` | `""` | Nombre autorado |
| `parentId` | `null` | Identidad padre |
| `active` | `true` | Activación |
| `visible` | `true` | Visibilidad |
| `open` | `true` | Expansión editorial |
| `locked` | `false` | Bloqueo editorial |
| `groups` | `[]` | Grupos |
| `layers` | `[0]` | IDs de capa |
| `scriptIds` | `[]` | IDs de scripts |
| `props` | `{}` | Datos específicos |
| `tag` | `"Untagged"` | Etiqueta histórica |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

Metadatos de señales comunes: `ready`, `tree_entered`, `tree_exiting`, `tree_exited` y `animation_finished(clipName: string)` al finalizar naturalmente un clip perteneciente al nodo. Un descriptor de señal nativa no implica que el nodo tenga un clip activo o script asociado.

## Nodos relacionados

[Node3D](node3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface PlainNodeHandle extends NodeHandle {
  readonly type: 'node'
}
interface PlainNodeScriptHandle extends NodeScriptHandle, PlainNodeHandle {
  readonly type: 'node'
}
```

[NodeHandle](../api/node.md).
