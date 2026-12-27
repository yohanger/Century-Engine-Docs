---
title: "InputApi"
sidebar_position: 4
---

Access via game.input. Scoped input filters reads and callbacks by the current control policy and session. capture requests a physical input token for rebinding; do not call it continuously in a frame callback. See [Input Map](../../systems/input.md).

## Declared signatures

```ts
pressed(ref: string): boolean
justPressed(ref: string): boolean
justReleased(ref: string): boolean
strength(ref: string): number
readonly controlMode: 'free' | 'locked' | 'frozen' | 'face'
axis(negative: string, positive: string): number
vector(negX: string, posX: string, negY: string, posY: string): { x: number; y: number }
readonly pointerDelta: { x: number; y: number }
readonly mouseDelta: { x: number; y: number }
readonly touchDelta: { x: number; y: number }
readonly pointerLocked: boolean
setPointerLock(enabled?: boolean): void
readonly actions: string[]
has(action: string): boolean
bindings(action: string): string[]
label(token: string): string
labels(action: string): string
onPress(ref: string, fn: () => void): () => void
onRelease(ref: string, fn: () => void): () => void
wait(ref: string): Promise<void>
capture(): Promise<string | null>
enable(action: string, on?: boolean): void
disable(action: string): void
isEnabled(action: string): boolean
create(action: string, tokens?: string[]): void
remove(action: string): void
bind(action: string, token: string): void
rebind(action: string, tokens: string[]): void
reset(action: string): void
```

The signatures are from the pinned scripting declaration, not a complete runtime verification of all nested types.
