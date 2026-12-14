---
title: "Road"
sidebar_position: 33
---

Creates a road surface from editable control points. Provide a valid path and adjust width and route in the road editor.

| Field | Value |
| --- | --- |
| Registry identifier | `road` |
| Base type | [Node3D](node3d.md) |
| Category | Geometry |

## Variants

| Identifier | Purpose |
| --- | --- |
| `road` | Editable road path. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.points` | `[[-12,0,0],[0,0,0],[12,0,0]]` | Control points |
| `props.pw` | `[1,1,1]` | Width per point |
| `props.closed` | `false` | Closed |
| `props.smooth` | `true` | Smooth |
| `props.width` | `7` | Width |
| `props.lanes` | `2` | Lanes |
| `props.thickness` | `0.3` | Thickness |
| `props.conform` | `true` | Terrain conform |
| `props.crossSlope` | `true` | Cross slope |
| `props.smoothing` | `3` | Smoothing |
| `props.lift` | `0.05` | Lift |
| `props.step` | `1` | Step |
| `props.sidewalks` | `false` | Sidewalks |
| `props.sideWidth` | `1.6` | Sidewalk width |
| `props.curbHeight` | `0.15` | Curb height |
| `props.sideLeft` | `true` | Left side |
| `props.sideRight` | `true` | Right side |
| `props.centerStyle` | `"double"` | Center marking |
| `props.laneStyle` | `"dashed"` | Lane marking |
| `props.edgeLines` | `true` | Edge lines |
| `props.edgeInset` | `0.25` | Edge inset |
| `props.markWidth` | `0.15` | Mark width |
| `props.markGap` | `0.12` | Mark gap |
| `props.dashLen` | `3` | Dash length |
| `props.dashGap` | `5` | Dash gap |
| `props.markMode` | `"paint"` | Marking mode |
| `props.markHeight` | `0.08` | Mark height |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Terrain](terrain.md), [Navigation](navigation.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface RoadHandle extends NodeHandle {
  readonly type: 'road'
  readonly materialSlots: string[]
  getMaterial(slot: 'asphalt' | 'center' | 'lanes' | 'side'): string
  setMaterial(slot: 'asphalt' | 'center' | 'lanes' | 'side', material: ResourceRef<'materials'>): void
  asphaltColor: string
  asphaltRoughness: number
  centerColor: string
  centerRoughness: number
  centerEmissive: number
  lanesColor: string
  lanesRoughness: number
  lanesEmissive: number
  sideColor: string
  sideRoughness: number
}
interface RoadNodeScriptHandle extends NodeScriptHandle, RoadHandle {
  readonly type: 'road'
}
```

[NodeHandle](../api/node.md).
