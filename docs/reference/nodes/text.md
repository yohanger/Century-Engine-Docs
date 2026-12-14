---
title: "3D text"
sidebar_position: 32
---

Displays configurable text in the 3D world. Set its content and appearance; screen-space interface text belongs to the UI system.

| Field | Value |
| --- | --- |
| Registry identifier | `text` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Variants

| Identifier | Purpose |
| --- | --- |
| `text` | 3D text. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.text` | `"TEXTO"` | Text content |
| `props.font` | `"sansBold"` | Font |
| `props.size` | `1` | Size |
| `props.depth` | `0.3` | Extrusion depth |
| `props.bevel` | `0.02` | Bevel |
| `props.align` | `"center"` | Alignment |
| `props.lineHeight` | `1.25` | Line height |
| `props.neon` | `false` | Neon |
| `props.neonColor` | `"#ff3df0"` | Neon color |
| `props.neonEnergy` | `3` | Emission |
| `props.neonLight` | `"strip"` | Light shape |
| `props.neonLightEnergy` | `1.5` | Light energy |
| `props.neonRange` | `8` | Light range |
| `props.neonAngle` | `50` | Light angle |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md), [Canvas (Sprite2D)](canvas.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
