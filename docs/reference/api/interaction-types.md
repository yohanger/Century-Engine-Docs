---
title: "Interaction and ViewModel"
sidebar_position: 36
---

Open interaction for a valid actor and camera. Close the owned interaction when leaving the scene. ViewModel slots represent held objects, not the entire inventory.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface InteractionOptions {
  actor: NodeLike
  view?: NodeLike
  actorId?: Ref<'actors'> | 0
  presentation?: boolean
  radius?: number
  height?: number
  gravity?: number
  dropEnabled?: boolean
  vmVisible?: boolean
  slots?: { id: string; label?: string; pos?: Vec3; rot?: Vec3; scale?: number; model?: Ref<'models'> }[]
}
interface Interaction {
  readonly id: string
  readonly viewModel: ViewModel | null
  is_valid(): boolean
  interact(): boolean
  use(target: NodeLike): boolean | Promise<boolean>
  store(target: NodeLike): boolean | Promise<boolean>
  draw(target: NodeLike): boolean | Promise<boolean>
  heldObject(): string | undefined
  storedObject(): string | undefined
  close(): boolean
}
interface ViewModelOptions {
  slot?: Ref<'slots'>
  pos?: Vec3
  rot?: Vec3
  scale?: number
  seconds?: number
}
interface ViewModelSlot extends Animatable {
  readonly id: string
  readonly label: string
  readonly object3D: any
  position: Vec3
  rotation: Vec3
  scale: number
  readonly items: string[]
  attach(target?: NodeLike, opts?: Omit<ViewModelOptions, 'slot'>): Promise<void>
  clear(): Promise<void[]>
}
interface ViewModel {
  visible: boolean
  readonly slots: string[]
  readonly held: { id: string; name: string; slot: string }[]
  slot(key: Ref<'slots'>): ViewModelSlot
  attach(target?: NodeLike, opts?: ViewModelOptions): Promise<void>
  release(target?: NodeLike, opts?: { at?: Vec3; seconds?: number; upright?: boolean }): Promise<void>
  throw(target?: NodeLike, opts?: { speed?: number; up?: number }): Promise<void>
  dropEnabled: boolean
  stash(target?: NodeLike, opts?: { slot?: Ref<'slots'> }): { id: string; name: string } | null
  unstash(target: NodeLike | 0 | null | undefined, opts?: { to?: 'hand' | 'world'; slot?: Ref<'slots'>; at?: Vec3; pos?: Vec3; rot?: Vec3; scale?: number; seconds?: number }): Promise<boolean>
  isStashed(target: NodeLike): boolean
  readonly stashed: { id: string; name: string }[]
  clear(slot?: Ref<'slots'>): Promise<void[]>
  isHeld(target?: NodeLike, slot?: Ref<'slots'>): boolean
  isEmpty(slot?: Ref<'slots'>): boolean
  heldIn(slot: Ref<'slots'>): { id: string; name: string }[]
}
```
