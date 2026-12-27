---
title: "Handles de nodo"
sidebar_position: 3
---

NodeHandle extiende Animatable en las declaraciones. Un handle pertenece a objeto montado y sesión. Comprueba is_valid al conservarlo durante una transición. expose/define_signal/emit_signal pertenecen a NodeScriptHandle; no son métodos generales de cualquier referencia. Runtime puede rechazar referencia obsoleta, movilidad inválida o propiedad controlada por otro sistema. Rotación usa grados; worldForward deriva del eje local Z negativo.

## Firmas declaradas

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

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
