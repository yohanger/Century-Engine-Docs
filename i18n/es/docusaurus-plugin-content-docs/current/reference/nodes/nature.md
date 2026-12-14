---
title: "Nature"
sidebar_position: 37
---

Coloca vegetación procedural individual o rocas. Elige una variante y configura viento o sombras según soporte. Es distinto del follaje pintado en terreno.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `nature` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Entorno |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `grass` | Mata de hierba corta. |
| `tallgrass` | Mata de hierba alta. |
| `flowers` | Mata de flores. |
| `bush` | Arbusto bajo. |
| `pine` | Árbol conífero. |
| `tree` | Árbol frondoso. |
| `rock` | Roca decorativa. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.windSway` | `1` | Oscilación por viento |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Terrain](terrain.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface NatureHandle extends NodeHandle {
  readonly type: 'nature'
  color: string
  castShadow: boolean
  windSway: number
}
interface NatureNodeScriptHandle extends NodeScriptHandle, NatureHandle {
  readonly type: 'nature'
}
```

[NodeHandle](../api/node.md).
