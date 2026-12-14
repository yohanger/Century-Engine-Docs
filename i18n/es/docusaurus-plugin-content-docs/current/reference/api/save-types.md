---
title: "SaveInfo"
sidebar_position: 39
---

La ranura cero es el autoguardado. Las ranuras vacías pueden carecer de nombre o fecha. Son metadatos, no el mundo serializado.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface SaveInfo {
  slot: number
  auto: boolean
  empty?: boolean
  name?: string
  date?: string
  playtime?: number
  scene?: string
  level?: string
  gold?: number
  party?: string[]
  [extra: string]: any
}
```
