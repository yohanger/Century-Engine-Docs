---
title: "3D text"
sidebar_position: 32
---

Muestra texto configurable en el mundo 3D. Define contenido y apariencia; el texto en pantalla pertenece al sistema UI.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `text` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `text` | Texto 3D. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.text` | `"TEXTO"` | Contenido |
| `props.font` | `"sansBold"` | Fuente |
| `props.size` | `1` | Tamaño |
| `props.depth` | `0.3` | Profundidad de extrusión |
| `props.bevel` | `0.02` | Bisel |
| `props.align` | `"center"` | Alineación |
| `props.lineHeight` | `1.25` | Interlineado |
| `props.neon` | `false` | Neón |
| `props.neonColor` | `"#ff3df0"` | Color neón |
| `props.neonEnergy` | `3` | Emisión |
| `props.neonLight` | `"strip"` | Forma de luz |
| `props.neonLightEnergy` | `1.5` | Energía de luz |
| `props.neonRange` | `8` | Alcance |
| `props.neonAngle` | `50` | Ángulo |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md), [Canvas (Sprite2D)](canvas.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface TextHandle extends NodeHandle {
  readonly type: 'text'
  text: string
  font: 'sans' | 'sansBold' | 'serif' | 'serifBold'
  size: number
  depth: number
  bevel: number
  align: 'left' | 'center' | 'right'
  lineHeight: number
  neon: boolean
  neonColor: string
  neonEnergy: number
  neonLight: 'none' | 'omni' | 'strip' | 'spot'
  neonLightEnergy: number
  neonRange: number
  neonAngle: number
  color: string
}
interface TextNodeScriptHandle extends NodeScriptHandle, TextHandle {
  readonly type: 'text'
}
```

[NodeHandle](../api/node.md).
