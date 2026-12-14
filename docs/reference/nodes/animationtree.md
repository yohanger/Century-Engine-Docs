---
title: "AnimationTree"
sidebar_position: 29
---

Specializes Mesh3D to control animation using state graphs and blend resources. Assign compatible mesh, clips and AnimationTree resource; transitions require configured parameters.

| Field | Value |
| --- | --- |
| Registry identifier | `animationtree` |
| Base type | [Mesh3D](mesh.md) |
| Category | Animation |

## Selected declared fields

| Field | Initial value | Purpose |
| --- | --- | --- |
| `props.meshFilter` | `"cube"` | Initial geometry |
| `props.blendTreeIds` | `[]` | Associated graphs |
| `props.blendTreeId` | `null` | Main graph |
| `props.modelPath` | `".."` | Model path |
| `props.playing` | `true` | Playback |
| `props.parameters` | `{}` | Parameter values |

These are the observed model or creation defaults, not an exhaustive Inspector or runtime property list. Inherited fields remain documented on the base type.

## Lifecycle

Registered nodes inherit the common lifecycle signal metadata. See [node lifecycle](../../fundamentals/execution-order.md) for activation, processing and exit order.

## Related nodes

[Mesh3D](mesh.md), [3D model](model.md).

## Scripting: declared types

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface AnimationTreeHandle extends NodeHandle, MeshControls, AnimationTreeControls {
  readonly type: 'animationtree'
}
interface AnimationTreeNodeScriptHandle extends NodeScriptHandle, AnimationTreeHandle {
  readonly type: 'animationtree'
}
```

[NodeHandle](../api/node.md), [MeshControls / LightHandle](../api/materials-and-light.md), [AnimationTreeControls](../api/animation-tree-types.md).
