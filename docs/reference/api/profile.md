---
title: "ProfileApi"
sidebar_position: 10
---

Apply or clear a post-processing profile.

Access: `game.profile`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

```ts
set(name: string, seconds?: number): string | null
clear(seconds?: number): void
readonly current: string | null
```
