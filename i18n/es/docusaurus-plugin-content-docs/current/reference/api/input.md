---
title: "InputApi"
sidebar_position: 4
---

Acceso mediante game.input. La entrada contextual filtra lecturas y callbacks por política de control y sesión. capture solicita un token físico para reasignación; no lo llames continuamente en un callback por fotograma. Consulta [Input Map](../../systems/input.md).

## Firmas declaradas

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

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
