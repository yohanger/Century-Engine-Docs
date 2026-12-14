---
title: "Fluid container"
sidebar_position: 35
---

Represents a vessel and its liquid content. Set vessel dimensions and fill volume; intended for bounded liquid rather than oceans or terrain water.

| Field | Value |
| --- | --- |
| Registry identifier | `fluidcontainer3d` |
| Base type | [Node3D](node3d.md) |
| Category | Environment |

## Variants

| Identifier | Purpose |
| --- | --- |
| `cup` | Small cylindrical cup. |
| `bottle` | Tall cylindrical bottle. |
| `tank` | Rectangular liquid tank. |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.liquidContainer.enabled` | `true` | Activation |
| `props.liquidContainer.simulation` | `"particles"` | Simulation |
| `props.liquidContainer.quality` | `"balanced"` | Quality |
| `props.liquidContainer.liquidId` | `"water"` | Liquid identity |
| `props.liquidContainer.pourRate` | `0.5` | Pour rate |
| `props.liquidContainer.closed` | `false` | Closed |
| `props.liquidContainer.showVessel` | `true` | Vessel visibility |
| `props.liquidContainer.vessel` | `"cup"` | Cup variant |
| `props.liquidContainer.shape` | `"cylinder"` | Cup interior |
| `props.liquidContainer.size` | `[0.08,0.1,0.08]` | Cup dimensions |
| `props.liquidContainer.initialM3` | `0.00025` | Cup initial volume m³ |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Water](water.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface FluidContainer3DHandle extends NodeHandle {
  readonly type: 'fluidcontainer3d'
  liquidShape: "cylinder" | "box"
  liquidSize: Vec3
}
interface FluidContainer3DNodeScriptHandle extends NodeScriptHandle, FluidContainer3DHandle {
  readonly type: 'fluidcontainer3d'
}
```

[NodeHandle](../api/node.md).
