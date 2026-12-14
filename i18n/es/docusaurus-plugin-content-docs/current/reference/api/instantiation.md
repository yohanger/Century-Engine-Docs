---
title: "RuntimePrefabsApi / RuntimeScenesApi"
sidebar_position: 18
---

Crea instancias transitorias en juego sin reescribir recursos de autoría.

Acceso: `game.prefabs / game.scenes`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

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
