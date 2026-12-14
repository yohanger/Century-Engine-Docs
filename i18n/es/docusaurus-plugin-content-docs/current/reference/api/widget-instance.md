---
title: "WidgetInstance"
sidebar_position: 16
---

Opera sobre una instancia Widget viva, no sobre su recurso almacenado.

Acceso: `game.ui`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
readonly id: string
readonly destroyed: boolean
readonly attached: boolean
close(result?: unknown): boolean
readonly variables: Record<string, unknown>
addToViewport(zOrder?: number): WidgetInstance
removeFromParent(): WidgetInstance
destroy(): void
configure(options: { enabled?: boolean; visible?: boolean; opacity?: number; zOrder?: number; cameraMode?: 'active' | 'specific' | 'global'; cameraId?: string; interactive?: boolean; inputMode?: 'game' | 'ui' | 'both'; pause?: boolean }): WidgetInstance
setVisible(value: boolean): WidgetInstance
getWidget(id: string): { id: string; name: string; type: string; props: Record<string, unknown> } | null
setProperty(id: string, key: string, value: unknown): WidgetInstance
media(id: string): WidgetMedia
setDropValidator(id: string, validator: ((data: unknown) => boolean) | null): WidgetInstance
moveInventory(id: string, from: number, to: number): boolean
setVariable(name: string, value: unknown): WidgetInstance
bind(variable: string, id: string, property: string, transform?: (value: any) => unknown): () => void
onSignal(name: string, handler: (data: unknown) => unknown, once?: boolean): () => void
listenSignal(name: string, handler: (...args: any[]) => unknown, once?: boolean): () => void
on(event: string, handler: (...args: any[]) => unknown): () => void
expose(name: string, handler: (...args: any[]) => unknown): WidgetInstance
call(name: string, ...args: any[]): any
playAnimation(name: string, options?: { loops?: number; speed?: number; reverse?: boolean }): WidgetInstance
seekAnimation(name: string, time: number): WidgetInstance
pauseAnimation(name: string, paused?: boolean): WidgetInstance
stopAnimation(name: string): WidgetInstance
interface WidgetMedia {
  state(): {status: string; position: number; duration: number; volume: number; loop: boolean; muted: boolean}
  prepare(): Promise<unknown>
  play(): Promise<unknown>
  pause(): unknown
  stop(): unknown
  seek(seconds: number): Promise<unknown>
  setVolume(value: number): WidgetMedia
  setLoop(value: boolean): WidgetMedia
  setMuted(value: boolean): WidgetMedia
}
```
