---
title: "RuntimePrefabsApi / RuntimeScenesApi"
sidebar_position: 18
---

Create transient instances during play without rewriting authored source resources.

Access: `game.prefabs / game.scenes`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
interface RuntimePrefabsApi {
  instantiate(prefab: Ref<'prefabs'>, options?: { parent?: NodeLike; position?: Vec3 }): NodeHandle
  destroy(instance: NodeLike): boolean
}
interface RuntimeScenesApi {
  instantiate(scene: Ref<'scenes'>, options?: { parent?: NodeLike; position?: Vec3 }): Promise<SceneInstanceHandle>
  destroy(instance: NodeLike): boolean
}
```
