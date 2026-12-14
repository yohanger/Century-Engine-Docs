---
title: "Box Reflection Capture"
sidebar_position: 18
---

Defines a rectangular region of reflection influence, suitable for rooms. Configure bounds, blending and priority; it is not a physical collider.

| Field | Value |
| --- | --- |
| Registry identifier | `boxReflectionCapture` |
| Base type | [Node3D](node3d.md) |
| Category | Rendering |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.priority` | `0` | Priority |
| `props.blend` | `1` | Blend |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Sphere Reflection Capture](sphereReflectionCapture.md), [Sky Light](skyLight.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface BoxReflectionCaptureHandle extends NodeHandle {
  readonly type: 'boxReflectionCapture'
}
interface BoxReflectionCaptureNodeScriptHandle extends NodeScriptHandle, BoxReflectionCaptureHandle {
  readonly type: 'boxReflectionCapture'
}
```

[NodeHandle](../api/node.md).
