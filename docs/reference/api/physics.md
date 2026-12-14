---
title: "PhysicsApi"
sidebar_position: 17
---

Declared physical body access. Prefer typed node handles for native bodies.

Access: `game.physics`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
body(node: NodeLike, options?: BodyOptions): Body
get(node: NodeLike): Body | null
release(node: NodeLike): void
impulse(node: NodeLike, impulse: Vec3, at?: Vec3): void
explode(x: number, y: number, z: number, options?: { radius?: number; force?: number }): number
readonly bodies: Body[]
```
