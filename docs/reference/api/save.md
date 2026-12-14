---
title: "SaveApi"
sidebar_position: 5
---

Access via game.save. latest returns -1 when none exists. info returns metadata or null, list also represents empty slots. The auto slot is 0. Await the save/load result and handle false or rejection. See [persistence](../../systems/persistence.md).

## Declared signatures

```ts
readonly slots: number
readonly lastSlot: number
canSave: boolean
readonly busy: boolean
list(): SaveInfo[]
info(slot?: number | 'last' | 'auto'): SaveInfo | null
exists(slot?: number | 'last' | 'auto'): boolean
latest(): number
save(slot?: number | 'last' | 'auto', opts?: { name?: string; meta?: Record<string, any> }): Promise<boolean>
load(slot?: number | 'last' | 'auto'): Promise<boolean>
delete(slot?: number | 'last' | 'auto'): boolean
autosave(): Promise<boolean>
```

The signatures are from the pinned scripting declaration, not a complete runtime verification of all nested types.
