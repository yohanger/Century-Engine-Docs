---
title: "AudioApi"
sidebar_position: 14
---

Reproduce sonido, inspecciona fuentes y controla grupos y efectos del mezclador.

Acceso: `game.audio`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
play(clip: Ref<'clips'>, opts?: { group?: Ref<'groups'>; volume?: number; pitch?: number; loop?: boolean; delay?: number; at?: Vec3; node?: NodeLike; ui?: boolean; minDistance?: number; maxDistance?: number; rolloff?: number }): AudioHandle
ui(clip: Ref<'clips'>, opts?: { group?: Ref<'groups'>; volume?: number; pitch?: number; loop?: boolean; delay?: number }): AudioHandle
source(name: NodeLike): AudioSourceHandle | undefined
stopAll(group?: Ref<'groups'>, fade?: number): void
pauseAll(on?: boolean): void
groups(): string[]
setVolume(group: Ref<'groups'>, v: number, opts?: { save?: boolean }): void
getVolume(group: Ref<'groups'>): number
mute(group: Ref<'groups'>, on?: boolean): void
fade(group: Ref<'groups'>, to?: number, seconds?: number): Promise<void>
effect(group: Ref<'groups'>, name: AudioEffectName, params?: Record<string, number>): void
effectOff(group: Ref<'groups'>, name: AudioEffectName): void
snapshot(name: string, seconds?: number): Promise<void>
snapshots(): string[]
interface AudioHandle {
  readonly playing: boolean
  stop(fade?: number): void
  pause(): void
  resume(): void
  setVolume(v: number): void
  setPitch(v: number): void
  setPosition(pos: Vec3): void
  readonly done: Promise<void>
}
interface AudioSourceHandle {
  readonly name: string
  readonly playing: boolean
  play(): Promise<void>
  stop(fade?: number): void
  pause(): void
  resume(): void
  volume: number
  pitch: number
  mute: boolean
  loop: boolean
  readonly done: Promise<void>
}
type AudioEffectName = 'eq3' | 'lowpass' | 'highpass' | 'compressor' | 'limiter' | 'reverb' | 'echo' | 'distortion' 
```
