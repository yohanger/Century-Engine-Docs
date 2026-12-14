---
title: "SaveInfo"
sidebar_position: 39
---

Slot zero is autosave. Empty slots may have no name or date. This is slot metadata, not the serialized world.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
