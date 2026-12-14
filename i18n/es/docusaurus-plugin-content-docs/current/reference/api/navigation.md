---
title: "NavApi"
sidebar_position: 7
---

Acceso mediante game.nav. path devuelve puntos o null; nearest y randomPoint también pueden fallar. La fachada Runtime incluye parámetros opcionales adicionales para nearest/randomPoint/canWalk y resolveDestination ausente en esta declaración inspeccionada. Trátalos como discrepancias por reconciliar, no nuevas firmas tipadas garantizadas. Consulta [flujo de Navigation](../../editor/navigation.md).

## Firmas declaradas

```ts
readonly ready: boolean
path(from: Vec3, to: Vec3, opts?: { smooth?: boolean; allowPartial?: boolean }): Vec3[] | null
nearest(p: Vec3, max?: number): Vec3 | null
randomPoint(center: Vec3, radius?: number): Vec3 | null
canWalk(a: Vec3, b: Vec3): boolean
```

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
