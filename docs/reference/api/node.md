---
title: "Node handles"
sidebar_position: 3
---

NodeHandle extends Animatable in the declarations. A handle is scoped to a mounted object and session. Check is_valid before retaining it across a scene transition. Script-only expose/define_signal/emit_signal belong to NodeScriptHandle; they are not general methods for arbitrary node references. The runtime may reject a stale reference, invalid mobility or a property controlled by another system. Rotation uses degrees; worldForward derives from local negative Z.

## Declared signatures

```ts
is_valid(): boolean
get_class(): string
is_class(type: string): boolean
call<T = unknown>(name: string, ...args: any[]): T
connect(name: string, receiver: NodeHandle, method: string): boolean
disconnect(name: string, receiver: NodeHandle, method: string): boolean
readonly parent: NodeHandle | null
readonly children: NodeHandle[]
get_node(path: string): NodeHandle | null
readonly id: string
readonly name: string
readonly object3D: any
active: boolean
visible: boolean
mobility: 'Static' | 'Stationary' | 'Movable' | null
readonly effectiveMobility: 'Static' | 'Stationary' | 'Movable' | null
position: Vec3
move(pos: Vec3, seconds?: number, rel?: boolean): Promise<void>
readonly tag: string
add_to_group(name: string): boolean
remove_from_group(name: string): boolean
is_in_group(name: string): boolean
get_groups(): string[]
readonly layers: string[]
inLayer(name: string): boolean
readonly surface: string
dontDestroyOnLoad: boolean
keepOnLoad(enabled?: boolean): boolean
readonly held: boolean
readonly heldSlot: string | null
readonly light: LightHandle | undefined
readonly type: string
rotation: Vec3
worldRotation: Vec3
readonly scale: Vec3
readonly worldPosition: Vec3
readonly worldForward: Vec3
distanceTo(other: NodeLike): number

// NodeScriptHandle adds these declarations:
expose(name: string, fn: (...args: any[]) => unknown): void
define_signal(name: string): void
emit_signal(name: string, ...args: any[]): void
exposeRpc(name: string, descriptor: { permission?: 'authority' | 'controlled' | 'admitted'; delivery?: 'reliable' | 'unreliable' }, handler: (args: any[], context: { from: string; to: string | null; nodeRef: string }) => void): void
readonly every: {
  bindMethod(key: string, receiver: object, methodName: string): void
  defineDerived<T>(key: string, initialValue: T, compute: (delta: number, context: { signal: AbortSignal; node: NodeScriptHandle }) => T): () => T
}
```

The signatures are from the pinned scripting declaration, not a complete runtime verification of all nested types.
