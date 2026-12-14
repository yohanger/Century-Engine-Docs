---
title: "Critter cluster"
sidebar_position: 41
---

Distribuye pequeños animales visuales con movimiento y distribución configurables. No sustituye un controlador general CharacterBody3D.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `critters` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.species` | `"firefly"` | Especie |
| `props.count` | `40` | Población |
| `props.radius` | `8` | Radio de hábitat |
| `props.minHeight` | `0.5` | Altura mínima |
| `props.maxHeight` | `2.6` | Altura máxima |
| `props.speed` | `0.55` | Velocidad |
| `props.blink` | `3.2` | Período de destello |
| `props.sync` | `0.45` | Sincronización |
| `props.brightness` | `1` | Brillo |
| `props.size` | `1` | Tamaño |
| `props.color` | `"#c9ff4f"` | Color |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Nature](nature.md), [CharacterBody3D](characterbody3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CrittersHandle extends NodeHandle {
  readonly type: 'critters'
  count: number
  radius: number
  minHeight: number
  maxHeight: number
  speed: number
  blink: number
  sync: number
  brightness: number
  size: number
  color: string
}
interface CrittersNodeScriptHandle extends NodeScriptHandle, CrittersHandle {
  readonly type: 'critters'
}
```

[NodeHandle](../api/node.md).
