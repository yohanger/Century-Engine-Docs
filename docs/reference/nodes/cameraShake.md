---
title: "Camera Shake Base"
sidebar_position: 22
---

Configures camera shake and its spatial influence. Requires a camera and an applicable activation or effect flow; it does not replace the camera.

| Field | Value |
| --- | --- |
| Registry identifier | `cameraShake` |
| Base type | [Node3D](node3d.md) |
| Category | Gameplay |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.camera` | `""` | Camera reference |
| `props.enabled` | `true` | Activation |
| `props.autoPlay` | `true` | Autoplay |
| `props.loop` | `true` | Loop |
| `props.pattern` | `"sine"` | Pattern |
| `props.clip` | `""` | Clip reference |
| `props.position` | `[0,0.012,0]` | Position amplitude |
| `props.rotation` | `[0,0,0.12]` | Rotation amplitude |
| `props.frequency` | `0.65` | Frequency |
| `props.duration` | `0` | Duration |
| `props.blendIn` | `0.4` | Entry blend |
| `props.blendOut` | `0.25` | Exit blend |
| `props.positionFrequency` | `[1,1,1]` | Position frequency |
| `props.rotationFrequency` | `[1,1,1]` | Rotation frequency |
| `props.positionPhase` | `[0,0,0]` | Position phase |
| `props.rotationPhase` | `[0,0,0]` | Rotation phase |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Camera](camera.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface CameraShakeHandle extends NodeHandle {
  readonly type: 'cameraShake'
  enabled: boolean
  autoPlay: boolean
  loop: boolean
  pattern: "sine" | "noise" | "clip"
  shakePosition: Vec3
  shakeRotation: Vec3
  frequency: number
  positionFrequency: Vec3
  rotationFrequency: Vec3
  positionPhase: Vec3
  rotationPhase: Vec3
  duration: number
  blendIn: number
  blendOut: number
  playShake(options?: { intensity?: number }): boolean
  stopShake(): boolean
  setShakeIntensity(intensity: number): boolean
  isShakePlaying(): boolean
}
interface CameraShakeNodeScriptHandle extends NodeScriptHandle, CameraShakeHandle {
  readonly type: 'cameraShake'
}
```

[NodeHandle](../api/node.md).
