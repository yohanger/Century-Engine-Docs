---
title: "Dialogue and trigger types"
sidebar_position: 31
---

TriggerInfo identifies a Trigger; Area3DSignalEvent identifies a physical overlap. They are not interchangeable. Dialogue animation is optional.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface DialogAnim {
  enter?: 'none' | 'fade' | 'rise' | 'pop' | 'slide'
  exit?: 'none' | 'fade' | 'sink' | 'shrink' | 'slide'
  duration?: number
}
interface TriggerInfo {
  id: string
  name: string
  tag: string
}
interface Area3DSignalEvent {
  areaId: string
  type: 'body' | 'area'
  id: string
}
```
