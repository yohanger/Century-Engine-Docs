---
title: "SaveApi"
sidebar_position: 5
---

Acceso mediante game.save. latest devuelve -1 si no existe ninguna partida. info devuelve metadatos o null y list también representa ranuras vacías. La ranura auto es 0. Espera el resultado y trata false o rechazo. Consulta [persistencia](../../systems/persistence.md).

## Firmas declaradas

```ts
readonly slots: number
readonly lastSlot: number
canSave: boolean
readonly busy: boolean
list(): SaveInfo[]
info(slot?: number | 'last' | 'auto'): SaveInfo | null
exists(slot?: number | 'last' | 'auto'): boolean
latest(): number
save(slot?: number | 'last' | 'auto', opts?: { name?: string; meta?: Record<string, any> }): Promise<boolean>
load(slot?: number | 'last' | 'auto'): Promise<boolean>
delete(slot?: number | 'last' | 'auto'): boolean
autosave(): Promise<boolean>
```

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
