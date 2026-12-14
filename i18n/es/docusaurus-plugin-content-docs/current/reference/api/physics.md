---
title: "PhysicsApi"
sidebar_position: 17
---

Acceso físico declarado. Prefiere handles tipados de cuerpos nativos.

Acceso: `game.physics`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
body(node: NodeLike, options?: BodyOptions): Body
get(node: NodeLike): Body | null
release(node: NodeLike): void
impulse(node: NodeLike, impulse: Vec3, at?: Vec3): void
explode(x: number, y: number, z: number, options?: { radius?: number; force?: number }): number
readonly bodies: Body[]
```
