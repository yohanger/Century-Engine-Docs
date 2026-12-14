---
title: "NavApi"
sidebar_position: 7
---

Access via game.nav. path returns points or null; nearest and randomPoint may also fail. The runtime facade has additional optional parameters for nearest/randomPoint/canWalk and a resolveDestination method not present in this inspected declaration. Treat these as discrepancies to reconcile, not new guaranteed typed signatures. See [navigation workflow](../../editor/navigation.md).

## Declared signatures

```ts
readonly ready: boolean
path(from: Vec3, to: Vec3, opts?: { smooth?: boolean; allowPartial?: boolean }): Vec3[] | null
nearest(p: Vec3, max?: number): Vec3 | null
randomPoint(center: Vec3, radius?: number): Vec3 | null
canWalk(a: Vec3, b: Vec3): boolean
```

The signatures are from the pinned scripting declaration, not a complete runtime verification of all nested types.
