---
title: "TimelineApi"
sidebar_position: 6
---

Acceso mediante game.timeline. play es asíncrona; distingue stop y skip y no asumas final natural de toda ejecución. La política de salida de cámara es un contexto tipado adicional, no garantía de retorno automático al jugador. Consulta [animación](../../systems/animation.md).

## Firmas declaradas

```ts
play(name: Ref<'timelines'>, opts?: { speed?: number; from?: number; lock?: boolean; skippable?: boolean; cameraExit?: TimelineCameraExit }): Promise<{ stopped?: boolean; skipped?: boolean }>
stop(name?: Ref<'timelines'>): boolean
skip(name?: Ref<'timelines'>): boolean
pause(name?: Ref<'timelines'>): boolean
resume(name?: Ref<'timelines'>): boolean
seek(name: Ref<'timelines'>, t: number): boolean
speed(name: Ref<'timelines'>, v: number): boolean
isPlaying(name: Ref<'timelines'>): boolean
info(name: Ref<'timelines'>): any
list(): string[]
```

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
