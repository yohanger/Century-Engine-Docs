---
title: "ProfileApi"
sidebar_position: 10
---

Aplica o elimina un perfil de postprocesamiento.

Acceso: `game.profile`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
set(name: string, seconds?: number): string | null
clear(seconds?: number): void
readonly current: string | null
```
