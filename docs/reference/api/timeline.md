---
title: "TimelineApi"
sidebar_position: 6
---

Access via game.timeline. play is asynchronous; distinguish stop and skip outcomes and do not assume every execution ends naturally. Camera exit policy is an additional typed context, not a guarantee of automatic return to a player camera. See [animation](../../systems/animation.md).

## Declared signatures

```ts
play(name: Ref<'timelines'>, opts?: { speed?: number; from?: number; lock?: boolean; skippable?: boolean; cameraExit?: TimelineCameraExit }): Promise<{ stopped?: boolean; skipped?: boolean }>
stop(name?: Ref<'timelines'>): boolean
skip(name?: Ref<'timelines'>): boolean
pause(name?: Ref<'timelines'>): boolean
resume(name?: Ref<'timelines'>): boolean
seek(name: Ref<'timelines'>, t: number): boolean
speed(name: Ref<'timelines'>, v: number): boolean
isPlaying(name: Ref<'timelines'>): boolean
info(name: Ref<'timelines'>): any
list(): string[]
```

The signatures are from the pinned scripting declaration, not a complete runtime verification of all nested types.
