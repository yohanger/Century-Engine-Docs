---
title: "Sphere Reflection Capture"
sidebar_position: 17
---

Defines a spherical reflection influence region. Configure bounds, blending and priority; quality depends on renderer support.

| Field | Value |
| --- | --- |
| Registry identifier | `sphereReflectionCapture` |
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

[Box Reflection Capture](boxReflectionCapture.md), [Sky Light](skyLight.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface SphereReflectionCaptureHandle extends NodeHandle {
  readonly type: 'sphereReflectionCapture'
}
interface SphereReflectionCaptureNodeScriptHandle extends NodeScriptHandle, SphereReflectionCaptureHandle {
  readonly type: 'sphereReflectionCapture'
}
```

[NodeHandle](../api/node.md).
