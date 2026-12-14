---
title: "Camera"
sidebar_position: 21
---

Defines a scene viewpoint and projection for gameplay or cinematics. The camera system selects the active camera; a camera alone does not move a character.

| Field | Value |
| --- | --- |
| Registry identifier | `camera` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.fov` | `70` | Degrees; descriptor range 10–140 |
| `props.main` | `false` | Main camera declaration |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Camera Shake Base](cameraShake.md), [CharacterBody3D](characterbody3d.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CameraHandle extends NodeHandle {
  readonly type: 'camera'
  fov: number
  acquire(options?: CameraTransitionOptions): CameraLease | null
}
interface CameraNodeScriptHandle extends NodeScriptHandle, CameraHandle {
  readonly type: 'camera'
}
```

[NodeHandle](../api/node.md), [CameraApi](../api/camera.md).
